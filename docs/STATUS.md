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

Nothing: all merged changes are included in `v0.8.0` above.

## Active policy and recent decisions

- **Control-scope freeze (30 November 2026):** Policy owned by
  [ROADMAP](ROADMAP.md) — net-new defensive and code-quality controls are frozen while
  **Milestone 3** (including its exempt first deliverable, the reserved `OUT-001` outcome
  schema and `validate_delivery.py` check, plus a bounded delivery-value trial) takes
  priority for `v0.9.0`; surgical defect fixes to shipped `v0.8.0` controls remain allowed.
- **[ADR-007](../architecture/decisions/ADR-007-canonical-adr-format.md) accepted
  (30 November 2026):** JP ratified the canonical ADR format and Python 3.9+ local floor
  decision (shipped in `v0.7.1`,
  [pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46)).

## In progress

- **Design harness and `v0.8.0` defect fixes:** `design-steward`, `literal_ratchet.py`,
  hook templates and existing-repo adoption flags landed in
  [v0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0)
  (first adopter: DevDash). Immediate exempt bug-fix slice (next PR, ordered by severity):
  - **High —** [issue #53](https://github.com/jpantsjoha/ai-native-developer-experience/issues/53)
    (control-bypass defect: `records-guard.py` case-insensitive path matching on macOS),
  - **High —** [issue #54](https://github.com/jpantsjoha/ai-native-developer-experience/issues/54)
    (uncommitted-queue defect: `hitl_queue.py migrate` must verify `git check-ignore`
    before writing),
  - **Medium —** [issue #55](https://github.com/jpantsjoha/ai-native-developer-experience/issues/55)
    (macOS test portability: `tests/test_adoption_gaps.py` disposable temp-`HOME`
    `Library/` false failure; does not touch host `~/.claude`).
  Lower-priority follow-ups: [issue #52](https://github.com/jpantsjoha/ai-native-developer-experience/issues/52)
  (first-setup `make doctor` warnings), updating both C4X diagrams to include
  `design-steward` (26 of 27 skills currently drawn), and preserving `.claude/settings.json`
  formatting on registration (cosmetic, tracked in development issue 38).
- **Adoption modes and the human-in-the-loop queue**: specification
  [AMH-001](../requirements/ADOPTION-MODES-HITL.md) and
  [ADR-006](../architecture/decisions/ADR-006-adoption-modes-and-hitl-queue.md) were
  accepted on 20 November 2026. Milestone 5 on the [roadmap](ROADMAP.md) owns the
  FR-by-FR built vs. paused inventory (net-new controls paused under the 30 November 2026
  scope freeze).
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
