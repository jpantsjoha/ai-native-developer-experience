# Delivery roadmap

Public milestones for DevEx Charter, in order. Each milestone is published here only once
it is accepted; detailed plans and experiments are maintained outside this repository.

**Control-scope freeze (30 November 2026):** Net-new defensive and code-quality controls
(new skills, hooks, or ratchets) are frozen until **OUT-001** (Value Outcome Contract) and
a bounded **Milestone 3** delivery-value trial produce objective evidence. Surgical bug
fixes to already-shipped `v0.8.0` controls remain allowed. The next minor release
(`v0.9.0`) is about proving value outcomes, not adding more controls.

| Order | Milestone | Exit evidence | State |
| --- | --- | --- | --- |
| 1 | DevEx Charter rename (#34) | Aligned manifests, migration guide, local checks and independent review | Released in v0.5.0 |
| 2 | Verified migration to DevEx Charter | Fresh install, upgrade, duplicate-discovery and rollback results on each supported host; directory listings updated | Open |
| 3 | Demonstrated delivery value (preceded by **OUT-001** Value Outcome Contract) | Accepted OUT-001 outcome schema + validator check with one live outcome declared here; bounded paired trial (with vs. without harness, interleaved runs, pre-registered metrics, independent acceptance) with uncertainty and regressions reported | Open — active priority under the 30 November 2026 scope freeze |
| 4 | Delivery planning validator ([DPS-001](../requirements/DELIVERY-PLANNING-SYSTEM.md)) | Offline structural gate shipped (`make planning`); remaining DPS scope accepted | In progress |
| 5 | Adoption modes and the human-in-the-loop queue ([AMH-001](../requirements/ADOPTION-MODES-HITL.md), [ADR-006](../architecture/decisions/ADR-006-adoption-modes-and-hitl-queue.md)) | Solo and team modes in the operating profile; a local, uncommitted queue at `HITL/OPERATOR/`; escalation, skill maintainer and outside-context rules; validated by structural checks, worked behavioural scenarios and independent review. Value outcomes (a declared success metric) are sequenced ahead via OUT-001 above | In progress. Built: orchestrator entry (FR-6, [v0.7.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.7.0)) and operator-queue validator/migration (`scripts/hitl_queue.py`, `HITL/OPERATOR/README.md`, `make hitl`, [v0.8.0](https://github.com/jpantsjoha/ai-native-developer-experience/releases/tag/v0.8.0)). Not built: solo/team profile modes (FR-1), bootstrap queue creation (FR-2), escalation/collect/clear (FR-5), skill maintainer (FR-7) and outside-context adapter rule (FR-8) |

Earlier milestones—including the `v0.8.0` design harness (`design-steward`, `literal_ratchet.py`,
opt-in hook templates and existing-repo adoption)—are recorded in the [changelog](../CHANGELOG.md).
