# <Project Name> Operating Profile

**Profile schema:** 1.0.0
**Manual path:** `docs/operating-model/OPERATING-MANUAL.md`
**Manual version:** 2.3.0
**Manual SHA-256:** <digest>
**Adoption status:** <seed|active|superseded>
**Adopted on:** <YYYY-MM-DD>
**Profile owner:** <accountable human or role>
**Last verified:** <YYYY-MM-DD>
**Review trigger:** <cadence and material-change triggers>
**Stage:** <S0|S1|S2|S3> (model: `skills/delivery-orchestrator/references/workflow-audit.md`, "Product maturity stages")
**Stage evidence:** <measured figures and dates: weekly active users, non-human traffic share, incidents>
**Next stage triggers:** <the triggers for the next stage, each with its current measured value>

This tracked profile supplies project-specific authority, invariants, commands, and
delivery controls for the model-, vendor-, and IDE-neutral operating manual.

Never invent a project fact to complete this profile. Replace each angle-bracket
placeholder with a verified fact or one of these explicit states:

- `not applicable — <reason>`
- `not yet established — owner: <role>; required before: <trigger>`
- `inferred — source: <evidence>; confirm: <role>`

A value marked `verified` (a plain resolved fact) is human-owned. A value marked
`inferred` was machine-backfilled from repository evidence and is **not yet owned** — a
named human must confirm it (replace it with a verified fact) before the profile can
become `active`. Keep provenance scannable: ✅ verified · 🤖 inferred · ⬜ unknown.

`inferred — source:` is a **reserved marker phrase** — the validator treats any field
containing it as unconfirmed inference that blocks `active`. Do not use the literal phrase
in ordinary prose; rephrase (e.g. "derived from") if you mean it descriptively.

`seed` is a valid day-one state for discovery, system design, backlog formation, and R0/R1
work. Before R2/R3 work begins, set the profile to `active` and resolve every applicable
authority, invariant, validation, review, delivery, rollback, and observation control —
including confirming every `inferred` field. Unconfirmed inference blocks `active`.

## Day-one seed minimum

Resolve these fields before the team treats this as a shared seed:

- project name, profile owner, adopted manual digest, and policy precedence;
- accountable operator, integration owner, and escalation path;
- R0–R3 examples, protected paths, non-negotiable invariants, and forbidden effects;
- branch/worktree ownership and resource-isolation rule;
- at least one runnable convergence command, or a named owner and trigger for creating it;
- core skill locations/routing, documentation source of truth, and next review trigger.

The initializer can supply structure, version, digest, and adapters. The team and its code
assistant must ground the remaining values in the target repository before marking them
resolved.

## Policy precedence

1. Platform and safety policy.
2. Explicit instruction from <accountable operator/role> for the current task.
3. <canonical project constitution> and this profile.
4. The adopted universal operating manual.
5. Local conventions, memories, examples, and inference.

Conflicts in authority, invariants, or current facts block the affected action until
reconciled. Infer intent; never infer permission.

## Authority and approval roles

| Role | Accountable for | May approve |
|---|---|---|
| <human/operator/product owner> | Outcome, scope, external effects, protected changes | R3, production, credentials, constitution, spend, destructive/external actions |
| <integration owner> | Exact assembled candidate and merge order | Assembly only; cannot self-approve R3 |
| <mutating lane owner> | Owned files/resources and lane evidence | Its isolated implementation only |
| <domain reviewer> | Refutation of domain correctness | Final PASS on exact candidate; no scope authority |
| <governance/docs reviewer> | Policy, docs, status, and evidence coherence | Final PASS on exact candidate; no scope authority |

A skill, model, agent name, CI label, or previous PASS never grants permission.

### External-effect boundary

- Allowed without additional approval: <bounded local/read-only actions>.
- Always requires explicit approval: <deployments, messages, publication, spend, credentials,
  destructive actions, production/data mutation, or project-specific additions>.
- Escalation path: <human/role and channel>.

## Team roster and escalation

Name the accountable humans the squad escalates to when evidence is missing. Agents
never fabricate missing facts and never guess ownership — they tag the roster role
that owns the decision and halt the affected lane until it answers. Insufficient
evidence is a stop, not a prompt to improvise; silence never converts to permission.

| Person | Role | Accountable for (scope) | Escalation channel |
|---|---|---|---|
| <name/handle> | <product owner> | <requirements, backlog priority, acceptance sign-off> | <@mention / channel> |
| <name/handle> | <data owner> | <data classification, quality, ADRs touching owned data> | <@mention / channel> |
| <name/handle> | <integration owner> | <candidate assembly, merge order> | <@mention / channel> |
| <name/handle> | <operator> | <R3 approvals, external effects, spend> | <@mention / channel> |

Escalation rule: insufficient evidence at any gate = the lane stops, the question is
recorded with an owner and a resolving trigger, and the roster role is tagged.

## Linked repositories and external context sources

Codify where canonical truth lives and which sibling repos or external tools the team
shares, so every teammate (whether on Claude Code, Antigravity, Kimi Code or Codex, with
enterprise or personal connectors) grounds on the same project context. Replace
placeholders with verified facts, `not applicable — <reason>`, or
`not yet established — owner: <role>; required before: <trigger>`.

### Linked repositories

| Repository | Role (`harness`, `docs`, `app`, `services`, `infra`) | Default branch | Local relative path |
|---|---|---|---|
| <repo name or `not applicable — single repository`> | <role> | <main> | <`../repo-name`> |

### Canonical systems of record (source of truth)

| Artefact | System of record | Exact location (path, repo, board or space) | Owner (role) |
|---|---|---|---|
| Work tracking (epics, tickets, status) | <GitHub Issues + `ROADMAP.md`/`STATUS.md` (default) \| Jira \| Linear \| GitLab> | <URL, project key or path> | <role> |
| Architecture, ADRs and TSA | <this repo (default) \| separate docs/KB repo \| Confluence \| Notion> | <path or space URL> | <role> |
| Written requirements and contract (SOW, PRD, RDD) | <this repo (default) \| Google Drive \| SharePoint \| Confluence> | <path, folder ID or URL> | <role> |
| Design language and visuals | <repo tokens (default) \| Figma \| Miro> | <path or board URL> | <role> |

### External context and connector sources

`record` sources are read-only canonical truth. `signal` sources (meeting notes such as
Granola or Zoom, email, Slack/Teams, Miro workshops) may inform questions and draft
deltas, but **never** change scope or architecture until checked against Vision and the
TSA and recorded in a canonical `record`. If a teammate's host lacks a connector, the
agent states that the source is unavailable and never guesses its contents.

| Source | Canonical project scope (folder, board, channel or query) | Authority (`record` \| `signal`) | Connector / fallback |
|---|---|---|---|
| <e.g. Google Workspace (Drive / Gmail), MS 365 (SharePoint / Outlook), Granola, Zoom, Miro, or `not applicable — repo only`> | <exact folder, board, project key or channel> | <record \| signal> | <MCP server / plugin / read-only browser> |

## Risk tier overrides

| Tier | Project examples | Required evidence |
|---|---|---|
| R0 | <bounded read-only work> | <grounding and load-bearing verification> |
| R1 | <small reversible local edit> | <focused check and rollback> |
| R2 | <multi-file/interface/data change> | <checkpoint, worktree, regression, convergence review> |
| R3 | <security/production/money/constitution/destructive/external work> | <explicit authority, domain invariants, exact review, rollback, observation> |

Ambiguity rounds upward.

## Protected path inventory

List complete file or directory paths. State whether renames, deletions, modes, generated
outputs, and gate self-changes are covered.

- `<path>` — <invariant/blast radius>
- `<path>` — <invariant/blast radius>
- `<gate/config path>` — governance/self-enforcement
- `<this profile path>` — constitutional contract
- `docs/operating-model/OPERATING-MANUAL.md` — adopted immutable kernel

## Non-negotiable invariants

- <safety/security/business invariant>
- <data or accounting invariant>
- <availability/recovery invariant>
- <privacy/compliance invariant>
- <evidence/no-look-ahead/no-silent-failure invariant, if applicable>

## Worktree and resource isolation

- One branch/worktree per mutating lane: <naming/location rule>.
- One integration owner and clean integration worktree: <rule>.
- Resource namespaces: <ports, databases, caches, queues, cloud resources, datasets>.
- Isolated local services: <namespacing and teardown rule for lane worktrees>.
- Shared operational/production-like service: <canonical checkout/process and owner>; lane
  worktrees never control it.
- Forbidden cross-lane git/state actions: <stash/reset/clean/rebase/merge rules>.

## Baseline skills and routing

Keep the capability names stable even when a chosen assistant uses a different invocation
syntax. Record the selected installation source/version and scope (project, user or
plugin) in the existing routing table; global availability does not override this profile.
If a named skill is unavailable, record the equivalent procedure and owner; capability
never grants authority.

| Delivery need | Baseline skill/capability | Project location or equivalent | Maintainer / review trigger |
|---|---|---|---|
| Vision, journeys and requirement acceptance | `product-owner` | <path or equivalent> | <owner / trigger> |
| Strategic value, risk and operating ownership | `cxo-oversight` | <path or equivalent> | <owner / trigger> |
| Acceptance-to-check coverage | `test-strategy` | <path or equivalent> | <owner / trigger> |
| Decomposition and routing | `delivery-orchestrator` | <path or equivalent> | <owner / trigger> |
| System design and ADRs | `the-architect` | <path or equivalent> | <owner / trigger> |
| Target solution architecture and its delta tracker | `target-solution-architecture` | <docs repo>/docs/tsa/ | <tech lead / by week six, monthly, on each delta> |
| Requirements and acceptance contract | `spec-first-delivery` | <path or equivalent> | <owner / trigger> |
| Adversarial self-refutation | `adversarial-gate` | <path or equivalent> | <owner / trigger> |
| Domain-specific correctness | `domain-validator` | <path or equivalent> | <owner / trigger> |
| Exact-candidate code review | `pr-reviewer` | <path or equivalent> | <owner / trigger> |
| Go/no-go and rollback readiness | `release-readiness` | <path or equivalent> | <owner / trigger> |
| Durable team status | `sitrep` | <path or equivalent> | <owner / trigger> |
| Cost/time limits | `cost-guardrail` | <path or equivalent> | <owner / trigger> |
| Cloud-vendor guardrails | `cloud-expert` | <path or equivalent> | <owner / trigger> |
| Design baseline (UI/UX language: decision record, design system, platform checklist, tokens) | `design-steward` | <decision record, design-system doc, checklist and token paths, or `not applicable — no user interface`> | <owner / trigger> |

Routing order for consequential work: operating model → orchestration → architecture/spec
→ implementation → domain/adversarial validation → review → release readiness →
status reconciliation.

## Companion capabilities (optional)

Agent-craft capabilities may be provided by installed companion plugins instead of the
baseline skills. Record each provider deliberately — a companion supplies capability,
never authority, and its output still passes this profile's gates. See the harness
repository's `INTEGRATIONS.md` for the evaluated companion map.

| Craft capability | Provider (plugin and version) | Fallback if not installed |
|---|---|---|
| <e.g. TDD/debugging methodology> | <plugin name and pinned version, or `none installed`> | <baseline skill or owned procedure> |
| <e.g. frontend design review> | <plugin name and pinned version, or `none installed`> | <baseline skill or owned procedure> |

Use `not applicable — no companion plugins installed` when the team runs the baseline
skill set only. Do not delete the section.

## Exact validation and security commands

Run from <worktree/environment>:

```bash
<focused test command>
<lint command>
<typecheck command>
<full/convergence command>
<security/secret/dependency commands>
<profile drift command>
<exact review or post-commit command>
```

Record exact commands, exit codes, environment, base, and candidate identity.
The project convergence command is the shared definition-of-done entry point; individual
tools may call it differently but may not substitute a weaker gate silently.

## Data freshness and statistical gates

- Sources and owners: <list>.
- Freshness/completeness/correctness criteria: <criteria>.
- Frozen vintage, expected/actual scope, exclusions, and hashes: <rules>.
- Statistical floors, sample size, multiple-testing, and aggregate verdict: <rules>.
- Fail-closed and remediation behavior: <rules>.

Use `not applicable — <reason>` when the project has no data-dependent decision. Do not
delete the section.

## Review roles and verdict semantics

- Required independent roles by tier: <mapping>.
- Permitted review capabilities/subscriptions and host adapter: <selection and authority>.
- Work-item review attempt/time ceiling and escalation owner: <limit and owner>.
- Reviewer changes retain unresolved findings and attempt history; no automatic fallback.
- Exact candidate binding: <tree/manifest/SHA mechanism>.
- PASS: zero conditions.
- Conditional/amendment: blocking until fixed and re-reviewed.
- REJECT/BLOCKING: halt.
- Override: <explicit operator path, durable reason, and non-reuse control>.
- Residual local/remote enforcement gap: <honest limitation>.

## Documentation triggers

- Status: <file and trigger>.
- Changelog: <file and append-only rule>.
- Architecture/HLD/ADR: <triggers and approval owner>.
- Runbooks/user docs: <behavior/operation triggers>.
- Invalid evidence: <withdrawal/supersession rule>.

## Deployment and observation

### Release policy

**Release mode:** <tag-ci|approved-alternative>
**Build trigger:** <tag|manual|pipeline>
**Build executor:** <ci|controlled-runner>
**Promotion trigger:** <separate-approval|tag>
**Release owner:** <accountable release owner>
**Release decision:** <project-relative accepted ADR file>

Resolve these fields against the accepted ADR before release preflight. A mode name
is a declaration, not authority. `tag-ci` requires tag-triggered CI builds. A
`controlled-runner` or non-tag build requires `approved-alternative`. Tag-triggered
promotion requires a tag-triggered build and a protected approval boundary after the
artifact checks. Other combinations require separate promotion approval.

Add the existing operating-model validator's `--release-evidence FILE --candidate ID`
check to the declared release command. Its structural PASS is not release approval:
a human verifies authority, provenance, review conditions and required outcomes.
Ordinary profile validation does not run release preflight. Existing adopters must
explicitly adopt these fields and wire that gate before claiming enforcement.

### Planning prerequisites

- Applicable receiving owner, support, runbooks, monitoring, knowledge transfer and
  recovery prerequisites: <roadmap dependencies, owners and acceptance evidence>.
- Proportionate non-applicability: <reason for excluded service-transition requirements>.

### Environment controls

- Authorized delivery destination: <branch/environment/service>.
- Pre-delivery gates: <commands/evidence>.
- Deployment owner and authority: <role>.
- Observation window and signals: <health, logs, metrics, alerts, user journey>.
- Stop/rollback triggers: <thresholds>.
- External mutation idempotency: <mechanism>.

## Rollback

- Code/config: <forward revert or rollback method>.
- Data/state: <backup/restore or compensating action>.
- Production kill switch: <mechanism and owner>.
- Post-rollback verification: <commands/signals>.

## Cost and concurrency budget

- Maximum active lanes: <number>; maximum mutating integrators: one.
- Model/tool/compute/network budget: <limits and approval threshold>.
- Timebox/escalation: <rule>.
- No-progress limit (R2/R3): <attempts and elapsed time without a newly validated check; renewal owner>.
- Paid/external loops: <explicit authorization requirement>.

## Handoffs and lane hygiene

- Handoff records H1–H4 (manual §2): <checkpoint `handoffs:` list, issue comment, or other durable location>.
- Push/merge credential custody: <agents may push and merge | agents propose, a named human or service pushes>.
- Lane cleanup evidence: <hygiene report command, for example `python3 <plugin-root>/scripts/lane_hygiene.py --root .`>.
- Retained lanes: <owner and reason recorded where; review trigger>.

## Artifact retention

- Permanent evidence: <ADRs, manifests, review artifacts, reports, changelog>.
- Generated/local evidence: <what, where, retention duration>.
- Sensitive evidence: <sanitisation and secret-handling rule>.
- Stale evidence: never reuse; <supersession/quarantine rule>.

## Completion contract

Complete means the exact integrated candidate passed every applicable gate, all review
conditions are closed, delivery was authorized and observed, docs/status/changelog agree,
remaining risks and operator actions are explicit, rollback is known, and merged lanes are
cleaned up or retained with a recorded owner.

For design-only work, complete means the exact design candidate has resolved ownership,
interfaces, assumptions, decision records, validation strategy, delivery sequence, and
explicitly owned unknowns. It does not imply implementation or production readiness.
