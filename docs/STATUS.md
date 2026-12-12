# Delivery status

## Current release

As of 12 December 2026 the latest published release is
[v0.8.1](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.1)
(released 1 December 2026 on `main` commit `05096e2`, shipping
[pull request 56](https://github.com/jpantsjoha/ai-native-developer-experience/pull/56)
and [pull request 57](https://github.com/jpantsjoha/ai-native-developer-experience/pull/57):
`ADR-007` acceptance, the 30 November 2026 control-scope freeze, and surgical defect fixes
for [#53](https://github.com/jpantsjoha/ai-native-developer-experience/issues/53),
[#54](https://github.com/jpantsjoha/ai-native-developer-experience/issues/54), and
[#55](https://github.com/jpantsjoha/ai-native-developer-experience/issues/55)).
Earlier [v0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0)
(26 November 2026) introduced `design-steward`, `scripts/literal_ratchet.py`, the hook
templates, existing-repo adoption flags, and `scripts/hitl_queue.py`.
The 0.6 line onward keeps the rename backward compatible: `devex-charter` for new
installs, `join-the-team` as a legacy alias. Existing installations do not update
automatically: follow the [migration guide](install/rebrand.md). The tag/release record
owns publication state; a version in a manifest alone is not publication. See the
[source-release decision](../architecture/decisions/ADR-003-source-release.md) and the
[CHANGELOG](../CHANGELOG.md).

## Merged, not yet released

- **0.9.0** is the minor release candidate in
  [pull request 58](https://github.com/jpantsjoha/ai-native-developer-experience/pull/58):
  the manifests read `0.9.0` and [CHANGELOG](../CHANGELOG.md) carries its section. It
  ships `target-solution-architecture` (28 skills), the week-six TSA adoption stages,
  opt-in deterministic `foundations-check` and `foundations-config` SessionStart /
  SA-tracker templates, the operating profile's linked-repository and external
  source-of-truth registry tables, draft `TCO-001`, [ABOUT.md](../ABOUT.md), the updated
  [README.md](../README.md) Charter overview, and updated 28-skill C4X diagrams (vertical
  4-band operating model and full delivery-value orchestration). Publication is recorded
  under Current release once the `v0.9.0` tag and GitHub release are verified.

## Active policy and recent decisions

- **Control-scope freeze (30 November 2026; exemption #3 on 12 December 2026):** Policy,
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
  on registration (cosmetic, tracked in development issue 38). Both C4X diagrams now cover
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
