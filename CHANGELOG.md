# Changelog

Material changes to the public harness are recorded here. Public-source attribution is
included only where a change directly adopts or discusses an external pattern.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This project
does not infer a repository release number from the internal version of one document or
operating-manual asset; from 0.1.0 the changelog tracks the plugin
packaging version (originally `join-the-team`, now DevEx Charter) declared in the harness manifests.

## [Unreleased]

## [0.9.2](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.9.2) — 2026-12-29

This opt-in pilot leaves the full delivery trial for v0.10.0.

### Added

- Optional [outcome contract](requirements/OUT-001.md) for release decisions. Existing policies remain valid.

### Changed

- Explained how a team decides what to build, verifies a change and observes its
  effects. Added a [worked example](docs/DELIVERY-RECORDS.md#following-one-change)
  and separated the Charter trial from a possible later Software Factory trial.
  Added [three C4X views and pilot findings](docs/SOFTWARE-FACTORY.md).
  No new automatic checks, agent runner or installation changes.

## [0.9.1](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.9.1) — 2026-12-25

A patch number although it adds guidance: `v0.10.0` is reserved for the delivery-value trial
(Milestone 3), and nothing here is enabled by default.

### Added

- Product maturity stages S0 to S3, with measurable entry triggers and stage-aware gates, in
  the `delivery-orchestrator` workflow audit; the operating profile gains `Stage`,
  `Stage evidence` and `Next stage triggers`, and `release-readiness`, `cloud-checkup` and
  `cost-guardrail` point to the model. `test-strategy` gains an environment-parity rule. The operating-model validator does
  not yet warn on a missing stage. Development pull request 45.
- Operating manual 2.3.0: the product stage decides which gates are mandatory. Projects
  adopted at 2.2.0 or earlier keep their pinned copy until they choose to re-adopt.
- Commit, pull request and release narrative contract in
  [DELIVERY-RECORDS](docs/DELIVERY-RECORDS.md#commit-pr-and-release-narrative), with portable
  commit, PR and release-notes templates, used by `github-manager`, `release-manager` and
  `wrap-it-up`. Development pull request 47 (issue 46).

### Fixed

- The migration and Codex install guides said a `join-the-team` install keeps working on
  Codex. It cannot upgrade in place; both guides now give the two commands to move to
  `devex-charter`. The packaging test for this mismatch is still open (development issue 42).
- `foundations-check`: `agreed` now counts only when bare or followed by a version or date, so
  `agreed, not yet` no longer passes; a note or name after it is reported as not agreed.
  Extreme dates, week numbers and deeply nested JSON give a visible configuration error or the
  default instead of a traceback, unclosed HTML comments no longer make the scan slow, and
  `docs_repo` no longer accepts a bare `..`. Regression tests in
  `tests/test_foundations_check.py`. **Upgrade:** adoption never overwrites a copied hook, so
  delete `.devex/hooks/foundations-check.py` and re-run `--adopt foundations-check`.
- Corrections to 0.9.0 text: the Antigravity guide's skill count, `TCO-001` pointing to an
  unpublished branch, when the `foundations-check` hook runs, and a changelog line about an
  outline that no released version contained. 0.9.0 also moved Milestone 3 from `v0.9.0` to
  `v0.10.0` without saying so here.

## [0.9.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.9.0) — 2026-12-12

### Added

- `target-solution-architecture` skill: creates, updates and reviews an engagement's target
  solution architecture (TSA) from its intent, with an eleven-section outline, C4 views as
  text (C4X), a solution architecture tracker that records deltas by vector (scope, build,
  design, sources, naming, funding, platform, standards), and a facts, coherence, research
  and quality review before a version leaves draft. Exempted from the control-scope freeze
  by JP on 12 December 2026.
- Week-six TSA milestone in `operating-model-bootstrap` (initialised, customised, enabled),
  with opt-in deterministic `foundations-check` and `foundations-config` SessionStart /
  CLI templates (`hooks/templates/foundations-check.py`, `make foundations`,
  `--adopt foundations-check --adopt foundations-config --register-settings`) that report
  the week-4/6 TSA milestone, 30-day review freshness, and open/aging SA-tracker deltas by
  vector; TSA cross-check, architect delta nudge, and routing table entry in
  `delivery-orchestrator` (pinned by `test_routing_table_lists_every_skill`).
- Linked repositories, canonical systems of record (source of truth), and external
  context/connector sources (`record` vs `signal`) tables in
  `PROJECT-OPERATING-PROFILE.template.md` and `/devex-charter:init`; draft specification
  [TCO-001](requirements/TEAM-CONTEXT-ONRAMP.md) for teammate on-ramp (`--join`) and
  cross-host context parity.
- Updated both C4X diagrams (`operating-model.c4x` upgraded to the vertical four-band
  partner/challenger layout; `delivery-value-orchestration.c4x` updated with
  `design-steward` and `target-solution-architecture`) and re-rendered both SVGs for all
  28 skills.
- Added [ABOUT.md](ABOUT.md) explaining the PDLC-over-SDLC thesis, management habits,
  honest team-size scope (solo, GDE community validation, and two ~12-person team
  deliveries), and links to the companion Substack essays, website, book and LinkedIn;
  added Charter definition, default documentation structure and source-of-truth choice
  to [README.md](README.md).

## [0.8.1](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.1) — 2026-12-01

### Fixed

- `records-guard` and `bashwrites` (plus synced `operating-model-bootstrap` design-harness
  mirrors): match protected paths with Unicode canonical caseless normalisation
  (`NFD -> casefold -> NFD`) and normalised Windows pattern slashes, case-fold external
  write verbs and pass-through wrappers (including `/usr/bin/command`) while keeping shell
  builtins (`cd`, `pushd`, `eval`, `exec`) exact-case and preventing wrapped or
  path-qualified `cd` (`COMMAND cd`, `env cd`, `/usr/bin/cd`) from shifting tracked `cwd`.
  Closes [#53](https://github.com/jpantsjoha/ai-native-developer-experience/issues/53)
  ([pull request 57](https://github.com/jpantsjoha/ai-native-developer-experience/pull/57)).
- `scripts/hitl_queue.py` and `HITL/OPERATOR/README.md`: refuse `migrate --yes` before
  creating directories or writing if the target queue path is tracked by Git or not
  git-ignored, warn during dry-run, and fail closed in both `validate` and `migrate` when a
  `.git` marker exists but `git` fails or is unavailable.
  Closes [#54](https://github.com/jpantsjoha/ai-native-developer-experience/issues/54)
  ([pull request 57](https://github.com/jpantsjoha/ai-native-developer-experience/pull/57)).
- `tests/test_adoption_gaps.py`: set `PYTHONDONTWRITEBYTECODE=1` in the isolated subprocess
  environment so stock macOS `/usr/bin/python3` does not write
  `~/Library/Caches/com.apple.python/*.pyc` into the temporary `HOME`, restoring 100% pass
  on stock macOS Python 3.9.6 (311 tests OK).
  Closes [#55](https://github.com/jpantsjoha/ai-native-developer-experience/issues/55)
  ([pull request 57](https://github.com/jpantsjoha/ai-native-developer-experience/pull/57)).

### Changed

- [ADR-007](architecture/decisions/ADR-007-canonical-adr-format.md) (canonical ADR format
  and macOS Python 3.9+ floor, shipped in `v0.7.1`) accepted by JP on 30 November 2026
  ([pull request 56](https://github.com/jpantsjoha/ai-native-developer-experience/pull/56)).
- Control-scope freeze recorded in [docs/ROADMAP.md](docs/ROADMAP.md) (accepted by JP on
  30 November 2026): net-new defensive and code-quality controls are frozen while
  Milestone 3 (`OUT-001` Value Outcome Contract and a bounded delivery-value trial) takes
  priority for `v0.9.0`
  ([pull request 56](https://github.com/jpantsjoha/ai-native-developer-experience/pull/56)).

## [0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0) — 2026-11-26

### Added

- Operator queue tooling and self-adoption: `scripts/hitl_queue.py validate` checks the
  AMH-001 table, that each queue file is git-ignored and untracked, and real dates;
  `migrate --source FILE [--yes]` is a dry run by default, idempotent, and never edits the
  source. `HITL/OPERATOR/README.md`, the ignore rule and a `hitl` target in `make check`;
  this repository's open operator items moved to its local queue. Development pull
  request 35 (issue 11). First adopter: DevDash.
- Adoption into existing repositories (development pull request 37, issue 32):
  `operating-model-bootstrap --adopt-only` adds the harness without touching existing
  records; `--register-settings`, `--install-precommit` and `--make-targets` wire the hooks,
  a chaining pre-commit and the make targets. `bashwrites.py` resolves Bash writes (cd, globs,
  variables, `bash -c`, interpreters, `git -C`) to the checkout that owns each path;
  `records-guard` judges resolved writes by that checkout and falls back to its text
  heuristic only without the resolver. `config-guard` protects harness config.
  `literal_ratchet.py --check-raise BASE_REF` requires a listed raise note and exits 2 when
  the base ref does not resolve. `registration_audit.py` and `gate_log.py` added.
- `design-steward` role skill (27 skills): a project's design baseline is the authority for any
  UI change; method, proof required and reviewer checklist; platform references (Apple HIG,
  Material 3, GNOME HIG, KDE HIG) are fetched and quoted with a read date, never recalled.
  Routed by `delivery-orchestrator`. Development pull request 29 (issue 28).
- `scripts/literal_ratchet.py`: stack-neutral ratchet over hard-coded literals (JSON config,
  standard library); a count may fall, never rise. Tests for Swift, CSS and TSX.
  Development pull request 29.
- Hook templates `records-guard`, `ui-context`, `post-edit-ratchet` (allow or deny, never ask),
  adopted opt-in with `operating-model-bootstrap --adopt`. Development pull request 29;
  follow-ups (redirect false positives, unborn branch, `preserved` wording, 27-skill count)
  in development pull request 31 (issue 30). First adopter: DevDash; adoption gaps in
  issue 32.

## [0.7.1](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.7.1) — 2026-11-26

### Added

- [INTEGRATIONS.md](INTEGRATIONS.md#context-graph): a Context graph lane with Trail-code
  (formerly graft; npm `@trailhq/trail-code` 0.30.5, MIT) and Graphify (PyPI `graphifyy`
  0.9.120, Apache-2.0), each with what leaves the machine and what it writes. Also a source
  and data-egress table for every companion, for recommending them on client work,
  including content that caveman's routing sends and its telemetry opt-out does not stop.
  [Pull request 45](https://github.com/jpantsjoha/ai-native-developer-experience/pull/45).

### Changed

- ADR format: `the-architect` and `operating-model-bootstrap` now teach the format the
  delivery validator enforces (`architecture/decisions/ADR-NNN-<slug>.md`, `## Status`
  of Proposed, Accepted, Rejected or Superseded). This reverses the 0.1.6 convention
  (`ADR/ADR-NNNN-<slug>-DRAFT.md`, lowercase `draft | approved | superseded`); adopters
  who followed 0.1.6 have a migration note. Recorded in
  [ADR-007](architecture/decisions/ADR-007-canonical-adr-format.md) (Proposed). Proof:
  a test validates the skill's ADR template with `validate_delivery.py`; a repository-wide
  guard fails on the old convention. [Pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46).
- Python floor is now 3.9+ (stock macOS `/usr/bin/python3` is 3.9.6), down from 3.10+.
  Proof: `make typecheck test PYTHON=/usr/bin/python3`, 208 tests OK.
  [Pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46).

- [INTEGRATIONS.md](INTEGRATIONS.md#evaluated-companions): every companion re-verified on
  2026-11-25 against its GitHub release, `plugin.json` and licence. superpowers 6.1.1 →
  7.0.2, impeccable 3.9.1 → 4.11.0, ui-ux-pro-max 2.6.2 → 2.15.0 (MIT), caveman 1.9.0 →
  4.2.0 (Apache-2.0), ponytail 5.3.3 (MIT). The column now says "upstream version", because
  these are upstream releases, not re-tested pins; only ponytail 5.3.3 was run once, in the
  exploratory test below. ui-ux-pro-max and caveman link to their
  repositories instead of a listing site. [Pull request 45](https://github.com/jpantsjoha/ai-native-developer-experience/pull/45).
- [Context-graph freshness](docs/CONTEXT-GRAPH-FRESHNESS.md): records graft's rename to
  Trail-code and the reference pin moving from 0.10.1 to 0.30.5, and adds guardrails for
  `trail init` (it reads past Claude Code transcripts and PR review comments) and for
  telemetry being on by default. `scripts/context-graph-refresh.sh` now defaults to
  `DO_NOT_TRACK=1 npx -y @trailhq/trail-code@0.30.5 build`. Proof: the guard ran against a
  global install of 0.30.5 (build, `FRESH` skip, rebuild on change, `--force`); the `npx`
  fetch itself was not exercised. The page also notes that `trail build` edits
  `.gitignore` and adds `.ignore`, and that the default `CGF_EXTS` misses shell scripts.
  [Pull request 45](https://github.com/jpantsjoha/ai-native-developer-experience/pull/45).
- [INTEGRATIONS.md](INTEGRATIONS.md#tested-with-this-harness-2026-11-25): an exploratory
  token-use test of Trail-code 0.30.5 and ponytail 5.3.3 on this repository (3 tasks, one
  run per cell, Sonnet): all answers correct in every condition, no saving shown, and too
  few runs to establish a gain or a loss. Also a local Graphify 0.9.119 test:
  `GRAPHIFY_BACKEND=none` skips Markdown, and a failed Ollama backend still exits 0.
  Recommendation: ponytail when bootstrapping a new repository, Trail-code only for
  code-heavy repositories, Graphify as a personal tool. [Pull request 45](https://github.com/jpantsjoha/ai-native-developer-experience/pull/45).
- [frontend-performance-audit](skills/frontend-performance-audit/SKILL.md) and the
  `.agents/mcp_config.json` template: `chrome-devtools-mcp` pinned to 1.14.0 (was 1.6.0),
  with `--no-performance-crux` beside `--no-usage-statistics` for client work. The skill
  says the upstream Claude Code plugin sets neither opt-out, replaces the renamed
  `--experimentalPageIdRouting` flag with `--pageIdRouting`, notes the required `pageId`,
  traces cold loads with `ignoreCache: true`, and counts 14 heap tools (was 12), 13 of
  which need `--memoryDebugging`. Checked against the upstream reference at 1.14.0. [Pull request 45](https://github.com/jpantsjoha/ai-native-developer-experience/pull/45).

### Fixed

- `/devex-charter:get-it-done`, `:sitrep` and `:wrap-it-up` now enter through
  `delivery-orchestrator` before loading their skill, as AMH-001 FR-6 requires; before,
  they bypassed it. Proof: `tests/test_orchestrator_entry.py`.
  [Pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46).
- `make typecheck` compiles every Python file under `scripts/`, `tests/` and `skills/`
  (four were skipped) and runs `bash -n` on every shell script (none were checked). It
  fails closed on a syntax error, a missing hook or a failed discovery. Proof:
  `tests/test_typecheck_gate.py`.
  [Pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46).
- `make test` crashed on Python 3.9 (`zip(..., strict=False)` in
  `validate_operating_model.py`). README skill count corrected to 26. Antigravity tool
  map and verify steps updated to current tool names.
  [Pull request 46](https://github.com/jpantsjoha/ai-native-developer-experience/pull/46).

## [0.7.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.7.0) — 2026-11-20

### Added

- The routing evaluation also runs on Codex (`scripts/routing_eval.py --host codex`).
  Codex, 18 prompts, one run each: the orchestrator loaded first for 17 (1 before) and the
  expected role for 18 (17 before). See [evals/routing](evals/routing/README.md).
  Development pull request 22.
- README: an opening paragraph on the bottom-up journey to an agentic enterprise and the
  two adoption modes; DevDash marked as coming soon. Proof: markdown lint exit 0,
  independent review PASS. See [the adoption modes](README.md#two-adoption-modes) and
  [DevDash companion](README.md#devdash-companion). Development pull request 22.
- README: the operating model and the skills flow, both drawn in C4X (`c4-model` theme;
  sources and SVGs in `docs/diagrams/`). The operating model shows who sets goals, the
  orchestrator as the designed entry point, the role groups, what is read and the
  deterministic checks, and says where today's routing is narrower than the design. The
  skills flow shows all 26 skills in six stages with the five human decisions. Also the
  solo and team adoption modes, and a comparison with nine widely used harness projects,
  star counts read 20 November 2026. Proof: C4X render exit 0 for both diagrams, 26 of 26
  skills in each, independent review PASS on each merged head. See the
  [operating model source](docs/diagrams/operating-model.c4x) and the
  [skills flow source](docs/diagrams/delivery-value-orchestration.c4x). Development pull
  requests 12, 13 and 17; public pull request 43.

- Specification [AMH-001](requirements/ADOPTION-MODES-HITL.md) and
  [ADR-006](architecture/decisions/ADR-006-adoption-modes-and-hitl-queue.md), both
  Accepted: solo and team adoption modes, a local uncommitted human-in-the-loop queue at
  `HITL/OPERATOR/`, and the rule that delivery work enters through the orchestrator.
  The routing rule is built (see Changed); the adoption modes and the queue are not.
  Proof: `make check` exit 0, independent review PASS.
  Development pull request 14; public pull request 43.
- A routing evaluation: 18 fixed prompts from six kinds of people, a headless runner
  (`scripts/routing_eval.py`) and recorded results. See
  [evals/routing](evals/routing/README.md). Development pull request 19.

### Changed

- `delivery-orchestrator` is the default entry for every delivery ask. It reads the
  records, then loads the role's skill. `using-the-harness` and the session-start pointer
  send delivery asks there; one direct call remains, a bounded question that changes
  nothing. Each of the 24 specialist skills names the orchestrator as its entry and the
  check that proves its output, or says there is none. Quality has no separate entry
  skill: the orchestrator sequences `test-strategy`, `domain-validator`,
  `adversarial-gate` and `pr-reviewer`. Proof: `make check` exit 0 with 198 tests;
  on Claude Code the orchestrator loaded first for 16 of 18 prompts (1 before) and the
  expected role for 17 (9 before), one run per prompt, one host. See the
  [routing evaluation](evals/routing/README.md) and the
  [orchestrator skill](skills/delivery-orchestrator/SKILL.md). Development pull request
  19; public pull request 43.
- Delivery records: one records task after each merge batch updates `ROADMAP`, `STATUS`
  and `CHANGELOG` together; builders no longer edit them and every entry links its issue
  or pull request (`docs/DELIVERY-RECORDS.md`, `delivery-orchestrator`, `get-it-done`,
  `wrap-it-up`). Proof: `make check` exit 0. See the
  [reconciliation rule](docs/DELIVERY-RECORDS.md#reconciliation-one-records-task-per-merge-batch).
  Development pull request 1; public pull request 43.

## [0.6.1](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.6.1) — 2026-11-09

Merged to `main` on 9 November 2026 in [PR #42](https://github.com/jpantsjoha/ai-native-developer-experience/pull/42)
and released on 20 November 2026 as [v0.6.1](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.6.1).

### Added

- `docs/HOST-CAPABILITIES.md`: how each host (Claude Code, Codex, Kimi, Antigravity,
  OpenCode as a candidate) loads and enforces the contract, with a dated citation of the
  Harness Leaderboard and Harness Lens method: the best harness depends on the model, and
  the most effective setup is the one tuned to your own team's ways of working.
- `docs/install/opencode.md`: candidate support through existing skills and `AGENTS.md`
  discovery; not yet verified by a live run.
- Routing receipts record host/harness and version; comparisons pin it and may use
  repeated attempts with paired confidence intervals.
- ClaudePluginHub badge in the README.
- `wrap-it-up` skill (closes a frozen in-flight set to a clean baseline) and three
  session commands: `/devex-charter:get-it-done`, `:sitrep` and `:wrap-it-up` (26 skills,
  6 commands).

## [0.6.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.6.0) — 2026-11-09

Released 2026-11-09 as [v0.6.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.6.0).

### Changed

- Backward-compatible rename ([ADR-005](architecture/decisions/ADR-005-complete-devex-charter-rename.md)):
  `devex-charter` is the name for new installs; the marketplace stays
  `join-the-team-marketplace` and lists `join-the-team` as a legacy alias of the same
  plugin, so every published `join-the-team` install command keeps working. The
  orientation variable is `DEVEX_CHARTER_ORIENTATION`; `JOIN_THE_TEAM_ORIENTATION` is
  still read when the new variable is unset (tested). The packaging validator accepts
  only declared aliases that share the primary entry's source and version.
- Operating manual 2.2.0: named handoffs H1–H4 as acknowledged records on existing
  transitions (no new states); an R2/R3 no-progress limit (activity is not progress);
  lane cleanup in the COMPLETE guard, integration duties and pre-merge checks. Projects
  adopted at 2.1.0 keep validating against their pinned copy.
- One Definition of Done ladder in the delivery workflow template and a crosswalk of
  the four state vocabularies in `docs/DELIVERY-RECORDS.md`. The TypeScript gate table
  in `DEVELOPER_EXPERIENCE.md` is now labelled as an example.
- Workflow template: duplicate review-ceiling controls merged; no-progress limit,
  handoff location and hygiene report added as project controls. Profile and checkpoint
  templates gain optional `no_progress_limit`, `handoffs` and push-custody fields.
- `get-it-done`, `delivery-orchestrator` and the Council loop-recovery reference use the
  same handoff, limit and cleanup rules. `spec-first-delivery` offers an optional
  `parking-lot.md` for unresolved items.

### Added

- `scripts/lane_hygiene.py` and `make hygiene`: a read-only report of removable worktrees,
  merged local and remote branches, stale worktree metadata and plugin registrations for
  deleted paths. It recognises merge, rebase and squash integration offline (`--pr-state`
  also asks `gh`, and requires the PR to target the base), prints shell-quoted suggested
  commands and never runs them. Lanes holding merge commits are never judged by
  `git cherry` alone; lanes with no commits of their own (fresh or fast-forwarded) are
  review-only; remote branches are judged against the same remote's base, on one remote,
  and long-lived names are never candidates. Removal candidates name any ignored files
  (such as `.env`) that removal would delete. Local long-lived branches are never
  candidates either. Patch-id matching cannot see a later revert on the base, so the
  report suggests and a person decides. Fixture tests include a no-mutation check of
  refs, worktrees, status and stat-stale worktree indexes.
- A plugin icon, `.claude-plugin/icon.svg`, which `claude plugin validate` looks for.

- `make planning`: offline required-document, ID/state, parent/dependency,
  supersession, local-link and Done-evidence checks with negative CLI fixtures,
  wired into `make test`. Structural validation does not authenticate review or prove
  release.
- Existing skills and the bootstrap workflow gain outcome traceability, evidence
  levels, task/model/effort routing, council failure semantics, maturity exits,
  artifact promotion and commercial experiment feedback.

### Fixed

- Per-call cost formula grouping in `cost-guardrail`.

### Removed

- The `contextFile: ./CLAUDE.md` entry under `com.anthropic.claude-code` in the root
  `plugin.json` (shipped in v0.5.0): Claude Code does not load a plugin-root `CLAUDE.md`,
  and that file is the maintainer adapter, not adopter context.

## [0.5.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.5.0) — 2026-11-06

Source change: PR #35. First release under the DevEx Charter name. This is a pre-1.0
identifier break: installed `join-the-team` plugins do not update to it automatically.

### Changed

- Rebrand the plugin as DevEx Charter (`devex-charter`) across portable,
  Claude, Kimi and Gemini manifests, commands, README and installation guidance
  ([#34](https://github.com/jpantsjoha/ai-native-developer-experience/issues/34)).
  Keep the repository, legacy marketplace identifier and orientation environment
  variable stable. Follow the [migration guide](docs/install/rebrand.md); live host
  migration and upstream directory listings are separate, unverified gates.
- Plan the paired harness delivery benchmark and coordination pilot; no runtime change.

## [0.4.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.4.0) — 2026-10-16

Source changes: PRs #28, #31 and #33. Existing project files remain preserved on
upgrade; reconcile adopted workflows deliberately. No automatic global update.

### Changed

- Maintain the golden thread from evolving requirements and vision through roadmap,
  GitHub tickets, acceptance checks, independent adversarial review and release links.
  Add Product Owner, CXO oversight and test-strategy capabilities; reconcile records
  and safely clean up integrated work. Keep root agent instructions identical and
  session orientation compact by default (#32). Existing adoption files are preserved.

- Resolve plugin bootstrap, inspection and validation scripts from the installed package
  while targeting the consumer project. Generated adapters support project/user installs;
  adoption guidance covers shared planning, tickets, model choice, checks and route to live
  (#32). Existing project records and explicit authority remain in control.

- Select Luna high for the bounded, independently checked read-only routing pilot,
  retaining Sol medium as the baseline. Version the policy and receipts as v2; historical
  medium benchmarks remain unchanged and do not qualify high or establish savings.

- Update the `join-the-team` README listing links to
  [Agent Plugins Directory](https://agent-plugins.directory/jpantsjoha/join-the-team).

- Add a guarded instruction-based model-routing pilot, Codex discovery adapter,
  reversible mode and private measurement guidance (#30). Keep portable routing guidance
  with the skills and generate adopter-specific adapters through bootstrap. No automatic
  dispatch, telemetry or consumer activation; efficiency gains remain unproven.

- Define provider-neutral independent Council review and bounded loop recovery in the
  existing skills. Preserve finding history and local subscription authority.
- Make the optional review helper fail closed with exact input/candidate receipts and
  an explicit executable-adapter seam. Offline regressions use fake providers only.
- Clarify conversation-to-requirement acceptance, skill maintenance ownership, early
  operational handover dependencies and fixed-quality-floor improvement measurement.

- Reconcile CI and release guidance with the project's approved delivery mode (#27),
  separating authorised builds from artifact-gated promotion. Extend the existing
  operating-model validator with opt-in release structural preflight, candidate and
  decision binding, and required local evidence checks. Existing adopters must wire
  the gate explicitly; structural PASS is not release approval or observed delivery.

## [0.3.0] — 2026-09-14

Five skills in, four folded into one, and the delivery records made a first-class part of the
contract. Every count, manifest and install guide is checked by `make check`; the package was
reviewed by a second model before merge.

### Added

- **`cloud-checkup`** — a read-only SRE checkup of a GCP project: deterministic probes of the
  edge, Cloud Run, seven-day error logs, Cloud Scheduler, alerting, Secret Manager and IAM, the
  data stores and the machine's own scheduled jobs, audited into one fixed status table
  (LIVE / WARNING / RED / INCONCLUSIVE) with evidence and a single `OVERALL:` line. Runs in
  session or headless on a schedule; never deploys, mutates or restarts anything. Ships a
  manifest template, launchd and cron templates, and a MongoDB Atlas module.
- **`frontend-performance-audit`** — measure Core Web Vitals (LCP, CLS, INP), page-load traces,
  throttled runs, Lighthouse scores and heap growth with `chrome-devtools-mcp`, including the
  routing rule that keeps the measurement instrument from overlapping a browser driver the
  harness already has. Measurement only; it never drives functional journeys.
- **`get-it-done`** — pursue a goal autonomously to a working outcome: decompose, branch, gate,
  review through an independent reasoner, merge, and bank the operator's decisions instead of
  blocking on them.
- **`cloud-expert`** — GCP, AWS, Azure and Alibaba Cloud guardrails folded into one skill with a
  reference file per vendor, so a workload is routed once rather than to one of four near-twins.
- **`system-performance-guardrail`** — the measure → attribute → act → verify → record loop for
  developer-machine contention (cloud-sync daemons, indexers, AI-tool MCP fleets, orphaned
  automation browsers), the L0–L4 optimisation scale, the test-hygiene contract for generated
  UI/UX/performance tests, and `scripts/perf-guardrail.sh`.
- **The four delivery records** (`docs/DELIVERY-RECORDS.md`): issues, `STATUS.md`,
  `ROADMAP.md`, `CHANGELOG.md` — one fact, one owner, and the rules that keep them from
  drifting (`ROADMAP` owns build order; `CHANGELOG` records the proven; an issue not filed is
  not started; `gated` means a test walks it, `shipped` means a person used it). Includes the
  six-question audit with a command for each answer.
- **Context-graph freshness as a day-0 capability** (`docs/CONTEXT-GRAPH-FRESHNESS.md`,
  `scripts/context-graph-refresh.sh`). A semantic code graph rots silently; this is an
  idempotent, lock-guarded, freshness-gated rebuild guard driven by git hooks, an agent
  SessionStart hook, or `--force`. Fed back from a live project where the graph had drifted
  five days and ~640 commits unnoticed. Portable via `CGF_*` env to any indexer and language,
  with the security guardrails from the graft review carried over.
- **`scripts/review-gate.sh`** — an on-demand second reviewer (Gemini via the `agy` or
  `gemini` CLI) for the staged diff or a PR. Opt-in from `.githooks/pre-commit` with
  `REVIEW_GATE=async|block` or `git config review.gate`; `make hooks` activates the
  version-controlled hooks.
- **`chrome-devtools` seam** in the `.agents/mcp_config.json` template, in Agent Plugins 1.0.0
  shape (pinned version, isolated profile, telemetry off). The governance notes — telemetry,
  CrUX calls, the open debugging port — live in the `frontend-performance-audit` skill.

### Changed

- **`delivery-orchestrator`** now owns the delivery-records baseline as its third job, beside
  decomposition and routing, and triggers when the records have drifted from reality.
- **`docs/WORKFLOW.md` — two invariants made explicit.** *Parallelism is earned by planning:* a
  task fans out only once it is an independently-shippable ticket with an acceptance contract,
  a DoD and its user journey. *The independent-reasoner gate runs at scope and at audit, not
  only at review:* disagreement is the signal, agreement is not proof, the accountable human
  overrides.
- **Session-start orientation is proportional.** The full `using-the-harness` orientation is
  injected only in a project that has adopted the operating model
  (`docs/operating-model/PROJECT-OPERATING-PROFILE.md`) or when
  `JOIN_THE_TEAM_ORIENTATION=full`; elsewhere a short pointer is injected so the harness stays
  discoverable without taxing every session (`=pointer` forces the short form, `=off` injects
  nothing). The injected banner now says which of the two it is.
- Skill count 21 → 22 (v0.2.3 → 0.3.0: five added, four folded into one) across `README.md`,
  `skills/README.md` and every install guide; version 0.3.0 in the root `plugin.json`, the
  Claude, Kimi and Gemini projections and the marketplace entry.

### Removed

- `gcp-expert`, `aws-expert`, `azure-expert`, `alibaba-expert` — folded into `cloud-expert`.
  Their guidance is unchanged; only the entry point moved. Route through `the-architect` or
  `cloud-expert` directly.

## [0.2.3] — 2026-08-07

Independent cross-model review of `v0.1.7..v0.2.2` found three defects in the conformance
gate itself. Every one passed the gate before the review — the validator that was supposed
to stop bad packaging was letting them through.

### Fixed

- **MCP transport fields were presence-checked, not type-checked.**
  `{"type":"stdio", "command":null}` and `{"type":"streamable-http","url":null}` both passed: the required-key
  check saw the key, then `isinstance` guards silently skipped every subsequent check. All
  transport fields are now type-validated — `command`, `url`, `args`, `env`, `headers`, `cwd`.
- **`cwd` accepted traversal outside the plugin root.** The published schema anchors only the
  *prefix* and defers containment to the client, so `./../outside` and
  `${PLUGIN_ROOT}/../outside` were accepted. The suffix is now normalised and any component
  that climbs above its declared root is rejected. `${PLUGIN_ROOT}/a/../b` still passes — it
  never leaves.
- **A malformed version shipped silently.** `version` is optional in the standard and SemVer
  only *recommended*, so `"banana"` repeated across all six manifests passed both gates. A
  **local** SemVer rule now applies, marked as stricter than the standard.

### Changed

- Negative fixtures 22 → 51. Every finding above has a test that fails without its fix.

### Fixed (second review round, before merge)

A second independent pass on the *fix itself* found two bypasses in the new checks:

- **`cwd` traversal missed Windows separators.** `./..\\outside` escapes on a Windows
  client but looked like one innocent component to a slash-only split. Both separators are
  now normalised before the depth check.
- **The SemVer rule accepted Unicode digits and a trailing newline.** Python's `\d` matches
  `٢`, and `$` permits `1.2.3\n`. Now ASCII `[0-9]` throughout, applied with `fullmatch()`.

### Fixed (third review round, before merge)

- **Explicit `null` passed on every optional MCP field.** `args`, `env`, `cwd` and `headers`
  set to `null` were treated as absent, because `.get(k) is not None` cannot distinguish a
  missing key from a present null. Now checked by key membership. Omitting the field still
  passes — the fixture asserts both.

### Fixed (fourth review round, before merge)

- **A lexical `..` check could not see an in-root symlink pointing outside.**
  `${PLUGIN_ROOT}/escape/work`, where `escape` symlinks to `/tmp/outside`, counted as two
  ordinary components and passed while landing outside the package. Root-relative `cwd`
  values are now resolved on disk and checked for containment after symlink resolution.
  `${PLUGIN_DATA}` is client-managed and cannot be resolved at validation time, so it is
  exempt; an ordinary in-root directory still passes.

### Fixed (fifth review round, before merge)

- **A broken symlink slipped through containment.** `escape -> /not-yet-created` reports
  `exists() == False`, so the climb-to-nearest-ancestor loop walked straight past it to the
  root and accepted the path — which would escape the moment the client created the target.
  The loop now uses `os.path.lexists`, which sees the link itself.

### Fixed (sixth review round, before merge)

- **A doubled separator false-rejected a valid path.** `.//workdir` left `/workdir` after
  prefix stripping, and `root / "/workdir"` discards the root and yields an absolute path —
  so the validator reported an in-root directory as an escape. Leading separators are now
  stripped.
- **Unresolvable paths are treated as outside.** `Path.resolve()` can raise `RuntimeError`
  on symlink loops for some platforms and versions; only `OSError`/`ValueError` were caught.
  Hardening only — the crash was **not** reproduced on macOS/CPython here, where the loop
  resolved without raising.

### Fixed (seventh review round, before merge)

- **A POSIX validator accepted Windows-absolute symlink targets.** A symlink to `C:\out` or
  `\\server\share` reads as an innocent relative name on Linux/macOS, while the Windows
  client consuming the package treats it as absolute and starts the server outside the root.
  Symlink targets are now judged as text, covering drive-qualified, rooted and UNC forms.
  An ordinary relative symlink to a sibling directory still passes.

### Fixed (eighth review round, before merge)

- **`${PLUGIN_DATA}` traversal was accepted unverified.** That directory is client-managed
  and cannot be resolved at validation time, so `link/../work` survived the lexical
  depth check while escaping if the client made `link` a symlink. `..` is now refused for
  `${PLUGIN_DATA}` paths; plain paths under it still pass.

### Fixed (ninth review round, before merge)

- **Relative Windows traversal in a symlink target.** `escape -> ..\\outside` reads as one
  literal filename on POSIX but climbs a level on Windows. Relative targets containing a
  backslash are now evaluated under Windows separator semantics too. A net-zero target such
  as `sub\\..\\workdir`, which never leaves the root, still passes.
- **An ancestor symlink inflated the traversal budget.** With `alias -> .`, a lexical depth
  count treated `alias` as a real level, so `alias/dir/escape` could climb further than the
  directory actually sits. Depth is now computed from the *resolved* parent, which
  generalises the whole symlink-escape family rather than patching one more variant.
- **Traversal after a symlink is now refused outright.** How a `..` composes with a symlink
  depends on the *client's* platform, which this host cannot predict. Rather than chase each
  composition, a `cwd` that both crosses a symlink and climbs is treated as not provably
  contained. `..` without a symlink, and a symlink without `..`, both still pass.

## [0.2.2] — 2026-08-07

### Fixed

- **Three README links returned 404 on GitHub.** Inverting the skill layout in 0.2.1 made
  `.agents/skills/` a symlink, and GitHub's web UI does not traverse symlinked directories.
  Links to the skills library, `plugin-submission`, and `operating-model-bootstrap` all
  broke. They now point at the real `skills/` directory. Same fix applied in
  `DEVELOPER_EXPERIENCE.md`.
- **Install instructions told users to copy a symlink.** `README.md`, `BOOTSTRAP.md`, and
  `docs/install/codex.md` said to copy or vendor `.agents/skills/`; the canonical directory
  is `skills/`.
- **`docs/install/claude.md` described the pre-inversion symlink direction**, claiming
  `skills/` was the alias pointing at `.agents/skills/`. Reversed to match reality.

### Added

- **README now documents installation, configuration, usage examples, and troubleshooting**
  — the four things the Claude Plugin Hub creator guide asks for, and the two it scored this
  plugin as missing. New `Usage` (intent-to-skill routing table plus a worked risk-tiered
  example), `Configuration` (the three seams), `Troubleshooting` (six real failure modes with
  causes), and a `Verify the install` subsection.
- **Compliance with Agent Plugins 1.0.0 stated precisely**, citing the
  [Google announcement](https://developers.googleblog.com/agent-plugins-package-your-skills-tools-and-more/)
  and the standard's Technical Steering Committee. The conformance table now separates
  spec-required rules from local hygiene: the standard defines exactly two component types
  (skills, MCP), so commands and hooks are explicitly outside v1 (§7) and are declared as
  manifest extensions (§8.1). The package does **not** claim `.claude-plugin/` as a §8.2
  directory extension — those must be named after the namespace.

## [0.2.1] — 2026-08-07

Fixes two installability defects that only a live install into each client could surface.
0.2.0 reached `main` but was never tagged or released; 0.2.1 supersedes it.

### Fixed

- **Regression from 0.2.0: Antigravity stopped receiving its session-start hook.** Adding a
  root `plugin.json` switches `agy` into Agent Plugins mode, where it reads the hook manifest
  from `hooks.json` at the **package root** only; without a root manifest it uses legacy
  discovery and finds `hooks/hooks.json`. So the conformance work in 0.2.0 silently disabled
  a hook that worked in 0.1.7. Confirmed by a single-variable test: adding only
  `plugin.json` to an otherwise untouched v0.1.7 tree flips `hooks: 1 processed` to
  `hooks: skipped (not found)`. Both manifests now ship, and the validator requires them
  byte-identical.
- **A conformant client could install the plugin and find zero skills.** `skills/` was a
  symlink to `.agents/skills/`; Codex's install cache drops symlinks, so the standard's
  fixed discovery location vanished on install. The layout is inverted: **`skills/` is now
  the real directory** and `.agents/skills/` the relative alias for runners that discover
  there natively. The validator now fails if `skills/` is ever a symlink again.
- **The session-start hook no longer depends on a single discovery path.** It reads
  `skills/` first and falls back to `.agents/skills/`, so it survives whichever alias an
  installer drops.

### Changed

- Canonical skills moved from `.agents/skills/` to `skills/`. Existing `.agents/skills/...`
  paths keep working through the alias, so no adopter reference breaks.
- `.kimi-plugin/plugin.json` points `skills` at `./skills/`.

### Known limitations

- Installing via `codex plugin add` yields no `.agents/skills/` alias — Codex's install cache
  flattens the package and drops symlinks. All 21 skills are present at `skills/`, the
  standard's fixed location, which is exactly why the real directory now lives there. Use
  `.agents/skills/` only for a repository checkout.

## [0.2.0] — 2026-08-07

> Merged to `main` but never tagged or released; superseded by 0.2.1.

### Added

- **Agent Plugins 1.0.0 conformance.** The plugin now ships a root `plugin.json` — the
  portable entry point required by
  [Agent Plugins 1.0.0](https://agent-plugins.org/specification) — and its skills are
  checked against [Agent Skills](https://agentskills.io/specification). The four vendor
  manifests (`.claude-plugin/`, `.claude-plugin/marketplace.json`, `.kimi-plugin/`,
  `gemini-extension.json`) stay as client projections and are now *declared* through the
  standard's `extensions` block under `com.anthropic.claude-code`,
  `com.google.gemini-cli`, and `ai.moonshot.kimi`, instead of being left for a client to
  discover by convention.
- **A conformance gate, not a conformance claim.** `make spec-conformance` runs
  `scripts/validate_plugin.py --spec-only` — standard-library Python, offline, reporting
  as its own CI job. It validates the root manifest shape, skill frontmatter (name
  pattern, directory match, description limits), path safety on the `skills/` fixed
  location, and MCP configuration should a root `mcp.json` ever be added. Backed by 22
  negative fixtures, because a validator that only ever passes is decoration.
- **[ADR-002](architecture/decisions/ADR-002-agent-plugins-spec-conformance.md)** recording
  the four decisions and their costs: keep `.agents/skills/` canonical behind the `skills/`
  symlink, ship no root `mcp.json`, keep vendor directories unrenamed, and accept the
  obligation to re-read the published schemas on any specification version bump.

### Changed

- **Skill validation now covers the whole Agent Skills contract.** The previous check read
  only the frontmatter `name`; `description` presence and the 1024-character limit went
  unverified.
- **`.agents/mcp_config.json` corrected to spec shape.** Added `$schema` and an explicit
  `"type": "stdio"` per server, and moved the inline `_about` / `_note` / `_exposedTools`
  annotations into `DEVELOPER_EXPERIENCE.md`. Agent Plugins sets
  `additionalProperties: false` on server objects, so those keys would have made any copied
  file invalid. The file remains a template, never live configuration.
- **Author URL now points at <https://jpantsjoha.com>** across all manifests. The spec's
  `author` object permits exactly one `url`; an owned domain outlasts a platform profile.

### Known limitations

- The `skills/` alias is a relative symlink. A Windows checkout without symlink support
  (`core.symlinks=false`) replaces it with a plain text file holding the target path;
  enable developer mode or clone from an elevated shell. `git archive` in tar and zip
  form, and POSIX clones, preserve it — both verified.
- The conformance checker mirrors the published JSON schemas in Python rather than
  fetching them, so the validator runs offline. A specification version bump therefore
  requires re-reading the source schemas, not only editing the validator.

## [0.1.7] — 2026-07-23

### Added

- **Existing-repo requirement backfill.** Adopting into a repo that already has code no
  longer starts from a blank seven-area form. A read-only inspection pass
  (`inspect_repo.py`) reads manifests, tool configs, CI, `CODEOWNERS`, and docs and emits
  **inferred** findings — each a machine guess with an evidence pointer and a ready-to-paste
  `inferred — source: <evidence>; confirm: <role>` marker. It is strictly read-only,
  vendor-neutral, and **never infers authority** (roles/accountability stay human-owned).
  `init` now runs it for existing repos and confirms each field one at a time.
- **Provenance-aware operating profiles.** Profile fields can carry an `inferred` state
  alongside `verified` facts and `unknown` placeholders. The validator recognises it — a
  `seed` warns on unconfirmed inference, and promotion to `active` is **blocked** until a
  human confirms every inferred field. This is the gate that keeps machine-backfilled
  values from ever masquerading as owned facts.

## [0.1.6] — 2026-07-23

### Added

- A README **"What it looks like"** section with a live session screenshot.

### Changed

- `the-architect` and `operating-model-bootstrap` now teach a single, coherent ADR
  convention for adopting teams: ADRs live in `ADR/`, with a decision's lifecycle visible
  in both the filename postfix (`-DRAFT` / `-approved`) and an in-file `status:` field.
  This replaces the prior `architecture/decisions/` + inline-Status guidance.

## [0.1.5] — 2026-07-23

### Added

- `governance-guardrail`: checks proposed stack, data flows, and cloud choices against
  declared enterprise policies, compliance frameworks, and security controls. Never
  invents a policy position — surfaces gaps as explicitly owned unknowns. Triggered by
  `delivery-orchestrator` at R2/R3 classification; feeds into `adversarial-gate`.
- `release-manager`: governs the SemVer release process — versioning discipline,
  tag-based GitHub releases, changelog hygiene, and the ADR that confirms the release
  strategy is agreed. Distinct from `release-readiness` (deployment gate) and
  `github-manager` (CI infrastructure). Owned by `delivery-orchestrator`.

### Changed

- `operating-model-bootstrap`: added a **Project awareness** section formalising the
  seven areas that must be established or explicitly owned at init time (product vision,
  team roster, technical stack, tooling, cloud/governance, automation, delivery controls).
  Required areas block `seed` → `active` promotion. The bootstrap workflow now records
  init decisions as a baseline ADR (`architecture/decisions/ADR-0000-baseline-structure.md`)
  and a first `docs/STATUS.md` entry, alongside the initializer-seeded `docs/VISION.md`
  and `docs/ROADMAP.md`.
- `delivery-orchestrator`: routing table extended with `release-manager`,
  `governance-guardrail`, and `github-manager`; delivery controls (area 7) explicitly
  owned here.
- `using-the-harness`: routing table extended with `release-manager` and
  `governance-guardrail`.
- Skill count updated to 21 across README, install guides, and skills library index.

## [0.1.4] — 2026-07-23

### Added

- `github-manager`: a new skill for cost-effective, consistent GitHub operations —
  CI trigger rightsizing, Actions billing guardrails, issue and label discipline,
  branch-protection policy, and release-workflow governance. Brings the skill count
  to 19.

## [0.1.3] — 2026-07-21

### Added

- Added a public privacy policy describing the plugin's local behavior, optional external
  connections, data handling, and user controls for marketplace and directory review.
- Extended the operating-model initializer with project-neutral vision, delivery
  workflow, roadmap, status, and changelog seeds. Existing project planning records are
  preserved, while conflicting operating contracts and surface adapters still block the
  installation before writes begin.

## [0.1.2] — 2026-07-20

### Changed

- Normalised `LICENSE` to the canonical Apache License 2.0 text so GitHub and directory
  tooling can reliably detect the project's Apache-2.0 licence.

## [0.1.1] — 2026-07-20

### Added

- `plugin-submission`: a cross-harness gate for policy-backed plugin and skill-directory
  submissions, artifact eligibility, exact final confirmation, and durable receipts.

## [0.1.0] — 2026-07-20

First packaging of the harness as the `join-the-team` multi-harness plugin: one
canonical skill set and operating contract, thin per-harness adapters, drift-checked
in CI. Antigravity (Gemini) is a first-class, live-verified surface; Kimi Code,
Claude Code, and Codex adapters ship to spec.

### Added

**Operating model kernel**

- A released, immutable operating-manual 2.1.0 asset with a SHA-256-bound project profile.
- A safe, non-overwriting day-one initializer for new repositories.
- Thin `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` adapters carrying one protected contract.
- Deterministic offline validation for manual/profile binding, adapter drift, adoption
  state, checkpoints, and exact-candidate evidence manifests.
- A day-one adoption example, bootstrap guide, evidence manifest, and baseline skill map.

**Plugin packaging and distribution**

- `join-the-team` manifests for Kimi Code (`.kimi-plugin/`) and Claude Code
  (`.claude-plugin/` plus a marketplace entry), and a `gemini-extension.json` for
  Antigravity/Gemini surfaces.
- A session-start `using-the-harness` meta-skill that orients the assistant before any
  work; a Claude Code session-start hook that injects it (with an SDK-standard
  fallback for non-Claude runners); and `/join-the-team:bootstrap`,
  `/join-the-team:init`, and `/join-the-team:validate` slash commands.
- Antigravity capability layer: `references/antigravity-tools.md` tool mapping.
  Live `agy plugin install` verified on Antigravity 1.1.1 (17 skills + hook).
- Per-harness install docs (`docs/install/`) and a README plugin-install section.
- A plugin-packaging drift validator — manifest name/version sync, skill references,
  discovery alias, hook scripts — with regression tests wired into `make check`.

**Skills and team workflow**

- Cloud-expert family: `aws-expert`, `azure-expert`, and `alibaba-expert`, each pairing
  guardrails with official-source validation — documentation, live-docs MCP servers,
  and official GitHub foundations/agent-example repositories. `the-architect` routes
  cloud decisions to the matching vendor skill.
- `docs/WORKFLOW.md`: the skills dependency diagram (Mermaid), the requirement →
  ADR → ticket → evidence → status traceability chain, and the accountability model.
- A team-roster-and-escalation section in the profile template plus a
  `/join-the-team:init` command to capture named human owners and their channels.
- A live-documentation seam and a knowledge-base seam (SharePoint/Confluence/Google
  Drive) in `.agents/mcp_config.json`; the repo ADR stays the decision of record.

**Attribution and integrations**

- `NOTICE`: author attribution that derivative works must carry (Apache-2.0 §4(d)).
  The author section and `NOTICE` feature the forthcoming books (*Building the
  Agentic Enterprise on Google Cloud*, Packt; *Mastering Multi-Agent Systems on
  Google Cloud*, AVA Publishing).
- `INTEGRATIONS.md`: an evaluated companion-plugin map — reference never vendor,
  capability never authority, and a standalone guarantee.
- A companion-capabilities section in the project operating profile template.
- Narrow public-source attribution plus currency and usage caveats.

### Changed

- Relicensed from PolyForm dual source-available terms to Apache License 2.0 to
  remove adoption friction for teams and commercial use; attribution is preserved
  through the `NOTICE` file.
- Renamed `gcp-well-architected` to `gcp-expert`, aligning the cloud skills into one
  expert family; `gcp-expert` gained the same official-source validation section.
- Reframed the repository as a **team-project AI harness bootstrap**, not a production
  application starter kit.
- Clarified that the operating kernel is model-, vendor-, and IDE-agnostic while discovery
  and invocation adapters remain platform-specific.
- Made `seed` a usable, honest state for system design, delivery planning, and R0/R1 work;
  R2/R3 requires an active profile with applicable controls resolved.
- Ordered risk classification before authority confirmation so approval is scoped to the
  actual risk.
- Allowed namespaced local development/test services in isolated worktrees while keeping
  shared operational/production-like services under a designated canonical owner.
- Replaced unsupported or conflated adoption statistics with qualified, primary-source
  links and labelled the 10/90 split as a heuristic.

### Fixed

- Added candidate identity to durable checkpoints and a matching evidence manifest.
- Corrected attribution: the anti-rationalisation table format was adopted after review of
  Addy Osmani's MIT-licensed `agent-skills`; JP's claimed contribution is the Adversarial
  Gate name and “how would I break this?” framing.
- Removed ambiguity between a universal manual and project-specific adoption metadata.
- Consistency sweep: install-doc skill counts and slash-command lists, and harmonised
  manifest descriptions across the four harness adapters.

### Known limitations

- The initializer cannot discover missing business/domain facts; the team and assistant
  must ground and own them in the profile.
- Local checks cannot authenticate reviewer identity or enforce remote repository policy.
- Skill auto-discovery and invocation differ by assistant and IDE.
- The initializer and validator require Python 3.10 or newer.
- Live plugin installs are verified on Antigravity (agy 1.1.1) only; Kimi Code, Claude
  Code, and Codex install paths are built to spec and pending live verification.
- Team-roster escalation and GH-issue traceability are documented conventions, not yet
  tool-enforced.
- The repository contains no usage telemetry; the licence cannot identify silent use.
