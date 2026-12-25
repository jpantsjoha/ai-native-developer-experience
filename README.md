# DevEx Charter

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/devex-charter-logo-dark.png">
    <img src="docs/images/devex-charter-logo-transparent.png" width="220"
      alt="DevEx Charter mascot: a line-art fox peeking over a charter scroll with three green ticks">
  </picture>
</p>

The AI-native developer experience harness.

[![Agent Plugins 1.0.0](https://img.shields.io/badge/Agent%20Plugins-1.0.0-blue)](https://agent-plugins.org/specification)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-conformant-blue)](https://agentskills.io/specification)
[![Listed on ClaudePluginHub](https://www.claudepluginhub.com/badge/jpantsjoha-devex-charter)](https://www.claudepluginhub.com/plugins/jpantsjoha-devex-charter?ref=badge)

**Shared ways of working for you, your team and your AI agents — from a new idea to a
change running live.**

## Where it fits

Most popular harnesses make an agent better at planning, building or shipping a change.
DevEx Charter is the contract the whole team works inside, people and agents together:
who decides, how much proof a change needs, and what is true right now. Run one of these
inside it. Each to their own.

| Project | What it focuses on | Where we overlap | What the Charter adds |
| --- | --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | A test-first development method for coding agents | Fresh reviewers, evidence before claims | Named human owners, risk tiers, delivery records |
| [Spec Kit](https://github.com/github/spec-kit) | An extensible, spec-driven process | Specs and acceptance before code | Who accepts, and the route to live |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Light change specs, shareable across repositories | Agreed requirements | Review by risk, release and operation |
| [BMAD](https://github.com/bmad-code-org/BMAD-METHOD) | Agile roles, from idea to working software | Roles, planning, review | Accountable people behind the roles |
| [GSD Core](https://github.com/open-gsd/gsd-core) | Fresh context through a phased build loop | Plan, verify, ship | Shared decisions and status across a team |
| [gstack](https://github.com/garrytan/gstack) | Plan, review and open a pull request | Evidence tied to the exact code | One contract across a team and its hosts |

**What we can show:** a script refuses a review of anything but the exact change, and
0.9.1 passed the repository's own checks and an independent review. **What we can't yet:** that a team delivers
faster or better with it. That trial is [Milestone 3](docs/ROADMAP.md). gstack is ahead of us
there: it publishes its results, losses included. Focus areas come from each project's own
repository, read on 25 December 2026. [Longer comparison](#how-it-compares).

## The longer journey

DevEx Charter is one step on a longer journey: building an agentic enterprise from the
bottom up. It starts where the work is done, with one owner or one team and the way they
plan, build, prove and release, and gives them the means to deliver value outcomes at pace
and scale. There are [two ways to adopt it](#two-adoption-modes): solo, where one owner
directs the whole AI team, and team, where a named lead is accountable for each domain.
The workflow, gates and records are the same in both. For the story behind why I built
this — PDLC over SDLC, the management problem, and where it has been tested — read
[ABOUT.md](ABOUT.md) or visit [jpantsjoha.com](https://jpantsjoha.com).

`devex-charter` brings planning, delivery and ticket management, model selection,
testing, independent review and release practices into one reusable plugin. Install it
for a project or across your own projects, then give each project a shared operating
contract: what you are building, who owns the decisions, how work is tracked and what
must pass before delivery.

The aim is reliable delivery with less repeated setup, lost context and avoidable
rework. The plugin supplies skills, templates and executable checks; your project
supplies its goals, people, tools and authority. Installation makes those capabilities
available. Adoption makes them part of how the team works.

| From intent to live | What the harness provides |
| --- | --- |
| Agree the work | Vision, requirements and acceptance criteria before implementation |
| Plan and track it | Owned tasks, dependencies, tickets, roadmap and current status |
| Choose how to execute | Skills, model-selection guidance, bounded delegation and cost checks |
| Build and verify | Isolated work, executable tests, validation and independent review |
| Release and operate | Readiness checks, explicit promotion authority, rollback and observation |
| Improve the practice | Reconcile decisions and outcomes into existing project records |

Use it alone or with a team. Team members share the project’s contract and records;
their assistants can use different supported hosts. Platform adapters handle discovery
and invocation; detailed host support is documented below. The plugin does not replace
your issue tracker, provision CI, deploy an application or guarantee a performance gain.

**Start here:** [install for your host](#install--two-ways-to-adopt), then
[bootstrap a project](BOOTSTRAP.md). Existing projects keep their records; bootstrap
reports conflicting contracts before writing.

[About](ABOUT.md) · [Current source status](docs/STATUS.md) · [Roadmap](docs/ROADMAP.md) ·
[Releases](https://github.com/jpantsjoha/ai-native-developer-experience/releases)

## What the charter is — and how to use it

DevEx Charter is an opinionated operating model for human–AI delivery. As AI agents
commoditise routine SDLC execution, the harness standardises the mechanics — specs before
code, risk tiers, isolated lanes, deterministic checks, independent review and release
readiness — so you and your team can focus on the **PDLC**: user journeys, user
experience, requirements, design and business value outcomes. Keep your Agile rituals
(Scrum, stand-ups, Kanban) and adapt the controls to your ways of working; accountability,
ownership and definition of done stay constant.

### Documentation structure and choosing your source of truth

Bootstrap seeds a default documentation layout inside your repository, and `/devex-charter:init`
lets you keep that baseline or point to your own destination:

```text
docs/
├── operating-model/
│   ├── OPERATING-MANUAL.md          # unchanged universal kernel
│   ├── PROJECT-OPERATING-PROFILE.md # roster, authority, linked repos & source-of-truth map
│   └── DELIVERY-WORKFLOW.md         # lifecycle & Definition of Done ladder
├── VISION.md                        # why the product exists and what success looks like
├── ROADMAP.md                       # ordered milestones and gates
├── STATUS.md                        # current in-flight state and blockers
└── tsa/                             # (optional / team engagements by week 6)
    ├── TSA.md                       # target solution architecture
    └── sa-tracker.md                # open architectural deltas by vector
architecture/
└── decisions/ADR-NNN-<slug>.md      # immutable architecture decision records
CHANGELOG.md                         # proven, merged and released history
```

**Your project decides where truth lives.** The default baseline uses this repository's
Markdown records plus GitHub Issues. If your team keeps architecture and ADRs in a
separate documentation/KB repository, Confluence or Notion, tracks work in Jira, Linear
or GitLab, or shares context through Google Drive, SharePoint, Miro, Granola or Zoom,
record those exact canonical destinations in `PROJECT-OPERATING-PROFILE.md` during
`/devex-charter:init`. Every teammate — regardless of host (Claude Code, Antigravity,
Kimi Code or Codex) — then grounds on the same shared context.

### Incremental adoption and team-size scope

Start small: initialise one repository as a solo builder or lead, verify the profile and
source of truth, and grow adoption incrementally across the team on that same shared
context. This harness grew out of solo/weekend projects, validation with individuals and
small groups in the Google Developer Expert (GDE) community, and two team deliveries of
up to roughly a dozen people owning one product and one Target Solution Architecture
(TSA). Beyond a single product or business-value artefact (multiple sub-products or
offshoots), replicate a separate harness and TSA per product team rather than stretching
one shared context across everything. See [ABOUT.md](ABOUT.md) for the full context and
links to the companion Substack essays.

## Delivery value orchestration

This harness is for pursuing goals, not for prompting an assistant line by line. A person
sets a goal. One role, `delivery-orchestrator`, takes it in, reads where the project
stands, and brings in the other roles to get it done. The skills are those roles: one AI
delivery team that works inside the same gates whoever is asking.

### The operating model

![DevEx Charter operating model, drawn in C4X in four bands. People decide: anyone with a goal brings every ask to one entry point, and the product owner, lead architect, domain lead, QA lead, operator and sponsor each hold one decision. Agent partners prepare: the delivery coordinator (delivery-orchestrator) routes each ask through the setup, product, architecture, build, assurance, release and operations, and record partners, 22 skills in all. Six independent challenger skills sit beside that flow and report to the person who decides. Deterministic checks prove the work, and the delivery records, TSA/SA tracker, issue tracker and HITL queue carry the state that evidences the value outcome.](docs/diagrams/operating-model.svg)

Drawn with [C4X](https://github.com/jpantsjoha/c4x-vscode-extension) in the `c4-model`
theme from [the diagram source](docs/diagrams/operating-model.c4x).

**Who asks, and which roles answer.** A solo owner is every row at once.

| Person | Typical ask | Roles the orchestrator brings in |
| --- | --- | --- |
| Product owner | "This is what we need and how we will accept it" | Product, then architecture |
| Delivery director or manager | "Where are we, what is blocked, add this scope" | Record, oversight, product |
| Technical lead | "Design and build this" | Architecture, build, quality |
| QA lead | "Prove it works; what is covered?" | Quality, deterministic checks |
| Data or SRE specialist | "Is the platform built and running as designed?" | Architecture, release and SRE, oversight |

**The roles and their skills** (28 in all):

| Role group | Skills |
| --- | --- |
| Delivery coordinator (entry point) | `delivery-orchestrator` |
| Setup partner | `using-the-harness`, `operating-model-bootstrap` |
| Product partner | `product-owner`, `spec-first-delivery` |
| Architecture partner | `the-architect`, `target-solution-architecture`, `cloud-expert`, `adk-expert`, `mcp-server-scaffold` |
| Builder lanes | `get-it-done`, `design-steward` |
| Assurance partner | `test-strategy` |
| Release and operations partner | `release-readiness`, `release-manager`, `github-manager`, `plugin-submission`, `cloud-checkup`, `frontend-performance-audit`, `system-performance-guardrail` |
| Record keepers | `sitrep`, `wrap-it-up` |
| Independent challengers: value | `cxo-oversight` |
| Independent challengers: policy and cost | `governance-guardrail`, `cost-guardrail` |
| Independent challengers: red team and review | `domain-validator`, `adversarial-gate`, `pr-reviewer` |

The titles are display names for groups of skills; the skill names are unchanged. A partner
drafts, checks, flags and recommends. A person accepts, decides and approves. A challenger
reports to the person who decides, never to the partner it challenges.

**What the orchestrator reads, and why:**

| Source | The question it answers |
| --- | --- |
| `VISION.md` | Why the project exists and what it is for |
| `ROADMAP.md` | What comes next, in what order |
| `STATUS.md` | What is happening now and what waits on whom |
| `CHANGELOG.md` | What has shipped, with its proof |
| `README.md` | What the project is and how to run it |
| Issues and tickets (GitHub, Jira or another tracker) | What each piece of work is and how it will be judged done |
| The human queue (planned) | What waits on this person, and what each item unblocks |

**Why the result is repeatable.** Which skill a model loads is not deterministic. The
checks are: `make check`, the validators behind it and a project's own test suites give
the same answer on the same commit, and a role's output counts only when its check
passes. Access to outside data goes through MCP, which ships here as a governed template
for a project to wire up; it is a controlled seam, not a deterministic check.

**Where the implementation stands.** Every skill names the orchestrator as its entry, and
on Claude Code the session-start pointer sends delivery asks there. Skill selection is a
model decision, so this is measured, not asserted, with a fixed set of 18 prompts from the
six kinds of people, two of them bounded read-only questions that may go straight to a
specialist.

| Host | Orchestrator loaded first | Read-only question straight to its specialist | Expected role loaded | No skill beyond orientation |
| --- | --- | --- | --- | --- |
| Claude Code, before | 1 | 1 | 9 | 9 |
| Claude Code, after | 16 | 1 | 17 | 1 |
| Codex, before | 1 | 2 | 17 | 0 |
| Codex, after | 17 | 1 | 18 | 0 |

Each figure is a count out of 18, from one run per prompt. Prompt set, method, results and
limits: [evals/routing](evals/routing/README.md).

### The skills flow

The same model one level down: each skill, the stage it works in, and the five decisions
that stay with a named person, numbered in the diagram. The outcome sets the next
priorities.

![DevEx Charter delivery value orchestration, drawn in C4X: six stages (Enter, Agree the work, Build, Prove, Release, Record and learn) holding the 28 skills, five people who each hold one decision, and the value outcome the project declared.](docs/diagrams/delivery-value-orchestration.svg)

Drawn with [C4X](https://github.com/jpantsjoha/c4x-vscode-extension) in the `c4-model`
theme from [the diagram source](docs/diagrams/delivery-value-orchestration.c4x).

| # | The human decides | Typical owner |
| --- | --- | --- |
| 1 | Intent, priority and acceptance | Product owner |
| 2 | Architecture and the decision record | Lead architect or domain lead |
| 3 | The answer when evidence is missing or the risk is high (R2, R3); the lane waits | The roster role for that domain |
| 4 | Release and rollback | Operator or SRE |
| 5 | Whether the declared outcome moved | Operator or director |

I have used this harness to deliver more than 12 projects, solo and with a team, and had
a hand in each. Its opinions come from that work.

## Two adoption modes

The workflow, gates, records and release cadence are the same in both. What changes is
who holds the decisions.

| | Solo | Team |
| --- | --- | --- |
| Who decides | One owner holds every role | A named accountable lead for each domain: engineering, data, QA, SRE |
| Skills | You direct the whole AI team | The same shared skills; a lead may own and improve a specialist skill |
| Records | One set, kept by you | One set, shared; each entry links its issue or pull request |
| Value | You deliver whole epics and milestones at pace | Leads work on different parts of the system and their output still fits together |
| Human queue (`AMH-001`, tooling shipped) | `HITL/OPERATOR/Master-TODO.md` | `HITL/OPERATOR/<gh-id>-TODO.md` for each person |

The local queue validator and migration tooling (`scripts/hitl_queue.py`, `HITL/OPERATOR/README.md`, `make hitl`) shipped in `v0.8.0`/`v0.8.1`; bootstrap creation and tracker-backed escalation (`AMH-001` FR-1/2/4/5/7/8) remain planned on the roadmap. Each queue stays on that person's machine and is never committed; `STATUS.md` remains the shared record of what waits on whom.

A lead who brings context from outside the repository, such as meeting notes, chat or
shared documents, checks it against the project vision and records it as a requirement,
a decision or an issue comment before it changes scope. That keeps every lead's work
aligned with the same project.

**DevEx Charter** was formerly **Join the Team**. Use `devex-charter` for new installs.
The legacy name keeps working: the Claude marketplace is still `join-the-team-marketplace`,
`join-the-team@join-the-team-marketplace` installs the same plugin, and the old
`JOIN_THE_TEAM_ORIENTATION` setting is still read. Install one name, not both. The
repository remains `ai-native-developer-experience`. See [migration](docs/install/rebrand.md).

The [audit procedure](skills/delivery-orchestrator/references/workflow-audit.md)
connects objectives, issues, tests, maturity and promotion.

## Install — two ways to adopt

**By hand** — clone the complete repository to work on this harness. To adopt it in
another project, copy `skills/` to `.agents/skills/` and follow
[BOOTSTRAP.md](BOOTSTRAP.md) to generate that project’s adapters and operating contract.
The root adapters and active routing pilot in this repository are maintainer settings;
do not copy them into an adopter project.

```bash
git clone https://github.com/jpantsjoha/ai-native-developer-experience
```

**As a plugin** — the harness ships as `devex-charter`: one canonical skill
set, thin per-harness adapters, drift-checked in CI. Install it straight from this
repository into whichever coding assistant you run:

**Claude Code** — choose user scope for your projects or project scope for a shared
repository. See the [scope and team setup guide](docs/install/claude.md).

```bash
claude plugin marketplace add jpantsjoha/ai-native-developer-experience
claude plugin install devex-charter@join-the-team-marketplace --scope user
```

**Kimi Code**

```text
/plugins install https://github.com/jpantsjoha/ai-native-developer-experience
```

**Antigravity (Gemini)**

```bash
agy plugin install https://github.com/jpantsjoha/ai-native-developer-experience
```

**Codex** — use the Plugins interface when available, or install the skills in
`.agents/skills/` for a project or `~/.agents/skills/` for your user. Keep each skill’s
supporting files together and avoid competing copies. Follow the
[Codex guide](docs/install/codex.md) for discovery and verification.

Global/user scope applies to one user’s host setup; it does not install the plugin for
every teammate. Each collaborator needs access to the selected skill version. Commit
the adopted project contract and agreed host configuration so people share the same
ways of working, while credentials and personal settings stay private.

Hooks are optional host conveniences. Without them, invoke `using-the-harness` and
`operating-model-bootstrap` from the consumer project; verify its generated agent
adapter and profile are loaded. Installation alone does not adopt project controls.

Full per-harness detail (session-start hooks, verification, update path):
[Claude Code](docs/install/claude.md) · [Kimi Code](docs/install/kimi.md) ·
[Codex](docs/install/codex.md) · [Antigravity](docs/install/antigravity.md) ·
[OpenCode (candidate)](docs/install/opencode.md). The
[host capability matrix](docs/HOST-CAPABILITIES.md) shows how each host loads and
enforces the contract, and why the best setup is the one tuned to your own team's ways
of working.

Antigravity is a first-class surface: this harness was built and battle-tested on
Google Cloud's agent stack, and ships cloud guardrails (`cloud-expert`, with GCP, AWS, Azure and Alibaba Cloud references) plus `adk-expert` and
`mcp-server-scaffold` alongside the vendor-neutral contract.

The plugin composes with — never duplicates — companion skill plugins;
see [INTEGRATIONS.md](INTEGRATIONS.md).

### Verify the install

The golden thread connects evolving intent to versioned requirements and business
journeys, ADRs, roadmap outcomes, GitHub milestones/issues, acceptance checks and releases.
`product-owner` maintains intent and priorities; `cxo-oversight` challenges material
value/risk decisions; `test-strategy` maps acceptance to the real user path.
`delivery-orchestrator` checks in-flight work first, maintains tickets and reconciles
records through reviewed delivery and safe branch/worktree cleanup. See the
[portable workflow](skills/operating-model-bootstrap/assets/DELIVERY-WORKFLOW.template.md#golden-thread-evolving-intent-to-accepted-capability).

Root AGENTS.md, CLAUDE.md and GEMINI.md share identical lean instructions. Session hooks
inject a compact pointer by default, even for adopted projects; detailed roles and
procedures load when needed. Set `DEVEX_CHARTER_ORIENTATION=full` for full orientation.
Model choice follows [guarded routing](docs/MODEL-ROUTING.md), including qualification,
risk floors and retry/integration costs; a task's T-shirt size does not select its model.
These are maintained agent workflows, not an automatic requirements synchroniser or
measured efficiency claim. Existing adopters must deliberately reconcile their local
adapters/workflow when upgrading; preserved project files are not silently overwritten.

The library contains 28 skills. After installing, verify discovery and project adoption:

```text
which skills are available?
```

You should see `using-the-harness` plus the cloud and gate skills (`cloud-expert`,
`adversarial-gate`, `pr-reviewer`). Then run the built-in validator against a
bootstrapped repository using `/devex-charter:validate` where available, or the
`operating-model-bootstrap` skill on skill-only hosts:

```text
/devex-charter:validate
```

Expect `PASS operating-model validation`. A `seed` profile may pass with warnings — that
is expected before the profile is promoted to `active`.

## Usage

The harness is not a set of commands you memorise. Skills trigger on intent; six slash
commands cover the lifecycle and the working session.

**On hosts that expose the plugin commands:**

```text
/devex-charter:bootstrap    # seed the operating model (dry-run first, never overwrites)
/devex-charter:init         # record the humans: roles, authority, escalation channels
/devex-charter:validate     # check adapter drift, adoption state, evidence binding
/devex-charter:get-it-done  # pursue an agreed goal to a merged, working outcome
/devex-charter:sitrep       # what landed, what is in flight, decisions waiting on you
/devex-charter:wrap-it-up   # close out in-flight work to a clean baseline
```

On skill-only hosts, ask `operating-model-bootstrap` to run the same sequence. It finds
scripts in the selected installation and writes only the consumer project’s seed.

**Typical sessions**: say the intent. The orchestrator reads the records, then brings in the role:

| You say | What loads | What you get |
| --- | --- | --- |
| "Design the ingestion service" | `delivery-orchestrator` → `spec-first-delivery` → `the-architect` | Spec and ADR *before* code |
| "Is this safe to ship?" | `delivery-orchestrator` → `release-readiness` | Go/no-go against failure modes and rollback |
| "Review this PR" | `delivery-orchestrator` → `pr-reviewer` | Structured verdict with findings |
| "How would this break?" | `delivery-orchestrator` → `adversarial-gate` | Red-team pass argued against your own approach |
| "How do we prove it works?" | `delivery-orchestrator` → `test-strategy` | Each acceptance criterion mapped to a runnable check |
| "We're on GCP, multi-tenant" | `delivery-orchestrator` → `cloud-expert` + `governance-guardrail` | IAM, residency and policy guardrails |
| "Where do things stand?" | `delivery-orchestrator` → `sitrep` | Status, blockers, next actions |
| "Get it done, I'll be back later" | `delivery-orchestrator` → `get-it-done` | Pursues the agreed goal to a merged outcome; banks decisions instead of blocking |

Bounded questions that change nothing go straight to the specialist:

| You say | What loads | What you get |
| --- | --- | --- |
| "Is everything live? Any errors this week?" | `cloud-checkup` | Read-only GCP checkup: one status table, one `OVERALL:` line, in session or on a schedule |
| "Is the page fast enough? Why is this route slow?" | `frontend-performance-audit` | Core Web Vitals and traces from the real authenticated page, not an estimate |
| "What is eating the CPU?" | `system-performance-guardrail` | Snapshot and owner attribution; a cleanup goes through the orchestrator |

**Worked example — a risk-touching change:**

```text
You:   We need to let tenants export their own audit logs.
Agent: [delivery-orchestrator] Read ROADMAP and STATUS: not yet planned, nothing in flight touches it.
       [spec-first-delivery] Spec before code. Who is the actor, what is out of scope?
       [governance-guardrail] Multi-tenant export is R2 — data-boundary check required.
       [the-architect] ADR-00N drafted: signed URLs vs streamed export, trade-offs recorded.
       [adversarial-gate] How would I break this? Tenant A requesting tenant B's logs.
       → Named human approves the R2 classification before implementation starts.
```

The point is the routing, not the vocabulary: you describe intent, the orchestrator
decides which roles and gates apply.

## DevDash companion

**DevDash is coming soon.** It is a native macOS desktop app for anyone working across
several repositories: it shows which projects need attention. It collects delivery signals
from GitHub and git, shows which signals are available and when they were checked, and
keeps missing data visibly missing. Displayed metrics are deterministic. Optional AI
proposes short explanations from the status and roadmap documents; it never supplies the
displayed numbers. The core needs no AI subscription.

Used alongside `devex-charter`, clear status and roadmap records give DevDash more context
for the work behind those signals. The harness is not required: ordinary GitHub repositories
still provide API and git signals, with less delivery context where documents are missing.
See [the four delivery records](docs/DELIVERY-RECORDS.md) for the shared practice.

DevDash is in private preview today, with no public download or release yet, and its local
AI is experimental. Follow [jpantsjoha.com](https://jpantsjoha.com) for the release.

## Configuration

The skills are discoverable after installation. Adoption records the project’s controls
before consequential work. Three seams are worth knowing:

| Seam | File | What it controls |
| --- | --- | --- |
| **Operating contract** | `CLAUDE.md` / `GEMINI.md` / `AGENTS.md` | Always-on rules the agent loads each session |
| **Project profile** | `PROJECT-OPERATING-PROFILE.md` (generated by `bootstrap`) | Risk tiers, named authority, escalation, definition of done |
| **Data seams** | `.agents/mcp_config.json` | Governed MCP access — a **template**, not live config |

Adjust the risk tiers and authority model to your team; keep one coherent contract while
you do. The MCP file ships as an example: copy an entry, rename it, point it at a source
you control. See
[the governed-data-seam pattern](DEVELOPER_EXPERIENCE.md#the-governed-data-seam-pattern).

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| Skills discovered but no orientation at session start | The session-start hook needs `bash` on `PATH` | Install `bash`; without it the plugin degrades to discovery without injection |
| Antigravity reports `hooks: skipped (not found)` | The root `hooks.json` is missing from the install | Reinstall; `agy plugin install` must report `hooks: 1 processed` |
| Codex-installed copy has no `.agents/skills/` | Codex's install cache flattens symlinks | Expected — all 28 skills are at `skills/`; use `.agents/skills/` only in a repo checkout |
| `/devex-charter:validate` warns about unresolved fields | Profile is still a `seed` | Fine for R0/R1 work; resolve placeholders and promote to `active` before R2/R3 |
| Slash commands missing after install | Client not restarted | Restart the client; Claude Code applies plugin updates on restart |
| Agent ignores the contract mid-session | Context drift after a long session | `/clear`, then use the session-start pointer to reload the applicable contract |

Still stuck? Open an [issue](https://github.com/jpantsjoha/ai-native-developer-experience/issues)
with the client, version (`plugin.json`), and the output of `make spec-conformance`.

---

## How it compares

This harness is opinionated, and that is fine: each to their own. These are the projects
most teams will weigh it against. Star counts were read from GitHub on 20 November 2026;
each description is the project's own.

| Project | Stars | In its own words |
| --- | ---: | --- |
| [obra/superpowers](https://github.com/obra/superpowers) | 322k | "An agentic skills framework & software development methodology that works." |
| [github/spec-kit](https://github.com/github/spec-kit) | 151k | "Toolkit to help you get started with SDD or any other process!" |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | 82k | "Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build conversational AI systems." |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 75k | "Spec-driven development (SDD) for AI coding assistants." |
| [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done), now [GSD Core](https://github.com/open-gsd/gsd-core) | 64k | "A light-weight and powerful meta-prompting, context engineering and spec-driven development system for Claude Code by TÂCHES." |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | 56k | "Breakthrough Method for Agile Ai Driven Development" |
| [wshobson/agents](https://github.com/wshobson/agents) | 43k | "Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode" and other hosts |
| [eyaltoledano/claude-task-master](https://github.com/eyaltoledano/claude-task-master) | 28k | "An AI-powered task-management system you can drop into Cursor, Lovable, Windsurf, Roo, and others." |
| [SuperClaude-Org/SuperClaude_Framework](https://github.com/SuperClaude-Org/SuperClaude_Framework) | 24k | "A configuration framework that enhances Claude Code with specialized commands, cognitive personas, and development methodologies." |

Most of these help an agent write the specification, plan the tasks or supply more
skills. DevEx Charter starts from a different question: who is accountable, what is
allowed and what counts as proof.

| DevEx Charter puts first | In practice |
| --- | --- |
| Named human authority | A roster of accountable roles; a lane halts until its owner answers |
| Gates by risk | Risk tiers R0 to R3 set how much review a change needs |
| Proof, not test counts | Independent review bound to the exact commit by a script; test evidence required, not yet bound by one |
| One set of delivery records | Issues, `ROADMAP`, `STATUS` and `CHANGELOG`, each answering one question |
| The route to live | Release readiness, promotion authority, rollback and observation |

It composes with a spec or workflow tool; it does not replace one.

### Is this the same as BMAD?

No — and the difference is the point. [BMAD](https://docs.bmad-method.org/) is a
methodology engine: it drives an idea through phased workflows — analysis, planning,
solutioning, implementation — with AI personas playing Analyst, PM, Architect, Developer.
It answers *what to do next*. `devex-charter` answers *who is accountable, and what is
allowed* — the contract the work runs **inside**: risk tiers, named human authority,
evidence bound to an exact commit, a definition of done that means the checks pass. They
scale on different axes — BMAD scales *ceremony by size*, this harness scales *gates by
risk*. So they compose rather than compete: run BMAD as the workflow engine, and let
`devex-charter` keep a mixed human-and-agent team coherent while it does. Reach for it the
moment *"who decided this, and on what evidence?"* stops being obvious. The workflow you
can borrow anywhere — the contract is the part teams keep missing.

---

## What it looks like

Install the plugin, and the session-start pointer routes delivery work to
`using-the-harness` and the project contract. Ask it what the harness changes, and it answers in the
terms that matter — where the system accelerates, and where it stops:

![Legacy Join the Team installation in a Claude Code session: the using-the-harness skill explaining that the plugin delivers coherence and auditability rather than speed, contrasting work with and without the harness, and showing how a decision routes through the adversarial gate, domain-validator, and pr-reviewer.](docs/images/harness-in-action.png)

The example shows how shared rules guide an actual decision: check the risk, verify
the result and retain the decision for the next person or agent. Those practices support
reliable delivery. Measure their effect on completion, rework and effort in your own
project; this screenshot is an illustration, not a performance result.

---

## The Hybrid Human-AI Squad Model & Workflow

Installation supplies the reusable contract and procedures. During adoption, the team
names its decision-makers, chooses its tools and checks, and records its release and
escalation rules. The workflow below shows how those project decisions guide delivery.

Moving from an individual "copilot user" to a team delivering value requires shifting from ad-hoc prompting to a **governed value stream**. In this model, **AI agents and harness skills take on bounded execution**, while **named human Subject Matter Experts (SMEs) retain non-delegable accountability** for decisions, governance, and production state.

```mermaid
%%{init: {'sequence': {'boxMargin': 15, 'messageMargin': 30}, 'themeVariables': {'actorLineColor': '#000000'}}}%%
sequenceDiagram
    actor PO as Product Owner (Human SME)
    participant Orch as delivery-orchestrator (AI Workflow)
    participant SpecArch as spec-first & the-architect (AI Skills)
    actor SME as Human SME Roster (Architect / Data / Delivery Lead)
    participant Lanes as Agent Execution Lanes (AI Agents & Hooks)
    participant Gates as domain-validator & adversarial-gate (AI Gates)
    actor Ops as Operations / SRE (Human SME)

    rect rgb(195, 210, 255)
        note over PO,SpecArch: Phase 1: Intake & Acceptance Contracts (Human Intent & AI Spec)
        PO->>Orch: 1. Submit Epic / Feature Intent
        Orch->>SpecArch: 2. Route Work & Draft Contracts
        SpecArch-->>Orch: 3. Return Acceptance Contract & ADRs
    end

    rect rgb(255, 185, 205)
        note over Orch,SME: Phase 2: Risk Governance & Escalation Circuit Breaker (Human SME Authority)
        Orch->>Orch: Classify Risk Tier (R0-R3) & Check Evidence
        alt Missing Evidence or High-Risk (R2/R3)
            Orch-->>SME: LANE HALT: Tag Accountable Human SME
            SME->>Orch: Approve Authority Grant & Sign Decision Record (ADR)
        end
    end

    rect rgb(160, 230, 175)
        note over Orch,Gates: Phase 3: Agent Task Execution & Red-Team Pass (AI Execution Lanes)
        Orch->>Lanes: 4. Dispatch Discrete Tasks to Mutating Lanes (R0/R1 Scoped)
        Lanes->>Gates: 5. Execute Code & Run Red-Team Pass ("How would I break this?")
        Gates-->>Lanes: 6. Pass Verification & Bind Exact-Candidate SHA
    end

    rect rgb(160, 215, 245)
        note over Lanes,Ops: Phase 4: Release Readiness & Derived Receipts (Human Sign-off & Audit)
        Lanes->>Ops: 7. Submit Candidate Release Check (pr-reviewer & release-readiness)
        Ops-->>Lanes: 8. Authorise Production Deployment
        Lanes-->>PO: 9. Deploy & Emit Derived Status (sitrep)
    end
```

### Accountabilities: Human Squad vs. AI Harness

Skills supply capability; **named humans supply authority**.

| Delivery Stage | Primary AI Skill / Harness Primitive | AI Agent Capability | Accountable Human SME |
| :--- | :--- | :--- | :--- |
| **Requirements & Scope** | `spec-first-delivery` | Drafts acceptance contract & spec | **Product Owner** |
| **Architecture & ADRs** | `the-architect`, `cloud-expert` | Drafts ADRs & validates vendor constraints | **Lead Architect / Head of Eng** |
| **Data & Access Seams** | `mcp-server-scaffold` | Queries governed MCP data seams | **Head of Data / Security** |
| **Risk & Authority** | `using-the-harness` | Classifies risk tier (R0–R3) | **Delivery Manager / Lead** |
| **Verification & Red-Teaming** | `adversarial-gate`, `make check` | Runs red-team checks & test suite | **Lead Developer** |
| **Release & Rollback** | `release-readiness` | Validates deployment readiness | **Operations / SRE** |
| **Status & Receipts** | `sitrep` | Synthesises status from git artifacts | **Delivery Manager** |

### Core Operating Invariants

- **Capabilities scale velocity; Authority remains human**: AI agents draft code, specs, and execution plans, but named humans approve decisions at declared risk tiers.
- **The Escalation Circuit Breaker ("Silence never converts to permission")**: When evidence is missing or work touches R2/R3 risk, the execution lane halts and tags the human owner.
- **Receipts over polish**: Done means checks pass (`make check`), evidence manifests bind to exact commit SHAs, and status is derived from artifacts, not prose.

---

## Licence

This repository is open source under the [Apache License, Version 2.0](LICENSE) — free for personal and commercial use, modification, and redistribution.

The plugin's data-handling statement is available in the [Privacy Policy](docs/PRIVACY.md).

Attribution is part of the deal: derivative works must carry the [NOTICE](NOTICE)
file (Apache-2.0 §4(d)), which credits the author and this project's origin. The repository contains no usage telemetry; the licence cannot identify silent use. Stars, feedback, and voluntary adoption notes are welcome evidence that the harness is useful, but they are not licence conditions.

## This repo is about

- A **living DevEx harness** for AI-augmented development.
- A record of **what worked** in firsthand delivery experience.
- A set of **minimum viable guardrails** for agent-driven workflows.
- An opinionated baseline designed for team refinement.

Hyper-personalised workflows are inevitable; this is one of many. Shared contracts,
validation, and discipline remain essential.

## Where the harness came from

I’ve been building and writing under the banner of **#HarnessEngineering** for a while now — the idea that the model is the easy, commoditised part - relatively speaking, and the durable engineering lives in the scaffolding you wrap around it. So the rule files, the tools and MCP servers, the sandboxes, the orchestration, the hooks, the evals. This repo is the firsthand version of that argument — a reflection of over a year working hands-on across a variety of agent systems, coding copilots, and orchestrated multi-agent delivery.

If you want the narrative rather than the code, the write-ups that unpack this harness live here:

- **Part 2 — [Harness Engineering with Google Antigravity](https://medium.com/google-cloud/the-ai-native-developer-experience-part-2-harness-engineering-with-google-antigravity-7fb72dab243f)** (Medium, Google Cloud Community) — one harness across three surfaces: the IDE, the Agent Manager, the CLI.
- **Companion — [Supercharging Your Harness: Skills, Rules and MCP with Google Antigravity](https://itnext.io/supercharging-your-harness-skills-rules-and-mcp-with-google-antigravity-d2142e61c4fd)** (ITNEXT) — how the Skills, Rules and MCP primitives in this repo actually come together to make the harness invocable.

The broader industry is converging on similar language. One useful marker is Google’s
2026 paper [“The New SDLC With Vibe Coding: From ad-hoc prompting to Agentic
Engineering”](https://www.kaggle.com/whitepaper-the-new-SDLC-with-vibe-coding) by Addy Osmani, Shubham Saboo, and Sokratis Kartakis.

A few related themes and external signals line up with what this repository has been
saying from the field:

- **The harness can dominate the experience.** “10% model / 90% harness” is a useful
  engineering heuristic, not a universal measured ratio. The practical point is to debug
  tools, context, rules, permissions, and feedback loops as first-class system components.
- **Many apparent model failures are harness failures.** Missing tools, vague rules,
  absent guardrails, poor context, and weak validation are common, actionable causes. This
  is a field observation, not a claim that every failure has the same root cause.
- **The harness effect can be measured.** LangChain reported improving Deep Agents from
  52.8 to 66.5 on Terminal Bench 2.0 through harness changes, moving from outside the Top
  30 to the Top 5 at that time. Treat the result and rank as a historical experiment, not
  a permanent benchmark fact. See [LangChain’s experiment](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)
  and the [current Terminal Bench leaderboard](https://www.tbench.ai/leaderboard/terminal-bench/2.0).
- **Adoption is widespread, but measurements differ.** Surveys often mix AI tools,
  coding assistants, and agents, so this repo does not turn tool-use percentages into an
  “agent adoption” or “AI-generated code” claim. See the [JetBrains 2025 ecosystem
  report](https://blog.jetbrains.com/research/2025/10/state-of-developer-ecosystem-2025/) and [Stack Overflow 2025 survey](https://survey.stackoverflow.co/2025/ai).
- **The role is shifting from syntax to intent** — from writing code to specifying, verifying, and directing — with “intent as the new interface” as the destination.

Basically, **read that report.**

## Patterns worth borrowing: agent-skills convergence

Addy Osmani followed the paper with a practical artifact — **[agent-skills](https://github.com/addyosmani/agent-skills)** (MIT), 24 SKILL.md workflows encoding SDLC discipline for coding agents. I reviewed the lot against this harness. Most of it my setup (or your agent CLI of choice) already does natively. Four patterns are genuinely worth lifting, and they slot straight into the harness thinking above:

1. **Anti-rationalization tables.** Every skill ships a table of the excuses an agent makes to skip a step — paired with the rebuttal. This is a harness primitive I had not formalised: my gates ban bad *output*; this pattern pre-empts bad *reasoning* before the output exists. If you maintain your own skills, add one of these tables to each. Cheap to write, compounds fast.
2. **Doubt-driven development.** Adversarial in-flight review of high-stakes decisions — the agent must argue against its own approach before proceeding. I've been running this as the **Adversarial Gate** ("how would i break this?") since the start of this harness. Good to see the industry converge on the same move. If you only borrow one behavioural pattern, borrow this one.
3. **A meta-router skill.** As a skill library grows, the agent needs explicit routing.
   This harness implements that capability in `delivery-orchestrator`; the operating
   profile then maps capability names to whichever invocation syntax the team uses.
4. **Exit criteria over aspirational guidance.** The repo's quiet philosophy: process over prose. A skill that says "ensure quality" is decoration; a skill that says "done means these three checks pass" is a harness. Same discriminator i keep landing on everywhere: receipts, not polish.

Borrow the patterns. As ever — your mileage may vary.

## Standards conformance

**`devex-charter` is compliant with [Agent Plugins 1.0.0](https://agent-plugins.org/specification)**
— the open, vendor-neutral packaging standard
[announced by Google](https://developers.googleblog.com/agent-plugins-package-your-skills-tools-and-more/)
and stewarded by a Technical Steering Committee spanning Amazon, Cursor, Google, Microsoft,
OpenAI and Vercel. Its skills comply with
[Agent Skills](https://agentskills.io/specification).

That is a gate, not a badge — run it yourself:

```bash
make spec-conformance
```

The offline `make planning` gate (part of `make check`) also checks the declared
delivery documents, stable IDs, lifecycle states, task parents, dependencies,
supersession, local file links and presence of Done evidence. See the
[deterministic gate runbook](docs/DETERMINISTIC-GATES.md). Structural PASS does not
establish semantic correctness or release approval.

The check is standard-library Python, runs offline, and reports as its own CI job. It is
backed by 51 negative fixtures in `tests/test_plugin_packaging.py`, because a validator that
only ever passes is decoration.

**Scope of compliance, stated precisely.** The standard defines exactly **two** component
types — skills (`skills/`) and MCP servers (`mcp.json`). Commands, hooks, agents, rules and
LSP servers are explicitly **outside v1** (§7), so this plugin's slash commands and
session-start hooks are client-specific concerns, not conformance surface. They are declared
as **manifest extensions** (§8.1), whose contents the standard assigns no meaning to and
which conformant clients must ignore for namespaces they do not implement. This package does
**not** claim `.claude-plugin/` or `.kimi-plugin/` as §8.2 *directory* extensions — those
must be named after the namespace itself; ours are ordinary top-level directories, which the
standard treats as non-errors.

**What conformance buys you.** The root [`plugin.json`](plugin.json) is one portable entry
point that any conformant client can load. The four vendor manifests —
`.claude-plugin/`, `.kimi-plugin/`, `gemini-extension.json`, and the marketplace entry —
remain as client-specific projections, declared through the standard's `extensions` block
rather than left for a client to guess at. A harness that sells one shared contract should
not ship as a vendor fork.

**What the gate actually checks** — spec-required rules first, local hygiene marked as such:

| Surface | Rule | Source |
| --- | --- | --- |
| Root manifest | `$schema` const, name pattern, no key outside the ten the schema permits, `author` shape | Agent Plugins 1.0.0 |
| Skills | Name pattern and 64-char cap, frontmatter name matches directory, non-empty description within 1024 chars | Agent Skills |
| `skills/` fixed location | Real directory, not a symlink; `.agents/skills` alias stays relative and in-root | Spec (path safety) + local |
| `extensions` | Reverse-domain namespace keys; every declared plugin-relative path exists on disk | §8.1 + local |
| `mcp.json` | Closed transport union, reserved env vars, `cwd` rooting — enforced if the file is ever added | Agent Plugins 1.0.0 |
| Hook manifests | `hooks/hooks.json` (Claude Code) and root `hooks.json` (Antigravity) exist and are identical | **Local only** — hooks are outside the spec |
| Six manifests | Name and version agree across root, vendor and marketplace manifests | **Local only** |

**Two constraints worth knowing.** Canonical skills live in `skills/` — a real directory at
the standard's fixed discovery location — with `.agents/skills/` as a relative symlink for
runners that discover there natively (Codex, Kimi). That layout is the result of live install
testing, not theory: an earlier build had it the other way round, and **Codex's installer
dropped the symlink**, leaving a conformant client with zero skills at the fixed location.
The real directory now sits where the standard looks. And this package ships **no root
`mcp.json`**: it is optional in the standard, and
`.agents/mcp_config.json` is a teaching template naming example servers no client should ever
spawn. [ADR-002](architecture/decisions/ADR-002-agent-plugins-spec-conformance.md) records
both decisions and the trade-offs behind them.

## What’s inside this repo

- **[ABOUT.md](ABOUT.md)**
  Why I built DevEx Charter — PDLC over SDLC, the management problem, honest team-size
  scope (solo to ~12-person product teams), and links to the companion Substack essays,
  book and LinkedIn.
- **[BOOTSTRAP.md](BOOTSTRAP.md)**
  The drop-in, fifteen-minute path for a new team project.
- **[DEVELOPER_EXPERIENCE.md](DEVELOPER_EXPERIENCE.md)** (DX-001)
  The main guide covering guardrails, workflows, validation, spec-driven delivery, and AI-agent integration — the mechanics.
- **[Agent Skills Library](skills/README.md)**
  28 tracked capabilities for orchestration, architecture, specification, validation,
  review, release readiness, governance, plugin submission, status, cost, cloud operations,
  frontend performance, and selected platform work.
- **[Plugin Submission](skills/plugin-submission/SKILL.md)**
  The policy-backed directory and marketplace listing gate; its
  [capability specification](docs/PLUGIN-SUBMISSION.md) defines the external-send
  confirmation and receipt contract.
- **[Operating Model Bootstrap](skills/operating-model-bootstrap/SKILL.md)**
  A reusable released manual, project profile, checkpoint, evidence manifest, and thin
  agent-surface adapters for assigning authority, isolating parallel human/agent lanes,
  binding review to an exact candidate, and carrying work through delivery, observation,
  and honest completion.
- **[Companion Plugins](INTEGRATIONS.md)**
  The evaluated companion-plugin map: agent-craft lanes (TDD methodology, simplicity
  discipline, frontend design) route to installed sister plugins; the team contract
  stays canonical here. Reference, never vendor.
- **[The Four Delivery Records](docs/DELIVERY-RECORDS.md)**
  Issues, `STATUS.md`, `ROADMAP.md`, `CHANGELOG.md` — one fact, one owner; the rules that
  stop them drifting and a six-question audit with a command for every answer.
- **[Context-Graph Freshness](docs/CONTEXT-GRAPH-FRESHNESS.md)**
  A day-0 guard that keeps a semantic code graph from rotting silently: idempotent,
  lock-guarded, rebuilt only when stale, triggered by git hooks or the agent session start.
- **[Team Workflow](docs/WORKFLOW.md)**
  The skills dependency diagram, the requirement → ADR → ticket → evidence → status
  traceability chain, and the accountability model: how skills route work while named
  humans hold authority.
- **[CHANGELOG.md](CHANGELOG.md)**
  Material changes, narrow public-source attribution, and known usage limitations.

This repository is expected to **evolve** as tools, models, and workflows change. Dated
facts and prices are snapshots; verify them before making a current decision.

## Projects that helped shape this harness

These ideas were not written in isolation — they were forged while building, shipping, breaking, and iterating on real systems using AI-assisted and agent-driven workflows. (Besides my own delivery experience in the field)

### My Hackathons and Builds

- **[Devpost — project & hackathon portfolio](https://devpost.com/jpantsjoha/achievements)**
  My running track record of things I’ve designed, built, and shipped — hackathon entries, prototypes, and production tools. The proof-of-work behind the opinions in this harness.

### Chrome Apps

- **[Simple Focus Mode – Chrome Extension](https://github.com/jpantsjoha/simple-focus-chromeExt)**
  A minimalist Pomodoro-style productivity extension focused on intentional work and reduced distraction.
  Built as a fast-feedback experiment in shipping, UX constraints, and iterative delivery.
  Related write-up:

  - https://medium.com/devops-dudes/simple-focus-mode-boost-your-productivity-with-my-chrome-extension-3f5cf0f7b843
- **[C4X – C4 Model Diagrams for VS Code](https://marketplace.visualstudio.com/items?itemName=jpantsjoha.c4x)**
  A VS Code extension for authoring and visualising C4 architecture diagrams with AI-assisted generation and live preview.
  Used to explore developer experience, documentation-as-code, and AI-assisted design workflows.
  Additional links:

  - Open VSX: https://open-vsx.org/extension/jpantsjoha/c4x
  - Source: https://github.com/jpantsjoha/c4x-vscode-extension
  - Build story: https://medium.com/google-cloud/how-i-built-the-c4x-antigravity-ide-extension-with-googles-gemini-3-6feb74f8a4b2

### 🧠 Slack + Cloud AI

- **[BriefOps – Slack + Google Cloud AI Summarisation](https://github.com/jpantsjoha/briefops-public)**
  A Slack application leveraging Google Cloud and Vertex AI to summarise conversations, documents, and shared context.
  Used to explore agent-assisted knowledge extraction, permissions, governance, and delivery guardrails in a real SaaS workflow.
  Related article:
  - https://medium.com/google-cloud/slack-googlecloud-briefops-streamlining-slack-comms-with-gcp-ai-powered-summarisation-ec2151672731

## My Thoughts on this Agentic Ways of Working

- **Medium**: https://jaroslav-pantsjoha.medium.com  My GDE and Technical write-ups
  Typical subjects i cover:

  - Developer experience
  - Platform engineering
  - Cloud & AI delivery
  - Agentic workflows
  - Applied AI

Relevant posts will be cross-linked here as this harness evolves.

- [Supercharging Your Harness: Skills, Rules and MCP with Google Antigravity](https://itnext.io/supercharging-your-harness-skills-rules-and-mcp-with-google-antigravity-d2142e61c4fd) (ITNEXT) — how the Skills, Rules and MCP primitives come together to make the harness ship safe, consistent output.

## About the author

Created and maintained by **Jaroslav Pantsjoha**, Google Developer Expert (Google Cloud), speaker and author. Prolific builder, learner, and the author of the **"Ways of Working and AI Adoption at the Enterprise"** series and two books:

- *Building the Agentic Enterprise on Google Cloud* (Packt) — a practical field guide to designing, deploying, and operating agentic AI systems.
- *Mastering Multi-Agent Systems on Google Cloud* (AVA Publishing, Co-Author with Anupam Phoghat) — build, deploy, and operate production agentic AI with ADK, Vertex AI, and the complete GCP stack.

- LinkedIn: [uk.linkedin.com/in/johas](https://uk.linkedin.com/in/johas)
- Google Developer Expert: [me.developers.google.com/u/jpantsjoha](https://me.developers.google.com/u/jpantsjoha)

Attribution requirements for copies and adaptations live in [NOTICE](NOTICE). The Adversarial Gate name and "how would I break this?" framing are his contribution to the #HarnessEngineering body of work.

## Status

This is an active, evolving project.
Expect revisions, additions, and corrections as tools and practices mature.

Feedback, discussion, and constructive disagreement are welcome.

## Guarded model routing

Use deterministic tools first. Trial a smaller model only for bounded, non-sensitive,
read-only tasks with independent acceptance checks. Keep code changes and unqualified
work on the baseline; count failed attempts, review and repair when comparing cost.

The [routing guide](skills/cost-guardrail/references/model-routing.md) explains adoption,
measurement and rollback. This repository’s [pilot settings](docs/MODEL-ROUTING.md)
select Luna high and Sol medium. Efficiency gains remain unproven; Luna high has not
been evaluated here. Routing and monitoring are manual, and installing the plugin does
not activate a pilot in consumer projects.
