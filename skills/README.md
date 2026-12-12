# Agent Skills Library

A portable, reusable skills library for agent-powered delivery teams.

> **Speed is easy. Safe speed is engineered.** — JP, #HarnessEngineering

These skills encode the discipline that helps agentic systems stay safe and coherent. They
are distilled from the DX-001 harness and firsthand delivery experience. Borrow and adapt
the patterns; they do not make a project production-ready by themselves.

Each skill is a `SKILL.md` in its own directory. Keep the tracked canonical copy under
`skills/<name>/SKILL.md` (`.agents/skills/` is a discovery alias). Configure a thin adapter or discovery path when a chosen
assistant expects a different location; do not maintain divergent skill constitutions.

---

## The 28 Skills

| Skill | One-line purpose |
|---|---|
| [`using-the-harness`](./using-the-harness/SKILL.md) | Session-start orientation: the contract, the routing table, and how companion plugins supply craft capabilities |
| [`product-owner`](./product-owner/SKILL.md) | Vision, journeys, evolving requirements and product acceptance |
| [`cxo-oversight`](./cxo-oversight/SKILL.md) | Material strategic value, cost/risk and operating ownership |
| [`test-strategy`](./test-strategy/SKILL.md) | Acceptance-to-check coverage through the actual user path |
| [`spec-first-delivery`](./spec-first-delivery/SKILL.md) | Force plan / HLD / ADRs before any code is generated |
| [`adversarial-gate`](./adversarial-gate/SKILL.md) | JP's red-team pass: "how would I break this?" — catches brittle assumptions before they ship |
| [`release-readiness`](./release-readiness/SKILL.md) | Go / no-go gate: failure modes, rollback, cost, prod bar, definition of done |
| [`release-manager`](./release-manager/SKILL.md) | SemVer release process governance: ADR, changelog discipline, tag authority, pipeline wiring |
| [`delivery-orchestrator`](./delivery-orchestrator/SKILL.md) | Decompose an epic into atomic parallel tasks; route to the right skill; owns delivery controls |
| [`the-architect`](./the-architect/SKILL.md) | Architecture decisions, trade-off analysis, ADR authoring — routes cloud decisions to the matching vendor expert |
| [`target-solution-architecture`](./target-solution-architecture/SKILL.md) | Create, update and review the engagement's target solution architecture: outline, C4 views as text, delta tracker by vector, coherence and research review |
| [`governance-guardrail`](./governance-guardrail/SKILL.md) | Enterprise policy, compliance, and approved-vendor alignment — triggered at R2/R3, feeds adversarial-gate |
| [`cloud-expert`](./cloud-expert/SKILL.md) | Cloud guardrails for GCP, AWS, Azure and Alibaba Cloud: identity least-privilege, mechanical policy, data boundaries, residency, cost, official-source validation — one procedure, four vendor references |
| [`adk-expert`](./adk-expert/SKILL.md) | Google ADK orchestration patterns; boundaries not tutorials |
| [`mcp-server-scaffold`](./mcp-server-scaffold/SKILL.md) | Scaffold and govern an MCP server as a bounded tool seam |
| [`domain-validator`](./domain-validator/SKILL.md) | Validate agent output against declared domain rules before trusting it |
| [`pr-reviewer`](./pr-reviewer/SKILL.md) | Review gate: correctness, reuse, simplification — receipts not polish |
| [`cost-guardrail`](./cost-guardrail/SKILL.md) | LLM/token cost awareness: model tiering, budgets, right-sizing |
| [`get-it-done`](./get-it-done/SKILL.md) | Pursue an agreed goal to a merged, working outcome without waiting: branch, gate, independent review, merge, prune, bank the operator's decisions |
| [`wrap-it-up`](./wrap-it-up/SKILL.md) | Close out the in-flight set: every item merged, deferred with a record, or operator-blocked with a decision brief; clean baseline and release advisory |
| [`github-manager`](./github-manager/SKILL.md) | Cost-effective, consistent GitHub operations: CI triggers, Actions billing, issues, labels, branch protection, releases |
| [`sitrep`](./sitrep/SKILL.md) | Synthesise a status / standup / situation-report from work state |
| [`system-performance-guardrail`](./system-performance-guardrail/SKILL.md) | Measure, root-cause, fix, verify and record developer-machine contention — cloud sync, indexers, MCP fleets, orphaned automation browsers — plus the test-hygiene contract |
| [`operating-model-bootstrap`](./operating-model-bootstrap/SKILL.md) | Install a versioned manual, profile, adapters, checkpoints, and exact-candidate evidence contract for a human–AI squad |
| [`plugin-submission`](./plugin-submission/SKILL.md) | Govern directory and marketplace listings: current policy, artifact eligibility, final confirmation, and receipts |
| [`frontend-performance-audit`](./frontend-performance-audit/SKILL.md) | Measure Core Web Vitals, load traces, throttled conditions and heap growth via chrome-devtools-mcp — with the routing rule that keeps browser tools from overlapping |
| [`cloud-checkup`](./cloud-checkup/SKILL.md) | Read-only SRE checkup of a GCP project — deterministic probes, one fixed status table (LIVE / WARNING / RED / INCONCLUSIVE), one `OVERALL:` notification; in-session or scheduled |
| [`design-steward`](./design-steward/SKILL.md) | Own a project's design language: baseline records as authority, tokens-only method, platform guideline checklist with dated quotes, pixel and probe proof, reviewer checklist |

---

## Philosophy

- **Treat “10% model / 90% harness” as a heuristic, not a measured constant.** These skills
  make the surrounding system explicit and testable.
- **Exit criteria over aspirational guidance.** A skill that says "ensure quality" is decoration. A skill that says "done means these three checks pass" is a harness.
- **Receipts, not polish.** Every skill produces a concrete artefact or a pass/fail verdict, not a narrative.
- **Attribute the Adversarial Gate to JP (Jaroslav Pantsjoha)** — the name and “how would I
  break this?” framing are his #HarnessEngineering contribution. The anti-rationalisation
  table format was adopted after reviewing Addy Osmani's MIT-licensed
  [`agent-skills`](https://github.com/addyosmani/agent-skills).

Rinse and repeat.
