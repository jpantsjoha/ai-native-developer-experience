# Delivery status

## Current release

As of 30 November 2026 the latest published release is
[v0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0)
(released 26 November 2026; annotated tag `bed252cecf652b3a23b367b6450c5d3441f10c5e` on the
[release pull request 51](https://github.com/jpantsjoha/ai-native-developer-experience/pull/51)
merge commit `8dd02dfb2eb1a2e95d7df46b06c51cd2f64f2e54`, tree
`e55cca8215e5cadaa3d031d5f3af40a0ab077de6` identical to reviewed candidate `3d2e094`, GitHub
release verified). It carries `design-steward` (27 skills), `scripts/literal_ratchet.py`,
the hook templates and existing-repo adoption flags (`--adopt-only`, `--register-settings`,
`--install-precommit`, `--make-targets`), and the operator-queue validator and migration
tooling (`scripts/hitl_queue.py`, `HITL/OPERATOR/README.md`, `make hitl`).
The 0.6 line onward keeps the rename backward compatible: `devex-charter` for new
installs, `join-the-team` as a legacy alias. Existing installations do not update
automatically: follow the [migration guide](install/rebrand.md). The tag/release record
owns publication state; a version in a manifest alone is not publication. See the
[source-release decision](../architecture/decisions/ADR-003-source-release.md) and the
[CHANGELOG](../CHANGELOG.md).

## Merged, not yet released

Nothing: 0.8.0 was released on 26 November 2026 (tag `v0.8.0`,
[pull request 51](https://github.com/jpantsjoha/ai-native-developer-experience/pull/51)).
[ADR-007](../architecture/decisions/ADR-007-canonical-adr-format.md) (canonical ADR format
and Python 3.9+ local floor, shipped in v0.7.1) was accepted by JP on 30 November 2026.

## In progress

- **Control-scope freeze (30 November 2026):** Active policy owned by
  [ROADMAP](ROADMAP.md) — net-new controls are frozen while **OUT-001** (to be specified)
  and a bounded **Milestone 3** delivery-value trial take priority for `v0.9.0`; surgical
  defect fixes to shipped `v0.8.0` controls remain allowed.
- **Design harness (shipped in v0.8.0):** `design-steward`, `literal_ratchet.py`, hook
  templates and existing-repo adoption flags landed in
  [v0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0)
  (first adopter: DevDash). Open follow-ups: issue 38 (keep `.claude/settings.json`
  formatting on registration; cosmetic), updating both C4X diagrams to include
  `design-steward` (currently 26 of 27 skills drawn), and a pending bug-fix slice for
  macOS temp-`HOME` test isolation in `test_adoption_gaps.py`, macOS case-folding in
  `records-guard.py`, and a `git check-ignore` guard in `hitl_queue.py migrate`.
- **Adoption modes and the human-in-the-loop queue**: specification
  [AMH-001](../requirements/ADOPTION-MODES-HITL.md) and
  [ADR-006](../architecture/decisions/ADR-006-adoption-modes-and-hitl-queue.md) were
  accepted on 20 November 2026. Built: orchestrator entry (FR-6, `v0.7.0`), row-format
  validation (FR-3) and idempotent migration + repo ignore setup (FR-2 partial:
  `scripts/hitl_queue.py`, `HITL/OPERATOR/README.md`, `make hitl`, `v0.8.0`). Not built
  (paused for net-new controls under the roadmap freeze): solo/team adoption modes (FR-1),
  bootstrap queue creation (FR-2, #5), session-close blocker trigger in records task (FR-4),
  escalation/collect/clear (FR-5, #6, #7), skill maintainer (FR-7) and outside-context
  adapter rule (FR-8). Milestone 5 on the [roadmap](ROADMAP.md).
- **The orchestrator as the default entry**: released in 0.7.0 (session commands aligned in
  0.7.1, [pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46)).
  All 25 specialist skills (including `design-steward`) pass `tests/test_orchestrator_entry.py`
  for entry and proof declarations. Live routing evaluation on Claude Code and Codex
  predates `design-steward` (24 specialists covered; `design-steward` prompt pending). See
  the [routing evaluation](../evals/routing/README.md).

The offline `make planning` gate (part of `make check`) validates the declared delivery
records: required documents, stable IDs, lifecycle states, parents, dependencies,
supersession, local links and Done evidence. See the
[deterministic gate runbook](DETERMINISTIC-GATES.md). Structural PASS does not establish
semantic correctness or release approval.

## Known limits

Live host installation and upgrade coverage for the renamed package, upstream directory
listings and enterprise effectiveness remain unproven. Local fixtures establish package
paths and preservation, not every host UI. [ROADMAP](ROADMAP.md) owns milestone order.
