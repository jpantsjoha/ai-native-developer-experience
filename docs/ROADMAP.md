# Delivery roadmap

Public milestones for DevEx Charter, in planned order (see State for active sequencing
under the scope freeze). Each milestone is published here only once it is accepted;
detailed plans and experiments are maintained outside this repository.

**Control-scope freeze (accepted by JP, 30 November 2026):** Net-new defensive and
code-quality controls (new skills, hooks, or ratchets) are frozen while **Milestone 3**
produces objective delivery-value evidence. Explicit exemptions: (1) Milestone 3's first
deliverable — the `OUT-001` Value Outcome Contract schema (accepted for an opt-in pilot) and its `validate_delivery.py` check — (2) surgical
defect fixes to already-shipped `v0.8.0` controls, and (3) the
`target-solution-architecture` skill, a delivery method rather than a control — together
with its opt-in `foundations-check` SessionStart/SA-tracker reminder and the operating
profile's linked-repository and external-context registry tables — exempted by JP on
12 December 2026, and (4) the maturity stages and the delivery narrative templates, already
merged in development and included in `v0.9.1` at JP's direction of 25 December 2026.
Milestones 4 and 5 (including `TCO-001` `--join` on-ramp) remain paused
for net-new controls while Milestone 3 takes priority for `v0.10.0`. The freeze is lifted or
revised only by JP (`@jpantsjoha`) once the Milestone 3 trial reports its findings
(whether positive, null, or negative).

## Delivery value comes first

1. The [OUT-001 pilot](../requirements/OUT-001.md) informed a decision to try
   source suggestions. [Two component comparisons](SOFTWARE-FACTORY.md#what-we-measured)
   are complete. The full team trial remains open.
2. Compare the existing team workflow with Charter on matched tasks. Record operator
   minutes per independently accepted change, total cost, rework and defects. Include
   failed attempts. Publish the uncertainty and the decision even if no gain appears.
3. After the owner revisits the freeze, consider a separate trial of Charter alone
   against Charter with the optional Software Factory. Keep the first comparison
   intact so the team can tell which change helped. This is a proposal, with no
   new controls enabled.

| Order | Milestone | Exit evidence | State |
| --- | --- | --- | --- |
| 1 | DevEx Charter rename (#34) | Aligned manifests, migration guide, local checks and independent review | Released in v0.5.0 |
| 2 | Verified migration to DevEx Charter | Fresh install, upgrade, duplicate-discovery and rollback results on each supported host; directory listings updated | Open (host verification is unaffected by the freeze; Milestone 3 is the active priority ahead of Milestone 2 while the freeze is in effect) |
| 3 | Demonstrated delivery value (including opt-in `OUT-001` Value Outcome Contract) | Accepted `OUT-001` outcome schema and `validate_delivery.py` check (exempt under the freeze) with one live outcome declared in this repository's operating records; bounded paired trial (with vs. without harness, interleaved runs, pre-registered metrics, independent acceptance) with uncertainty and regressions reported | Open — active priority under the 30 November 2026 scope freeze (accepted by JP) |
| 4 | Delivery planning validator ([DPS-001](../requirements/DELIVERY-PLANNING-SYSTEM.md)) | Offline structural gate shipped (`make planning`); remaining DPS scope accepted | Paused for net-new controls under scope freeze (offline `DPS-001` FR-8 gate shipped) |
| 5 | Adoption modes and the human-in-the-loop queue ([AMH-001](../requirements/ADOPTION-MODES-HITL.md), [ADR-006](../architecture/decisions/ADR-006-adoption-modes-and-hitl-queue.md)) | Solo and team modes in the operating profile; a local, uncommitted queue at `HITL/OPERATOR/`; escalation, skill maintainer and outside-context rules; validated by structural checks, worked behavioural scenarios and independent review. Value outcomes (a declared success metric) are sequenced ahead inside Milestone 3 via opt-in `OUT-001` | Paused for net-new controls under scope freeze. Built: orchestrator entry (`AMH-001` FR-6, [v0.7.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.7.0)), row-format validation (`AMH-001` FR-3) and idempotent migration + repo ignore setup (`AMH-001` FR-2 partial: `scripts/hitl_queue.py`, `HITL/OPERATOR/README.md`, `make hitl`, [v0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0); git-ignore guard hardened in [PR #57](https://github.com/jpantsjoha/ai-native-developer-experience/pull/57) for `v0.8.1`). Not built: solo/team profile modes (`AMH-001` FR-1), bootstrap queue creation (`AMH-001` FR-2), session-close blocker trigger in records task (`AMH-001` FR-4), escalation/collect/clear (`AMH-001` FR-5), skill maintainer (`AMH-001` FR-7) and outside-context adapter rule (`AMH-001` FR-8) |

Earlier releases — including the `v0.8.0` design harness (`design-steward`, `literal_ratchet.py`,
opt-in hook templates and existing-repo adoption) — are recorded in the [changelog](../CHANGELOG.md).
