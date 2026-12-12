# Team context registry and teammate on-ramp

**Spec ID:** TCO-001

**Status:** Draft

**Depends on:** AMH-001

Drafted 12 December 2026 from the Product Owner's direction on team-wide adoption,
unified multi-repo and connector context, and deterministic TSA delta feedback. Under the
12 December 2026 freeze exemption in [`docs/ROADMAP.md`](../docs/ROADMAP.md), the profile
template registry tables, `/devex-charter:init` prompts, opt-in `foundations-check.py`
SessionStart/SA-tracker automation (FR-4(1)), and `delivery-orchestrator` intake delta
nudge (FR-4(2)) are built on this branch; FR-2 (`--join` teammate on-ramp), FR-4(3)
(`validate_delivery.py` PR/ADR TSA reference check), and full team-mode integration
remain Draft / not built pending Product Owner acceptance and sequencing against
Milestone 3.

**Product Owner:** Jaroslav Pantsjoha (`@jpantsjoha`)

**Planning owner:** `delivery-orchestrator` capability

**Related vision:** [`docs/VISION.md`](../docs/VISION.md)
**Related specifications:** [`AMH-001`](ADOPTION-MODES-HITL.md) (adoption modes and HITL
queue); `AAU-001` (draft agent autonomy: assisted vs directed, currently on unmerged
branch `feat/agent-eval-contract-assisted-mode`).

## Problem

Real teams rarely work inside one repository with only local Markdown files. Project
context spans multiple repositories (documentation/KB repo, web app, services,
infrastructure) and external enterprise or personal tools connected through Claude Code,
Antigravity, Kimi Code or Codex (Google Workspace Drive/Gmail, Microsoft 365
SharePoint/OneDrive/Outlook, Jira/Linear/GitLab, Confluence/Notion, Granola/Zoom meeting
transcripts, Miro boards, Slack/Teams).

Three team-wide failure modes follow when this context is left informal:

1. **Fragmented context across teammates.** Two engineers on the same project connect
   different folders, boards or meeting notes — or one reads a Granola summary while
   another reads an outdated Confluence page — producing contradictory agent outputs.
2. **Undefined source of truth.** When a project tracks work in Jira instead of GitHub
   Issues, or holds its TSA and ADRs in a separate docs repo or Confluence space, agents
   either write duplicate state into local files or miss the canonical record altogether.
3. **High friction for teammates #2..#N.** `bootstrap` and `init` serve the lead who sets
   up a repository on day one. A teammate joining an already-adopted repository has no
   single repeatable on-ramp to verify their host install, wire clone-local hooks, create
   their personal git-ignored HITL queue, check sibling repo checkouts and connector
   access, and ground on the team's TSA and open architectural deltas.

## Users and actors

- **Lead / initiator:** runs `bootstrap` and `init` once per project to establish the
  profile, roster, linked repositories, canonical systems of record and external sources.
- **Joining teammate:** clones an already-adopted repository on their chosen host (Claude
  Code, Antigravity, Kimi Code or Codex) and joins the shared contract in minutes.
- **Solo owner:** uses the same Context & Source-of-Truth Registry with a single-person
  roster when a solo project spans multiple repos or external Drive/Notion/Granola
  sources.
- **Delivery orchestrator and architect roles:** read the registry to locate canonical
  records, classify external inputs as `record` vs `signal`, and route scope/architecture
  deltas to `target-solution-architecture`.

## Functional requirements

### FR-1: Context and Source-of-Truth Registry in the operating profile

`PROJECT-OPERATING-PROFILE.md` carries a tracked **Linked repositories and external
context sources** section established at `init` (applicable to both `solo` and `team`
modes), holding three tables:

1. **Linked repositories:** sibling repository name, role (`harness`, `docs`, `app`,
   `services`, `infra`), default branch, and expected local relative path.
2. **Canonical systems of record:** explicit mapping for work tracking (default: GitHub
   Issues + `ROADMAP.md`/`STATUS.md`; overrideable to Jira, Linear, GitLab or another
   tracker), architecture/ADRs/TSA (this repo, separate docs/KB repo, Confluence or
   Notion), written requirements/contract (this repo, Google Drive, SharePoint or
   Confluence), and design visuals (repo tokens, Figma or Miro), each with exact
   location/ID and owning role.
3. **External context and connector sources:** canonical project scope (exact Drive
   folder, Jira board, Miro board, SharePoint library, Slack/Teams channel or meeting
   tag), explicit authority class (`record` vs `signal`), and connector/fallback note.

Authority rule (extends `AMH-001` FR-8):

- `record` sources are read-only canonical truth unless write authority is explicitly
  granted in the profile and requested by the accountable owner.
- `signal` sources (meeting transcripts, emails, chat, Miro workshops) may inform
  questions and draft deltas, never change scope or architecture until checked against
  Vision and the TSA and written into a canonical `record`.
- Missing connector rule: when a teammate's host lacks a declared connector, the agent
  reports that source as unavailable and never guesses or invents its contents.

### FR-2: Teammate on-ramp (`--join` / `/devex-charter:join`)

Provide a non-destructive, idempotent on-ramp for teammates joining an already-adopted
repository (separate from lead-run `bootstrap`/`init`):

1. Verify the repository's operating model (`validate_operating_model.py --target .`) and
   clone-local git pre-commit wiring (`install-precommit.py`, dry-run first).
2. Read the roster (and, once `AAU-001` is built, the `Agent autonomy` table) and confirm
   the teammate's role, GitHub login (`<gh-id>`) and autonomy setting (`assisted` or
   `directed`).
3. In team mode, offer to create the teammate's local git-ignored queue
   `HITL/OPERATOR/<gh-id>-TODO.md` (with explicit confirmation, never touching another
   person's file).
4. Audit the teammate's local workspace against the profile's **Linked repositories**
   table (reporting which sibling paths exist vs are missing locally) and print the
   **External context and connector sources** checklist so the teammate knows exactly
   which shared boards, folders and connectors to enable on their host.
5. Run the deterministic `.devex/hooks/foundations-check.py` (when adopted) so the
   teammate starts grounded on the team's TSA and open SA-tracker deltas.

### FR-3: Cross-host parity without vendor lock-in

The registry stores vendor-neutral canonical locations (URLs, project keys, folder names,
relative paths) rather than host-specific plugin IDs or secrets. Personal and enterprise
subscriptions map to the same canonical project targets across Claude Code, Antigravity,
Kimi Code and Codex. No credentials, tokens or personal local paths are ever committed to
the profile.

### FR-4: Event-driven TSA delta nudges alongside 30-day freshness

Complement the 30-day calendar freshness backstop with event-driven nudges across three
layers:

1. **SessionStart / CLI (`foundations-check.py`, opt-in template):** surfaces the week-4
   and week-6 TSA milestones, 30-day freshness, and live open-delta counts/ages parsed
   from `SA-TRACKER.md` (nudging `target-solution-architecture` review when deltas age
   past 14 days, reach 3+ open items, include `Drift`, or contain unreadable rows).
2. **Intake (`delivery-orchestrator`):** emits a one-line TSA match verdict (`aligned`,
   `partly covered`, `scope delta`, `contradicts`) before planning any ticket or ask,
   routing non-aligned items to `target-solution-architecture` (Update mode) to log the
   delta and advise on TSA revision.
3. **Record / PR backstop (proposed follow-up):** optional `validate_delivery.py` check
   verifying that new specs and ADRs in TSA-adopted repos cite a TSA capability or an
   open SA-tracker delta ID.

## Out of scope

- Automatically provisioning SaaS accounts, OAuth tokens or MCP credentials on a
  teammate's machine.
- Mirroring or copying external Confluence, Drive or SharePoint content into the harness
  repository (reference by canonical location only).
- Blocking commits or sessions on missing optional connectors or overdue TSA items
  (warnings and explicit unavailable notices only).

## Acceptance criteria

1. `PROJECT-OPERATING-PROFILE.template.md` includes the three registry tables and passes
   `validate_operating_model.py --template-root` with 0 warnings.
2. `/devex-charter:init` guides operators to populate linked repos, canonical systems of
   record and external context sources (or mark `not applicable`).
3. `bootstrap_operating_model.py --join` (when implemented after acceptance) passes
   dry-run, idempotency, sibling-repo detection and local HITL queue creation tests
   without overwriting any tracked project file.
4. `foundations-check.py` deterministically reports week 1–3, week 4–6, overdue, agreed+fresh,
   stale/future-date, override expiry/30-day cap, escaped-pipe SA-tracker parsing, and
   malformed-row counting in unit tests.
5. `make check` passes.

## Failure modes

- **Secrets or personal paths committed in the external-sources table:** profile
  instructions and review checklists forbid credentials and local absolute paths.
- **Silent context blindness when a host lacks a connector:** FR-1's missing-connector
  rule requires explicit reporting rather than guessing.
- **Competing trackers:** FR-1 forces one declared canonical system of record per artefact
  row rather than letting Jira and GitHub Issues drift silently in parallel.
