# Solution architecture (SA) tracker and the delta vectors

The SA tracker sits beside the TSA (`docs/tsa/sa-tracker.md`). It records where delivery
stands against the target and every **delta**: anything that moves the solution away from
the TSA, or the TSA away from the truth. Deltas are recorded the day they are seen, by
vector, so a growing gap is visible to every later engineer, operator and agent instead of
living in one person's head.

## The vectors

| Vector | What it catches | Usually found by |
|---|---|---|
| `scope` | An ask beyond or against the contract or the agreed requirements | Scope check at intake; signal reconciliation |
| `build` | The build has gone somewhere the target does not, or a target part is still missing | Design coherence review; pull request review |
| `design` | A design record (HLD, LLD, ADR) no longer matches the build or the TSA | Design coherence review; ADR coherence |
| `sources` | A data source or system of record is new, changed, retired, or not in TSA section 6 | Signal reconciliation; data specialist review |
| `naming` | A component or source named by a vendor or product where its intent should be, or a vendor that no longer matches the capability it is listed for | TSA review; design coherence review |
| `funding` | The target needs something the contract does not fund | Monthly TSA review |
| `platform` | An external platform or service changed: released, deprecated, a new region | Platform research ([REVIEW.md](REVIEW.md), research validation) |
| `standards` | A client standard arrived, changed, or is still missing | Architecture board preparation |

Open statuses: `Open`, `Drift`, `In design`, `Waiting`. Closed: `Closed`, `Decided`,
`Resolved`, `Done`, `Agreed`, `Superseded`, `Rejected`. Escape a pipe inside a cell as
`\|`; a row with the wrong number of cells should count as open and unclassified. A row is closed by the decision or the TSA version that resolved
it. Scope itself is decided by scope check and the people who own it, never in the
tracker: the tracker records the architectural effect and points to the same record.

A harness can count open rows by vector and the age of the oldest, and show that count at
every session start, so the gap is seen without anyone remembering to look. A delta open
longer than about two weeks means the TSA needs a revision or the delta needs a decision.

## The outline

````markdown
# <Engagement or product name> — solution architecture tracker

Where delivery stands today against the [target solution architecture](TSA.md), and every
open delta between the target and what is asked, built, designed, sourced, named or funded.
Anyone who confirms a change updates it, with evidence, by pull request.

**Last reviewed:** <YYYY-MM-DD> · **TSA version:** <0.1, draft>

## 1. Deltas

One row per delta. A delta is anything that moves the solution away from the TSA, or the TSA
away from the truth. Add the row the day it is seen; close it with the decision or the TSA
version that resolved it. Scope is decided by scope-check and the technical director, never
here: this table records the architectural effect and points to the same record.

| ID | First seen | Vector | Record | What changed | Architectural effect | SOW position | Owner (role) | Status |
|---|---|---|---|---|---|---|---|---|

<!--
Vectors (use these words; the harness counts open rows by vector):
- scope: an ask beyond or against the contract or the agreed requirements
- build: the build has gone somewhere the target does not, or a target part is still missing
- design: a design record (HLD, LLD, ADR) no longer matches the build or the TSA
- sources: a data source or system of record is new, changed, retired or not in TSA section 6
- naming: a component or source is named by a vendor or product where its intent should be,
  or a vendor no longer matches the capability it is listed for
- funding: the target needs something the contract does not fund
- platform: an external platform or service changed (released, deprecated, new region)
- standards: a client standard arrived, changed, or is still missing
Open statuses: Open, Drift, In design, Waiting. Closed: Closed, Decided, Resolved, Done,
Agreed, Superseded, Rejected. A row the harness cannot read (wrong number of cells) counts
as open and unclassified; escape a pipe inside a cell as \|.
Example row:
| D-1 | 2030-03-12 | sources | Weekly call, 2030-03-11 | A second news provider proposed | A new source and its licence | Not in the SOW | Data lead | Open |
-->

## 2. Status

### 2.1 Legend

⬜ missing · 🟨 designed · 🟧 partly there · 🟩 meets the target, in every environment through production. Environments in order: <local, dev, staging, production>.

### 2.2 By capability

| Capability (TSA section 4) | Today | Evidence | Next step |
|---|---|---|---|
| <capability> | <mark (environments)> | <merged PR, deployment, CI run or record> | <what moves it> |

## 3. Review log

### <YYYY-MM-DD>: <monthly review | event: what triggered it>

- Deltas opened and closed: <IDs>
- Status cells changed: <capability: from → to, with evidence>
- TSA change proposed: <none | section and why>
- Not checked: <what, and why>

## 4. Change log

| Date | Who (role) | What changed | Evidence |
|---|---|---|---|
````
