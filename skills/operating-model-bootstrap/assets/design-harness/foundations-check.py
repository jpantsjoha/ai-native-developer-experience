#!/usr/bin/env python3
"""foundations-check: deterministic TSA milestone and SA-tracker SessionStart check.

Why it exists: relying on an agent or team to remember when week four arrives, whether the
target solution architecture (TSA) is agreed and fresh, or how many architectural deltas
have been sitting open in the SA tracker fails across sessions and context compactions.
This opt-in, read-only check evaluates `.devex/foundations.json`, the TSA document, and
its companion SA tracker deterministically on every session start (or via CLI / `make
foundations` on hosts without a SessionStart hook).

Behaviour:
- Silent before initialisation (no `.devex/foundations.json`, or `start_date` is null,
  empty string, or `<...>` placeholder) in `--session-start` mode; never blocks a session
  (always exits 0 in `--session-start`).
- Never goes silent on broken config: unreadable JSON, non-string or invalid `start_date`,
  or unsafe/escaping paths emit an amber error line in `--session-start` (and exit 2 in
  CLI mode).
- Weeks 1..(reminder_from_week - 1), no TSA yet: compact amber reminder.
- From `reminder_from_week` (default 4): full amber/red status until the TSA exists with
  its core sections, a filled Capabilities table (`In SOW` or `In scope`), `Status:
  agreed`, a named non-placeholder `Owner`, and `Last reviewed` within `freshness_days`
  (default 30; future or invalid dates fail).
- Once agreed and fresh: emits a neutral grounding pointer to the TSA plus a live open-
  delta summary from `sa_tracker_path` (counting open rows by vector, respecting escaped
  pipes `\\|`, counting malformed rows as open and unclassified, and nudging TSA review
  when deltas exceed `delta_age_days` or `delta_count_threshold`, include `Drift`, or have
  unreadable rows/dates).
- Only a complete override `{by, reason, until}` with `until` today..+30d silences
  warnings (including `--strict`); invalid, expired, or overly long overrides are visibly
  ignored.
- Security boundaries: `docs_repo` is constrained to `.` or a single sibling under
  `root.parent`; `tsa_path` and `sa_tracker_path` must be clean relative paths resolving
  inside `docs_repo`; reads are capped at 1 MiB; untrusted TSA `Status` text is never
  echoed verbatim into agent context.

Python 3.9+ standard library only.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, field
from datetime import date, timedelta
import json
import os
from pathlib import Path
import re
import sys

CONFIG_REL = Path(".devex/foundations.json")
MAX_FILE_BYTES = 1_048_576
MAX_PATH_LEN = 200
MAX_OVERRIDE_DAYS = 30
MAX_WEEK = 520
MAX_STATUS_LEN = 80
# What may follow "agreed": a version and/or a date. A list of forbidden words can always be
# worded around, so anything else is not read as agreement and stays visible.
_MONTH = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*"
_AGREED_DETAIL = rf"(?:v?\d+(?:\.\d+)*|\d{{4}}-\d{{2}}-\d{{2}}|\d{{1,2}} {_MONTH} \d{{4}})"
AGREED_RE = re.compile(
    rf"agreed(?:\s*[,(]?\s*(?:on )?{_AGREED_DETAIL}(?:\s*,?\s*(?:on )?{_AGREED_DETAIL})?\s*\)?)?"
)
ALLOWED_STATUSES = ("draft", "in review", "agreed", "superseded")
KNOWN_VECTORS = (
    "scope",
    "build",
    "design",
    "sources",
    "naming",
    "funding",
    "platform",
    "standards",
)
CLOSING_STATUS_WORDS = frozenset({
    "closed",
    "decided",
    "resolved",
    "done",
    "agreed",
    "superseded",
    "rejected",
})
PLACEHOLDER_OWNERS = frozenset({
    "",
    "tbd",
    "todo",
    "unknown",
    "none",
    "n/a",
    "-",
})
REQUIRED_SECTION_GROUPS = (
    ("purpose", "north star"),
    ("capabilities",),
    ("containers", "architecture"),
    ("gaps and decisions", "gaps"),
)


@dataclass
class TrackerSummary:
    """Deterministic summary of open deltas parsed from SA-TRACKER.md."""

    exists: bool = False
    path: str = ""
    read_error: str | None = None
    open_count: int = 0
    by_vector: dict[str, int] = field(default_factory=dict)
    oldest_open_days: int | None = None
    unclassified_rows: int = 0
    unparseable_dates: int = 0
    has_drift: bool = False


@dataclass
class CheckResult:
    """Full structured verdict produced by evaluating a repository."""

    configured: bool = False
    config_error: str | None = None
    today: str = ""
    start_date: str = ""
    week: int = 0
    reminder_from_week: int = 4
    due_week: int = 6
    draft_due: str = ""
    tsa_due: str = ""
    tsa_path: str = "docs/tsa/TSA.md"
    sa_tracker_path: str = "docs/tsa/sa-tracker.md"
    tsa_exists: bool = False
    tsa_read_error: str | None = None
    tsa_status: str = "unknown"
    tsa_owner_ok: bool = False
    tsa_sections_missing: list[str] = field(default_factory=list)
    tsa_capabilities_ok: bool = False
    tsa_last_reviewed: str | None = None
    tsa_fresh_ok: bool = False
    tsa_fresh_reason: str | None = None
    tsa_ready: bool = False
    overdue: list[str] = field(default_factory=list)
    pending: list[str] = field(default_factory=list)
    override_active: bool = False
    override_by: str | None = None
    override_until: str | None = None
    override_ignored_reason: str | None = None
    tracker: TrackerSummary = field(default_factory=TrackerSummary)
    delta_nudge: bool = False
    severity: str = "silent"  # silent | info | amber | red
    summary_line: str = ""


def parse_iso_date(raw: object) -> date | None:
    """Parse a strict YYYY-MM-DD date string; returns None on malformed input.

    Edge case: accepts only exact 10-character ISO dates (rejecting timestamps or partial
    strings that Python 3.11+ `date.fromisoformat` might otherwise accept).
    """
    if not isinstance(raw, str):
        return None
    text = raw.strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def sanitise_plain_text(raw: object, max_len: int = 60) -> str:
    """Collapse whitespace and strip control characters from untrusted metadata fields.

    Edge case: returns an empty string for non-string or blank values.
    """
    if not isinstance(raw, str):
        return ""
    cleaned = re.sub(r"[\x00-\x1f\x7f]+", " ", raw)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:max_len]


def strip_md_inline(raw: str) -> str:
    """Remove surrounding Markdown code/emphasis punctuation (`*_`) from a short scalar."""
    return raw.strip().strip("`*_").strip()


def validate_rel_path(raw: object, field_name: str, allow_single_parent: bool = False) -> tuple[str | None, str | None]:
    """Validate a config path as a clean, bounded relative path free of control characters.

    Edge case: rejects absolute paths, Windows drive letters, NUL bytes, newlines, angle
    brackets, backticks, and `..` traversal beyond one optional leading `..` (when
    `allow_single_parent` is True for sibling `docs_repo`).
    """
    if not isinstance(raw, str) or not raw.strip():
        return None, f"{field_name} must be a non-empty relative path string"
    if len(raw) > MAX_PATH_LEN:
        return None, f"{field_name} exceeds {MAX_PATH_LEN}-character limit"
    if re.search(r"[\x00-\x1f\x7f<>`]", raw):
        return None, f"{field_name} contains disallowed control or markup characters"
    normalised = raw.strip().replace("\\", "/")
    if normalised.startswith("/") or re.match(r"^[A-Za-z]:", normalised):
        return None, f"{field_name} must be relative, not absolute"
    parts = [p for p in normalised.split("/") if p not in ("", ".")]
    if allow_single_parent:
        if any(p == ".." for p in parts[1:]):
            return None, f"{field_name} may traverse at most one sibling directory"
        if parts and parts[0] == ".." and len(parts) != 2:
            return None, f"{field_name} must point to '.' or a single sibling repo ('../<name>')"
    else:
        if any(p == ".." for p in parts):
            return None, f"{field_name} must not contain '..' segments"
    return normalised, None


def resolve_contained(base: Path, rel: str, field_name: str) -> tuple[Path | None, str | None]:
    """Resolve `base / rel` and verify the resolved path remains inside `base`.

    Edge case: catches symlink loops (`RuntimeError`), NUL bytes (`ValueError`), and OS
    errors so `--session-start` never crashes.
    """
    try:
        resolved = (base / rel).resolve()
    except (OSError, ValueError, RuntimeError) as exc:
        return None, f"{field_name} could not be resolved ({exc})"
    try:
        inside = resolved.is_relative_to(base)
    except ValueError:
        inside = False
    if not inside:
        return None, f"{field_name} resolves outside its permitted root"
    return resolved, None


def read_bounded_utf8(path: Path) -> tuple[str | None, str | None]:
    """Read a UTF-8 text file up to `MAX_FILE_BYTES`; returns `(text, error)`.

    Edge case: rejects files over 1 MiB and catches `UnicodeDecodeError` cleanly.
    """
    try:
        size = path.stat().st_size
    except OSError as exc:
        return None, f"unreadable file ({exc})"
    if size > MAX_FILE_BYTES:
        return None, f"file exceeds {MAX_FILE_BYTES}-byte read cap"
    try:
        return path.read_text(encoding="utf-8"), None
    except (OSError, UnicodeError) as exc:
        return None, f"unreadable UTF-8 ({exc})"


def normalise_status(raw: str | None) -> str:
    """Map raw TSA `**Status:**` text onto an allowlisted status token.

    Edge case: `agreed` counts only when bare or followed by a version or date; notes such as
    `agreed, not yet` or `agreed (JP to confirm)` return "unknown", in the first segment or in
    any later one that is not a labelled field. Untrusted text is never echoed.
    """
    if not raw:
        return "unknown"
    # Collapse whitespace and bound the length first, so matching stays cheap on hostile input.
    segments = [" ".join(strip_md_inline(part).lower().split()) for part in re.split(r"[·|]", raw)]
    head = segments[0]
    if len(head) > MAX_STATUS_LEN:
        return "unknown"
    if re.fullmatch(r"superseded(?:\s+by\s+[a-z0-9._-]+)?", head):
        return "superseded"
    if head.startswith("agreed"):
        notes = [part for part in segments[1:] if part and ":" not in part]
        clean = AGREED_RE.fullmatch(head) and all(
            len(part) <= MAX_STATUS_LEN and re.fullmatch(_AGREED_DETAIL, part) for part in notes
        )
        return "agreed" if clean else "unknown"
    for token in ("draft", "in review"):
        if re.fullmatch(rf"{re.escape(token)}(?:\s*(?:\([^)]*\)|,.*))?", head):
            return token
    return "unknown"


def split_markdown_row(line: str) -> list[str]:
    """Split a Markdown table row into cells while preserving escaped `\\|` pipes.

    Edge case: trailing/leading outer pipes are stripped; an unescaped pipe splits cells,
    while `\\|` stays inside its cell as a literal pipe.
    """
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    cells: list[str] = []
    current: list[str] = []
    i = 0
    length = len(stripped)
    while i < length:
        if stripped[i] == "\\" and i + 1 < length and stripped[i + 1] == "|":
            current.append("|")
            i += 2
        elif stripped[i] == "|":
            cells.append("".join(current).strip())
            current = []
            i += 1
        else:
            current.append(stripped[i])
            i += 1
    cells.append("".join(current).strip())
    return cells


def is_separator_row(cells: list[str]) -> bool:
    """Return True when every cell is a valid GFM table alignment separator (`-`, `--`, `---`)."""
    return bool(cells) and all(re.fullmatch(r":?-{1,}:?", c.strip()) for c in cells)


def strip_non_content(text: str) -> str:
    """Remove HTML comments and fenced code blocks so examples never pass as live content.

    Edge case: tracks fence character (backtick or tilde) and length per CommonMark rules.
    """
    kept: list[str] = []
    pos = 0
    while True:  # linear scan: a lazy regex is quadratic on unclosed comments
        start = text.find("<!--", pos)
        end = text.find("-->", start + 4) if start != -1 else -1
        if end == -1:
            kept.append(text[pos:])
            break
        kept.append(text[pos:start])
        pos = end + 3
    no_comments = "".join(kept)
    out: list[str] = []
    in_fence_char: str | None = None
    in_fence_len = 0
    for line in no_comments.splitlines():
        fence_match = re.match(r"^[ \t]{0,3}(`{3,}|~{3,})(.*)$", line)
        if in_fence_char is None:
            if fence_match:
                in_fence_char = fence_match.group(1)[0]
                in_fence_len = len(fence_match.group(1))
                continue
            out.append(line)
        else:
            close_match = re.match(
                rf"^[ \t]{{0,3}}{re.escape(in_fence_char)}{{{in_fence_len},}}[ \t]*$",
                line,
            )
            if close_match:
                in_fence_char = None
                in_fence_len = 0
    return "\n".join(out)


def extract_sections(text: str, heading_keyword: str) -> list[str]:
    """Return bodies of all Markdown headings containing `heading_keyword`.

    Edge case: returns every matching section so an earlier prose heading (e.g.
    `## 2. Target capabilities overview`) cannot mask `## 4. Capabilities against requirements`.
    """
    lines = text.splitlines()
    needle = heading_keyword.lower()
    sections: list[str] = []
    idx = 0
    total = len(lines)
    while idx < total:
        match = re.match(r"^(#{1,6})[ \t]+(.+?)[ \t]*$", lines[idx])
        if match and needle in match.group(2).lower():
            level = len(match.group(1))
            start = idx + 1
            end = start
            while end < total:
                next_h = re.match(r"^(#{1,6})[ \t]+(.+?)[ \t]*$", lines[end])
                if next_h and len(next_h.group(1)) <= level:
                    break
                end += 1
            sections.append("\n".join(lines[start:end]))
            idx = end
        else:
            idx += 1
    return sections


def check_tsa(tsa_file: Path, today: date, freshness_days: int, result: CheckResult) -> None:
    """Evaluate TSA structure, status, ownership, and 30-day review freshness.

    Edge case: future or unparseable `Last reviewed` dates always fail freshness; non-UTF-8
    or oversized files surface a read error rather than crashing.
    """
    if not tsa_file.is_file():
        return
    raw_text, err = read_bounded_utf8(tsa_file)
    if err is not None or raw_text is None:
        result.tsa_exists = True
        result.tsa_read_error = err or "unreadable TSA"
        return

    result.tsa_exists = True
    text = strip_non_content(raw_text)

    # Headings check
    headings = [
        m.group(1).strip().lower()
        for m in re.finditer(r"^#{1,6}[ \t]+(.+?)[ \t]*$", text, flags=re.MULTILINE)
    ]
    missing: list[str] = []
    for group in REQUIRED_SECTION_GROUPS:
        if not any(any(kw in h for kw in group) for h in headings):
            missing.append(group[0])
    result.tsa_sections_missing = missing

    # Capabilities table check across all headings containing "capabilities"
    cap_sections = extract_sections(text, "capabilities")
    result.tsa_capabilities_ok = any(_capabilities_table_has_row(sec) for sec in cap_sections)

    # Metadata fields (strict same-line horizontal whitespace `[ \t]*` prevents cross-line capture)
    status_match = re.search(r"^\*\*Status:\*\*[ \t]*([^\r\n]*)$", text, flags=re.MULTILINE)
    result.tsa_status = normalise_status(status_match.group(1) if status_match else None)

    owner_match = re.search(r"^\*\*Owner:\*\*[ \t]*([^\r\n]*)$", text, flags=re.MULTILINE)
    if owner_match:
        owner_raw = strip_md_inline(owner_match.group(1).split("·", 1)[0].split("|", 1)[0])
        owner_low = owner_raw.lower()
        result.tsa_owner_ok = (
            bool(owner_raw)
            and not owner_raw.startswith("<")
            and owner_low not in PLACEHOLDER_OWNERS
            and not re.match(r"^(?:unknown|tbd|todo)\b", owner_low)
            and not owner_low.startswith("not yet established")
        )

    reviewed_match = re.search(r"\*\*Last reviewed:\*\*[ \t]*([^\s·|]+)", text)
    if not reviewed_match:
        result.tsa_fresh_ok = False
        result.tsa_fresh_reason = "missing Last reviewed date"
    else:
        raw_date = strip_md_inline(reviewed_match.group(1))
        reviewed = parse_iso_date(raw_date)
        if reviewed is None:
            result.tsa_fresh_ok = False
            result.tsa_fresh_reason = "invalid Last reviewed date"
        elif reviewed > today:
            result.tsa_fresh_ok = False
            result.tsa_fresh_reason = "Last reviewed date is in the future"
        else:
            result.tsa_last_reviewed = reviewed.isoformat()
            age = (today - reviewed).days
            if age <= freshness_days:
                result.tsa_fresh_ok = True
            else:
                result.tsa_fresh_ok = False
                result.tsa_fresh_reason = f"last reviewed {age}d ago (>{freshness_days}d)"

    result.tsa_ready = (
        result.tsa_exists
        and result.tsa_read_error is None
        and not result.tsa_sections_missing
        and result.tsa_capabilities_ok
        and result.tsa_status == "agreed"
        and result.tsa_owner_ok
        and result.tsa_fresh_ok
    )


def _capabilities_table_has_row(section_text: str) -> bool:
    """Return True if a Markdown table in `section_text` has an In SOW/In scope column and data."""
    lines = [line.strip() for line in section_text.splitlines()]
    scope_col: int | None = None
    expected_cols = 0
    saw_separator = False
    for line in lines:
        if not line.startswith("|"):
            if saw_separator:
                break
            scope_col = None
            continue
        cells = split_markdown_row(line)
        if scope_col is None:
            lowered = [strip_md_inline(c).lower() for c in cells]
            for idx, col in enumerate(lowered):
                if "in sow" in col or "in scope" in col:
                    scope_col = idx
                    expected_cols = len(cells)
                    break
            continue
        if not saw_separator:
            if is_separator_row(cells):
                saw_separator = True
            else:
                scope_col = None
            continue
        if len(cells) >= expected_cols and scope_col < len(cells):
            first = strip_md_inline(cells[0])
            scope_val = strip_md_inline(cells[scope_col])
            if (
                first
                and not first.startswith("<")
                and scope_val
                and not scope_val.startswith("<")
            ):
                return True
    return False


def parse_sa_tracker(tracker_file: Path, rel_path: str, today: date) -> TrackerSummary:
    """Count open delta rows by vector and oldest age from SA-TRACKER.md.

    Edge case: malformed rows (wrong column count) count as open and `unclassified` so a
    broken Markdown pipe never silently hides an open delta; supports 1+ dash GFM table
    separators and backtick-wrapped statuses.
    """
    summary = TrackerSummary(exists=False, path=rel_path)
    if not tracker_file.is_file():
        return summary
    raw_text, err = read_bounded_utf8(tracker_file)
    if err is not None or raw_text is None:
        summary.exists = True
        summary.read_error = err or "unreadable SA tracker"
        return summary

    summary.exists = True
    text = strip_non_content(raw_text)
    sections = extract_sections(text, "deltas")
    if not sections:
        return summary

    counts: Counter[str] = Counter()
    oldest: int | None = None

    for section in sections:
        header_cols: list[str] = []
        saw_separator = False
        for raw_line in section.splitlines():
            line = raw_line.strip()
            if not line.startswith("|"):
                if saw_separator:
                    break
                header_cols = []
                continue
            cells = split_markdown_row(line)
            if not header_cols:
                lowered = [strip_md_inline(c).lower() for c in cells]
                if "vector" in lowered and "status" in lowered:
                    header_cols = lowered
                continue
            if not saw_separator:
                if is_separator_row(cells):
                    saw_separator = True
                else:
                    header_cols = []
                continue

            # Malformed row (wrong number of cells) counts as open and unclassified.
            if len(cells) != len(header_cols):
                summary.open_count += 1
                summary.unclassified_rows += 1
                counts["unclassified"] += 1
                continue

            if not any(c.strip() for c in cells) or all(
                strip_md_inline(c).startswith("<") for c in cells if c.strip()
            ):
                continue

            row = dict(zip(header_cols, cells))
            status_raw = strip_md_inline(row.get("status", ""))
            status_first_word = re.split(r"[\s(\[—–:,/-]+", status_raw.lower(), maxsplit=1)[0]
            if status_first_word in CLOSING_STATUS_WORDS:
                continue

            summary.open_count += 1
            if status_first_word == "drift" or "contradict" in status_raw.lower():
                summary.has_drift = True

            vector_raw = strip_md_inline(row.get("vector", "")).lower()
            if vector_raw in KNOWN_VECTORS:
                counts[vector_raw] += 1
            else:
                counts["unclassified"] += 1
                summary.unclassified_rows += 1

            first_seen_raw = strip_md_inline(row.get("first seen", ""))
            seen_date = parse_iso_date(first_seen_raw)
            if seen_date is None or seen_date > today:
                summary.unparseable_dates += 1
            else:
                age = (today - seen_date).days
                if oldest is None or age > oldest:
                    oldest = age

    summary.by_vector = dict(sorted(counts.items()))
    summary.oldest_open_days = oldest
    return summary


def evaluate_override(raw_override: object, today: date, result: CheckResult) -> None:
    """Validate an explicit time-boxed override; malformed or expired ones are ignored.

    Edge case: an `until` date more than 30 days ahead is rejected so overrides cannot
    silently disable the reminder indefinitely.
    """
    if raw_override is None:
        return
    if not isinstance(raw_override, dict):
        result.override_ignored_reason = "override must be a JSON object"
        return
    by = sanitise_plain_text(raw_override.get("by"))
    reason = sanitise_plain_text(raw_override.get("reason"), max_len=120)
    until_raw = raw_override.get("until")
    if not by or not reason or not isinstance(until_raw, str) or not until_raw.strip():
        result.override_ignored_reason = "override missing by, reason, or until"
        return
    until = parse_iso_date(until_raw)
    if until is None:
        result.override_ignored_reason = "override until is not a valid YYYY-MM-DD date"
        return
    if until < today:
        result.override_ignored_reason = f"override expired on {until.isoformat()}"
        return
    if (until - today).days > MAX_OVERRIDE_DAYS:
        result.override_ignored_reason = (
            f"override until {until.isoformat()} exceeds {MAX_OVERRIDE_DAYS}-day limit"
        )
        return
    result.override_active = True
    result.override_by = by
    result.override_until = until.isoformat()


def format_vector_breakdown(by_vector: dict[str, int]) -> str:
    """Render compact `2 scope, 1 build` counts sorted by descending count then name."""
    ordered = sorted(by_vector.items(), key=lambda kv: (-kv[1], kv[0]))
    return ", ".join(f"{count} {vec}" for vec, count in ordered)


def _config_error(result: CheckResult, reason: str) -> CheckResult:
    """Record a visible config error so broken config never fails silently."""
    result.configured = True
    result.config_error = reason
    result.severity = "amber"
    result.summary_line = f"🟠 Foundations check could not run: {reason}."
    return result


def evaluate(root: Path, today: date | None = None, config_path: Path | None = None) -> CheckResult:
    """Run the deterministic foundations and SA-tracker check against `root`.

    Edge case: validates and contains `docs_repo`, `tsa_path`, and `sa_tracker_path` before
    opening any file so untrusted config values cannot traverse the filesystem or inject
    control characters into SessionStart context.
    """
    now = today or date.today()
    result = CheckResult(today=now.isoformat())
    try:
        resolved_root = root.resolve()
    except (OSError, ValueError, RuntimeError) as exc:
        return _config_error(result, f"repository root unreadable ({exc})")

    cfg_file = config_path or (resolved_root / CONFIG_REL)
    if not cfg_file.is_file():
        return result

    raw_cfg, read_err = read_bounded_utf8(cfg_file)
    if read_err is not None or raw_cfg is None:
        return _config_error(result, f"{CONFIG_REL} {read_err}")

    try:
        data = json.loads(raw_cfg)
    except (ValueError, RecursionError) as exc:
        return _config_error(result, f"{CONFIG_REL} is not readable JSON ({exc})")

    if not isinstance(data, dict):
        return _config_error(result, f"{CONFIG_REL} must be a JSON object")

    raw_start = data.get("start_date", "")
    if raw_start is None or (
        isinstance(raw_start, str)
        and (not raw_start.strip() or raw_start.strip().startswith("<"))
    ):
        return result  # uninitialised starter config: stay silent

    if not isinstance(raw_start, str):
        return _config_error(result, f"invalid start_date type in {CONFIG_REL} (expected YYYY-MM-DD string)")

    start = parse_iso_date(raw_start)
    result.configured = True
    if start is None:
        return _config_error(result, f"invalid start_date in {CONFIG_REL} (expected YYYY-MM-DD)")

    def _int_opt(key: str, default: int, minimum: int = 1, maximum: int | None = None) -> int:
        val = data.get(key, default)
        if not isinstance(val, int) or isinstance(val, bool) or val < minimum:
            return default
        return default if maximum is not None and val > maximum else val

    reminder_from_week = _int_opt("reminder_from_week", 4, maximum=MAX_WEEK)
    due_week = max(_int_opt("due_week", 6, maximum=MAX_WEEK), reminder_from_week)
    freshness_days = _int_opt("freshness_days", 30)
    delta_age_days = _int_opt("delta_age_days", 14)
    delta_count_threshold = _int_opt("delta_count_threshold", 3)

    docs_repo_rel, err = validate_rel_path(data.get("docs_repo", "."), "docs_repo", allow_single_parent=True)
    if err or docs_repo_rel is None:
        return _config_error(result, err or "invalid docs_repo")
    tsa_rel, err = validate_rel_path(data.get("tsa_path", "docs/tsa/TSA.md"), "tsa_path")
    if err or tsa_rel is None:
        return _config_error(result, err or "invalid tsa_path")
    tracker_rel, err = validate_rel_path(data.get("sa_tracker_path", "docs/tsa/sa-tracker.md"), "sa_tracker_path")
    if err or tracker_rel is None:
        return _config_error(result, err or "invalid sa_tracker_path")

    allowed_parent = resolved_root.parent
    # Resolve docs_base relative to resolved_root, contained within resolved_root.parent
    try:
        docs_base = (resolved_root / docs_repo_rel).resolve()
    except (OSError, ValueError, RuntimeError) as exc:
        return _config_error(result, f"docs_repo could not be resolved ({exc})")
    try:
        in_parent = docs_base.is_relative_to(allowed_parent)
    except ValueError:
        in_parent = False
    if not in_parent:
        return _config_error(result, "docs_repo resolves outside repository parent")

    tsa_file, err = resolve_contained(docs_base, tsa_rel, "tsa_path")
    if err or tsa_file is None:
        return _config_error(result, err or "invalid tsa_path")
    tracker_file, err = resolve_contained(docs_base, tracker_rel, "sa_tracker_path")
    if err or tracker_file is None:
        return _config_error(result, err or "invalid sa_tracker_path")

    elapsed = (now - start).days
    week = 1 if elapsed < 0 else (elapsed // 7) + 1
    try:
        draft_due = start + timedelta(days=reminder_from_week * 7 - 1)
        tsa_due = start + timedelta(days=due_week * 7 - 1)
    except OverflowError:
        return _config_error(result, f"start_date in {CONFIG_REL} is out of range")

    result.start_date = start.isoformat()
    result.week = week
    result.reminder_from_week = reminder_from_week
    result.due_week = due_week
    result.draft_due = draft_due.isoformat()
    result.tsa_due = tsa_due.isoformat()
    result.tsa_path = tsa_rel
    result.sa_tracker_path = tracker_rel

    evaluate_override(data.get("override"), now, result)
    check_tsa(tsa_file, now, freshness_days, result)
    result.tracker = parse_sa_tracker(tracker_file, tracker_rel, now)

    # Collect pending vs overdue TSA findings.
    issues: list[str] = []
    if not result.tsa_exists:
        issues.append(f"TSA missing at {tsa_rel}")
    elif result.tsa_read_error:
        issues.append(f"TSA unreadable at {tsa_rel} ({result.tsa_read_error})")
    else:
        if result.tsa_sections_missing:
            issues.append("missing sections: " + ", ".join(result.tsa_sections_missing))
        if not result.tsa_capabilities_ok:
            issues.append("Capabilities table needs an In SOW/In scope row")
        if result.tsa_status != "agreed":
            hint = "; write `agreed`, with only a version or date after it" if result.tsa_status == "unknown" else ""
            issues.append(f"TSA status is {result.tsa_status} (not agreed{hint})")
        if not result.tsa_owner_ok:
            issues.append("TSA Owner missing or placeholder")
        if not result.tsa_fresh_ok:
            issues.append(result.tsa_fresh_reason or "TSA freshness check failed")

    past_due = week > due_week
    stale_after_agreed = (
        result.tsa_exists
        and result.tsa_read_error is None
        and result.tsa_status == "agreed"
        and not result.tsa_fresh_ok
    )
    if issues:
        if past_due or stale_after_agreed:
            result.overdue = issues
        else:
            result.pending = issues

    tr = result.tracker
    result.delta_nudge = (
        tr.read_error is not None
        or tr.open_count >= delta_count_threshold
        or (tr.oldest_open_days is not None and tr.oldest_open_days >= delta_age_days)
        or tr.has_drift
        or tr.unclassified_rows > 0
        or tr.unparseable_dates > 0
    )

    override_note = (
        f" (override ignored: {result.override_ignored_reason})"
        if result.override_ignored_reason
        else ""
    )

    # Determine severity and deterministic SessionStart summary line.
    if result.override_active:
        result.severity = "info"
        result.summary_line = (
            f"Foundations reminder silenced by {result.override_by} until {result.override_until}. "
            f"TSA path: {tsa_rel}."
        )
        return result

    if result.tsa_ready:
        base = (
            f"TSA: {tsa_rel} (agreed, reviewed {result.tsa_last_reviewed}). "
            f"Ground new work against it via delivery-orchestrator; log non-aligned asks in {tracker_rel}."
        )
        if tr.read_error:
            result.severity = "amber"
            result.summary_line = (
                f"{base} 🟠 SA tracker at {tracker_rel} could not be read ({tr.read_error}).{override_note}"
            )
        elif tr.open_count > 0:
            breakdown = format_vector_breakdown(tr.by_vector)
            details = [breakdown]
            if tr.oldest_open_days is not None:
                details.append(f"oldest {tr.oldest_open_days}d")
            if tr.unparseable_dates > 0:
                details.append(f"{tr.unparseable_dates} bad date(s)")
            detail_str = "; ".join(details)
            if result.delta_nudge:
                result.severity = "amber"
                result.summary_line = (
                    f"{base} 🟠 SA-tracker nudge: {tr.open_count} open delta(s) "
                    f"({detail_str}) — invoke target-solution-architecture "
                    f"(Update/Review) to review or revise the TSA.{override_note}"
                )
            else:
                result.severity = "info"
                result.summary_line = (
                    f"{base} SA deltas: {tr.open_count} open ({detail_str}).{override_note}"
                )
        else:
            result.severity = "info"
            result.summary_line = f"{base}{override_note}"
        return result

    # Agreed-but-stale TSA is always red, even before reminder_from_week.
    if stale_after_agreed or result.overdue:
        detail = "; ".join(result.overdue or result.pending)
        result.severity = "red"
        result.summary_line = (
            f"🔴 Foundations (week {week}, due {result.tsa_due}): {detail}. "
            f"Invoke target-solution-architecture and cross-check new work via delivery-orchestrator."
            f"{override_note}"
        )
        return result

    if week < reminder_from_week:
        if not result.tsa_exists:
            result.severity = "amber"
            result.summary_line = (
                f"🟠 Foundations (week {week}): no TSA at {tsa_rel} yet — draft due end of week "
                f"{reminder_from_week} ({result.draft_due}), agreed v1 due end of week "
                f"{due_week} ({result.tsa_due}).{override_note}"
            )
        elif result.tsa_read_error:
            result.severity = "amber"
            result.summary_line = (
                f"🟠 Foundations (week {week}): TSA at {tsa_rel} could not be read "
                f"({result.tsa_read_error}).{override_note}"
            )
        else:
            result.severity = "info"
            result.summary_line = (
                f"Foundations (week {week}): TSA at {tsa_rel} ({result.tsa_status}); "
                f"agree by end of week {due_week} ({result.tsa_due}).{override_note}"
            )
        return result

    # Week >= reminder_from_week and within due window, TSA not yet ready.
    detail = "; ".join(result.pending)
    result.severity = "amber"
    result.summary_line = (
        f"🟠 Foundations (week {week}, TSA due {result.tsa_due}): {detail}. "
        f"Invoke target-solution-architecture to agree v1 and ground delivery-orchestrator."
        f"{override_note}"
    )
    return result


def read_hook_cwd() -> Path | None:
    """Read optional SessionStart JSON payload from stdin to locate the project cwd."""
    if sys.stdin is None or sys.stdin.isatty():
        return None
    try:
        raw = sys.stdin.read()
    except (OSError, UnicodeError):
        return None
    if not raw.strip():
        return None
    try:
        payload = json.loads(raw)
    except ValueError:
        return None
    if isinstance(payload, dict) and isinstance(payload.get("cwd"), str) and payload["cwd"].strip():
        try:
            return Path(payload["cwd"]).expanduser().resolve()
        except (OSError, ValueError, RuntimeError):
            return None
    return None


def result_to_dict(result: CheckResult) -> dict:
    """Convert `CheckResult` to a JSON-serialisable dictionary."""
    return {
        "configured": result.configured,
        "config_error": result.config_error,
        "today": result.today,
        "start_date": result.start_date,
        "week": result.week,
        "reminder_from_week": result.reminder_from_week,
        "due_week": result.due_week,
        "draft_due": result.draft_due,
        "tsa_due": result.tsa_due,
        "tsa_path": result.tsa_path,
        "sa_tracker_path": result.sa_tracker_path,
        "tsa_exists": result.tsa_exists,
        "tsa_read_error": result.tsa_read_error,
        "tsa_status": result.tsa_status,
        "tsa_owner_ok": result.tsa_owner_ok,
        "tsa_sections_missing": result.tsa_sections_missing,
        "tsa_capabilities_ok": result.tsa_capabilities_ok,
        "tsa_last_reviewed": result.tsa_last_reviewed,
        "tsa_fresh_ok": result.tsa_fresh_ok,
        "tsa_fresh_reason": result.tsa_fresh_reason,
        "tsa_ready": result.tsa_ready,
        "overdue": result.overdue,
        "pending": result.pending,
        "override_active": result.override_active,
        "override_by": result.override_by,
        "override_until": result.override_until,
        "override_ignored_reason": result.override_ignored_reason,
        "tracker": {
            "exists": result.tracker.exists,
            "path": result.tracker.path,
            "read_error": result.tracker.read_error,
            "open_count": result.tracker.open_count,
            "by_vector": result.tracker.by_vector,
            "oldest_open_days": result.tracker.oldest_open_days,
            "unclassified_rows": result.tracker.unclassified_rows,
            "unparseable_dates": result.tracker.unparseable_dates,
            "has_drift": result.tracker.has_drift,
        },
        "delta_nudge": result.delta_nudge,
        "severity": result.severity,
        "summary_line": result.summary_line,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI and SessionStart hook entry point."""
    parser = argparse.ArgumentParser(
        description="Deterministic TSA milestone and SA-tracker check."
    )
    parser.add_argument("--root", type=Path, default=None, help="Repository root directory.")
    parser.add_argument("--config", type=Path, default=None, help="Override config file path.")
    parser.add_argument("--today", type=str, default=None, help="Override today's date (YYYY-MM-DD).")
    parser.add_argument(
        "--session-start",
        action="store_true",
        help="Emit SessionStart hook JSON and always exit 0.",
    )
    parser.add_argument(
        "--format",
        choices=("auto", "claude", "sdk"),
        default="auto",
        help="Hook output envelope for --session-start (default: auto).",
    )
    parser.add_argument("--json", action="store_true", help="Print structured JSON report.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 in CLI mode when items are overdue or the SA-tracker delta nudge fires (unless overridden).",
    )
    args = parser.parse_args(argv)

    today_override: date | None = None
    if args.today is not None:
        today_override = parse_iso_date(args.today)
        if today_override is None:
            print(f"ERROR invalid --today date: {args.today} (expected YYYY-MM-DD)", file=sys.stderr)
            return 0 if args.session_start else 2

    root: Path | None = None
    if args.root is not None:
        try:
            root = args.root.expanduser().resolve()
        except (OSError, ValueError, RuntimeError):
            root = None
    if root is None and args.session_start:
        root = read_hook_cwd()
    if root is None:
        project_dir = os.environ.get("CLAUDE_PROJECT_DIR", "").strip()
        try:
            root = Path(project_dir).expanduser().resolve() if project_dir else Path.cwd().resolve()
        except (OSError, ValueError, RuntimeError):
            root = Path.cwd()

    result = evaluate(root, today=today_override, config_path=args.config)

    if args.session_start:
        if not result.summary_line:
            return 0
        use_claude = args.format == "claude" or (
            args.format == "auto"
            and bool(os.environ.get("CLAUDE_PROJECT_DIR") or os.environ.get("CLAUDE_PLUGIN_ROOT"))
        )
        if use_claude:
            payload = {
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": result.summary_line,
                }
            }
        else:
            payload = {"additionalContext": result.summary_line}
        print(json.dumps(payload))
        return 0

    strict_fail = (
        args.strict
        and not result.override_active
        and (bool(result.overdue) or result.delta_nudge)
    )

    if args.json:
        print(json.dumps(result_to_dict(result), indent=2))
        if result.config_error:
            return 2
        return 1 if strict_fail else 0

    if not result.configured:
        print(f"foundations: not configured (set start_date in {CONFIG_REL})")
        return 0
    if result.config_error:
        print(f"ERROR foundations: {result.config_error}", file=sys.stderr)
        return 2

    print(result.summary_line)
    print(f"  week: {result.week} (start {result.start_date}, TSA due {result.tsa_due})")
    print(
        f"  tsa: {'present' if result.tsa_exists else 'missing'} "
        f"(status={result.tsa_status}, owner={'ok' if result.tsa_owner_ok else 'missing'}, "
        f"fresh={'ok' if result.tsa_fresh_ok else result.tsa_fresh_reason or 'no'})"
    )
    tr = result.tracker
    if tr.exists:
        if tr.read_error:
            print(f"  sa-tracker: unreadable ({tr.read_error})")
        else:
            vec = format_vector_breakdown(tr.by_vector) if tr.by_vector else "none"
            age = f", oldest {tr.oldest_open_days}d" if tr.oldest_open_days is not None else ""
            print(f"  sa-tracker: {tr.open_count} open ({vec}{age})")
    else:
        print(f"  sa-tracker: not present at {tr.path}")

    return 1 if strict_fail else 0


if __name__ == "__main__":
    sys.exit(main())
