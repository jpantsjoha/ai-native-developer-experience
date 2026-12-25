# Target solution architecture (TSA) outline

A TSA says where the whole solution must be by the end of the engagement, in what order it
gets there, and what must be decided on the way. A statement of work (SOW) is too generic
to steer people or agents day to day; the TSA is the shared "where we're going" that both
read before they plan or build.

Every engagement agrees one **by the end of week six**. The tech lead owns it; agents
draft, diagram and cross-check against it, but never accept a version.

Write it in the engagement's documentation repository, at `docs/tsa/TSA.md` or wherever
that repository keeps its architecture, and record the path in the profile's
`target-solution-architecture` routing row. Replace every angle-bracket placeholder with a
verified fact or `not yet established — owner: <role>; required before: <trigger>`. Never
invent a capability, epic, owner, date or SOW position to fill a row.

## How to keep it useful

- **About six pages, visual first.** Each section opens with its point in one sentence,
  then a figure or a table. Prose explains only what the figure cannot.
- **A target, not an inventory, and not a commitment.** Every capability says who pays for
  it: `In SOW: Yes`, `Partly` or `No`, with the route for what the contract does not fund
  (change request, option, trade). Work outside the SOW can still be built; it is recorded
  as outside it, so scope stays visible without refusing work.
- **Agreed records govern.** Where the TSA and an agreed design or ADR differ, the record
  wins until it changes. The TSA proposes; ADRs decide.
- **Intent before product.** Name each component and source by what it is for, then the
  product: "Evaluation and tracing service (a tracing product)", not the product's name
  alone. A vendor name standing in for intent is a `naming` delta.
- **Agreed is solid; discussed is dashed,** in every view and table. A part the target
  needs that does not exist yet is tagged `missing`, with the milestone that closes it
  ([C4X views](C4X-VIEWS.md)).
- **Every claim cites a record:** a contract section, a requirement, a design, an ADR, a
  ticket key, or code at a named commit. Anything not agreed is marked Proposed or Open
  and listed in "Gaps and decisions".
- **Epics, not tickets.** Dates, owners and ticket status live in the delivery tracker;
  where delivery stands against the target lives in the [SA tracker](SA-TRACKER.md).
- **Keep every numbered section.** Drop a concern in section 5 that does not apply, and
  say why in one line.

---

## The outline

````markdown
# <Engagement or product name> — target solution architecture

**Version:** <0.1>
**Status:** <draft | in review | agreed (only a version or date may follow) | superseded by vN>
**Owner:** <tech lead role>
**Peer reviewer:** <named before the status leaves draft>
**Audience:** <for example the client's architecture board, the client's IT operations, the team>
**Scope:** <the whole solution, from today's release to the target horizon and handover>
**Last reviewed:** <YYYY-MM-DD> · **Next review:** <monthly, and at each release gate>
**SA tracker:** [sa-tracker.md](sa-tracker.md): where delivery stands against this target, and the open deltas


## Highlights

| Version | Date | Highlights |
|---|---|---|
| <0.1> | <YYYY-MM-DD> | <features and decisions only, one line> |

## 1. Purpose, North Star and horizons

- **Purpose:** <why this solution exists and for whom>
- **North Star:** <the target state in one sentence, and the horizon it aims at>
- **Measure of success:** <observable outcome, how it is measured, who confirms it>
- **Out of scope:** <boundaries this architecture will not cross>

| Horizon | Client release | Contract phase (approximate end) | What it delivers |
|---|---|---|---|
| Today | <current release> | <phase> | <capabilities live or being built> |
| Next | <next release> | <phase> | <capabilities planned next, and the foundations they need> |
| Target | <target release> | <phase; handover> | <the end state> |
| Beyond | <later> | Outside this contract | Options only |

<Figure 1: maturity roadmap from today to the target, one row per capability, one column per milestone.>

## 2. Drivers, constraints and principles

### 2.1 Users and what the solution is for

<Priority users by role, what each needs, and the measure of success they would recognise. Mark what the client has not confirmed as Proposed.>

### 2.2 Constraints

- **Platform:** <where it runs and what may not change>
- **Infrastructure code:** <extend or replace, and the tools>
- **Models and AI services:** <which, where they run>
- **Releases and environments:** <who deploys where>
- **Residency and data:** <where data is stored and processed>

### 2.3 Principles

| Principle | Why |
|---|---|
| **P1.** <one sentence> | <the reason, with its record> |

## 3. Architecture today and at the target

<One sentence: the parts the target needs that today's build lacks.>

- Figure 2: containers today, with gaps (`diagrams/02-containers-now.c4x`).
- Figure 3: containers at the target (`diagrams/03-containers-target.c4x`).
- Figure 4: system context at the target, with who uses and runs it (`diagrams/04-context-target.c4x`).

## 4. Capabilities against requirements

<One sentence: how many capabilities have nothing built yet.>

| Capability (intent) | Requirement record | Gap today (dated) | Target | In SOW | Epic | State |
|---|---|---|---|---|---|---|
| <business or platform capability> | <requirement or design reference> | <what is missing, as at a date> | <what is true at the target> | <Yes / Partly / No> | <epic key or no epic yet> | <agreed / discussed> |

`Partly` names which part is in the contract. `No` names the route it would take (change
request, option, trade) once someone decides to take it forward.

## 5. Architecture by concern

<One sentence: the two or three gaps that carry the most risk.> Figure 5 shows the target in
operation as a numbered dynamic view (`diagrams/05-operation-target.c4x`). Each concern gives
the gap, then the target. Keep the ones that apply:

### 5.1 Identity and access
### 5.2 Retrieval, memory and data access
### 5.3 AI quality and evaluation
### 5.4 Observability
### 5.5 Platform and delivery
### 5.6 Scale and cost
### 5.7 Security, residency and governance

## 6. Data sources and systems of record

<One sentence: how many sources are in use and how many are candidates.> A system of record
holds the authoritative copy of a piece of data; name it for each source.

| Source | Kind | Status | System of record | What the solution uses it for | Where users see it | Licence and owner |
|---|---|---|---|---|---|---|
| <source, by intent then product> | <licensed API, file, internal> | <in use / in build / candidate> | <the provider, or this solution> | <purpose> | <screen or feature> | <who holds the licence> |

## 7. Standards and best practice

| Area | Client standard (seen / referenced, not seen / none known) | Public reference used | Version and date read |
|---|---|---|---|
| <area> | <standard or none known> | <publisher's own page> | <version, YYYY-MM-DD> |

Re-read each reference at its link before a version is shared, and record the date. Name
only public standards and services in any web search, never the client or its design.

## 8. Gaps and decisions

| # | Gap or decision | Record to write | Decided by (role) | Needed by | Status |
|---|---|---|---|---|---|
| 1 | <what has to change or be decided> | <ADR or design, or open> | <role> | <milestone or date> | <open / decided / superseded> |

## 9. Architecture health check

Asked at every review. Confidence is High (checked in records and code), Medium (one of the two) or Low (inference).

| # | Question | Answer in this version | Confidence |
|---|---|---|---|
| H1 | Scale: what breaks first? | <answer, with evidence> | <High / Medium / Low> |
| H2 | Cost: is the cost per user and per AI call known? | | |
| H3 | AI quality: is every AI output measured, offline and in production? | | |
| H4 | Observability: is tracing on where it matters? | | |
| H5 | Identity: does the build match the design? | | |
| H6 | Data: are sources licensed, traced and current against section 6? | | |
| H7 | Managed services: which would remove work or risk now? | | |
| H8 | Evolution: can the next horizon be added without rework? | | |
| H9 | Standards: how many of the named standards have been seen? | | |

## 10. Glossary and record status

| Term | Meaning |
|---|---|
| <term or record> | <plain meaning; for a record, its status (Draft, Proposed, Agreed)> |

## 11. Change log

| Version | Date | Author (role) | Changes | Agreed by |
|---|---|---|---|---|
| <0.1> | <YYYY-MM-DD> | <role> | <first draft> | <role> |
````

---

## Scope-delta cross-check

When new work arrives (a requirement, ticket, design or ask), the agent reads the TSA
before planning and reports which of these it is, with the row it matched:

| Result | Meaning | What happens |
|---|---|---|
| **Aligned** | Matches an agreed capability with `In SOW: Yes` and an epic | Proceed through the normal golden thread |
| **Partly covered** | Matches a capability that is `Partly` in the SOW, `discussed`, or has `no epic yet` | Say which part is not covered; the product owner decides before build |
| **Scope delta** | No capability covers it, or it is `In SOW: No` | Report it to the tech lead and product owner as a scope delta; it is built only after a recorded decision, and the TSA gains a dashed row until then |
| **Contradicts** | It works against the North Star or an agreed target container | Warn the tech lead with the evidence before any build; it needs a recorded decision, usually an ADR |

The check is advisory evidence for the humans who own scope; an agent never accepts a
scope change or edits the SOW position of a capability on its own authority.
