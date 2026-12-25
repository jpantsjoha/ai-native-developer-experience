# Delivery status

## Current release

The [releases page](https://github.com/jpantsjoha/ai-native-developer-experience/releases)
owns which version is published. As of 25 December 2026:

- **0.9.0** is `main` commit `bb27568`, merged on 12 December 2026 in
  [pull request 58](https://github.com/jpantsjoha/ai-native-developer-experience/pull/58) and
  independently reviewed for release on 25 December. It ships `target-solution-architecture`
  (28 skills), the week-six TSA adoption stages, the opt-in `foundations-check` templates,
  the profile's source-of-truth tables, draft `TCO-001` and [ABOUT.md](../ABOUT.md).
- [v0.8.1](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.1)
  (1 December 2026) carried the control-scope freeze and three defect fixes.

The 0.6 line onward keeps the rename backward compatible: `devex-charter` for new
installs, `join-the-team` as a legacy alias. Existing installations do not update
automatically: follow the [migration guide](install/rebrand.md). The tag/release record
owns publication state; a version in a manifest alone is not publication. See the
[source-release decision](../architecture/decisions/ADR-003-source-release.md) and the
[CHANGELOG](../CHANGELOG.md).

## Merged, not yet released

- **0.9.1** is the patch release this tree prepares: the manifests read `0.9.1` and the
  [CHANGELOG](../CHANGELOG.md) carries its section. It adds the product maturity stages, the
  commit, pull request and release narrative templates, fixes to `foundations-check` and
  the corrected Codex migration guidance. The `v0.9.1` tag and release page own its publication state.

## Active policy and recent decisions

- **Control-scope freeze (30 November 2026; exemptions on 12 and 25 December 2026):** Policy,
  exemptions and exit rule are owned by [ROADMAP](ROADMAP.md) (Milestone 3 is the active
  priority for `v0.10.0`).
- **[ADR-007](../architecture/decisions/ADR-007-canonical-adr-format.md) accepted
  (30 November 2026):** JP ratified the canonical ADR format and Python 3.9+ local floor
  decision (shipped in `v0.7.1`,
  [pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46)).

## In progress

- **Design harness follow-ups:** `design-steward`, `literal_ratchet.py`, hook templates
  and existing-repo adoption flags landed in
  [v0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0)
  (first adopter: DevDash); the three `v0.8.0` defects (#53, #54, #55) are fixed on `main`
  in [pull request 57](https://github.com/jpantsjoha/ai-native-developer-experience/pull/57)
  for `v0.8.1`. Remaining open follow-ups:
  [issue #52](https://github.com/jpantsjoha/ai-native-developer-experience/issues/52)
  (first-setup `make doctor` warnings) and preserving `.claude/settings.json` formatting
  on registration (cosmetic, tracked in development issue 38). Codex still rejects the
  legacy `join-the-team` alias, so those installs cannot upgrade in place (open, development
  issue 42). Both C4X diagrams now cover
  all 28 skills (`design-steward` and `target-solution-architecture` included).
- **Adoption modes and the human-in-the-loop queue**: specification
  [AMH-001](../requirements/ADOPTION-MODES-HITL.md) and
  [ADR-006](../architecture/decisions/ADR-006-adoption-modes-and-hitl-queue.md) were
  accepted on 20 November 2026. Milestone 5 on the [roadmap](ROADMAP.md) owns the
  FR-by-FR built vs. paused inventory (net-new controls paused under the 30 November 2026
  scope freeze).
- **The orchestrator as the default entry**: released in 0.7.0 (session commands aligned in
  0.7.1, [pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46)).
  All 26 specialist skills (including `design-steward` and `target-solution-architecture`)
  pass `tests/test_orchestrator_entry.py` for entry, routing table and proof declarations.
  Live routing evaluation on Claude Code and Codex predates `design-steward` and
  `target-solution-architecture` (24 specialists covered; new prompts pending). See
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
