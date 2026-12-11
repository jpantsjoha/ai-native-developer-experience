# Target solution architecture (TSA) template

A TSA says where the solution is going: the North Star, the capabilities that get it
there, and how the system's containers change on the way. A statement of work (SOW) is
too generic to steer people or agents day to day; the TSA is the shared "where we're
going" that both read before they plan or build.

Every engagement writes one **by the end of week six**. The tech lead owns it and refines
it; agents draft, diagram and cross-check against it, but never accept it.

Copy this outline into the engagement's documentation repository, at `docs/tsa/TSA.md`
or wherever that repository keeps its architecture (for example `architecture/TSA.md`),
and record the path in the profile's `the-architect` routing row. Replace every angle-bracket placeholder with a verified fact
or `not yet established — owner: <role>; required before: <trigger>`. Never invent a
capability, epic or SOW position to fill a row.

## How to keep it useful

- **Target, not inventory.** It describes where the solution is going. The as-built
  system is revised toward it; it is not a record of everything that exists.
- **Epics, not tickets.** Each capability cites one epic. Where no epic exists, write
  `no epic yet` and raise it; do not cite tickets. Small features go in a note on the
  capability, not in a diagram.
- **Agreed is solid; discussed is dashed.** Anything raised but not agreed (it may come,
  it may not) is drawn dashed in every view and marked `discussed` in every table. Never
  present a discussed item as committed.
- **SOW position is explicit.** Every capability says `In SOW: Yes`, `Partly` or `No`.
  Work outside the SOW can still be built (best effort, change request or trade), but it
  is recorded as outside the SOW so scope stays visible without refusing work.
- **Delivery lives elsewhere.** Dates, owners, ticket status and progress belong in the
  delivery tracker, not here. Link to it.

---

## TSA outline

```markdown
# <Engagement or product name> — target solution architecture

**Version:** <0.1 draft | 1.0 agreed | …>
**Status:** <draft | agreed for planning | superseded by vN>
**Owner:** <tech lead role> · **Contributors:** <architects, product owner, agents>
**Last reviewed:** <YYYY-MM-DD> · **Next review:** <cadence or trigger>
**Contract basis:** <SOW / acceptance record reference>
**Delivery tracker:** <link to the separate tracker that holds dates, owners and status>

## 1. Purpose and North Star

- Purpose: <one or two sentences: why this solution exists and for whom>
- North Star: <the target state in one sentence, with the horizon it is aimed at>
- Measure of success: <observable outcome and how it is measured>
- Out of scope: <boundaries the TSA will not cross>

## 2. Horizons

| Horizon | Timeframe | What is true at the end of it | Contract cover |
|---|---|---|---|
| Now | <current release or phase> | <capabilities live or being built> | <SOW reference> |
| Next | <next release or phase> | <capabilities planned next> | <SOW reference or `not yet funded`> |
| Target | <North Star horizon> | <the end state> | <SOW reference, `partly funded` or `not funded`> |

## 3. Capabilities

| Capability | Horizon | In SOW | Epic | State | Notes |
|---|---|---|---|---|---|
| <business or platform capability> | <Now / Next / Target> | <Yes / Partly / No> | <epic key or `no epic yet`> | <agreed / discussed> | <small features, constraints, data sources> |

`Partly` names which part is in the SOW. `No` names the route it would take
(best effort, change request or trade) once someone decides to take it forward.

## 4. Containers: today and target

Two C4 container views (or one view with a legend for the change), each naming the
containers, data stores, external systems and the flows between them.

- **Today:** what is deployed or being built now.
- **Target:** the North Star view. New containers that are agreed are solid; containers,
  integrations or data sources that are only discussed are dashed.

<diagram source, e.g. C4 model, C4X or Mermaid; dashed = discussed>

## 5. Gaps and decisions

| Gap (today → target) | Capability | Decision record | State |
|---|---|---|---|
| <what has to change> | <capability row> | <ADR link, or `open — owner: <role>; needed by: <trigger>`> | <open / decided / superseded> |

Each architectural decision gets its own ADR; this table links to it rather than
repeating it.

## 6. Delivery items

Not tracked here. See <delivery tracker link> for dates, owners, ticket status and
progress against each epic.

## 7. Revision history

| Version | Date | Change | Agreed by |
|---|---|---|---|
| <0.1> | <YYYY-MM-DD> | <first draft> | <role> |
```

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
