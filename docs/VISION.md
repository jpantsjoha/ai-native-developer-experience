# Vision — Shared Delivery Practices for Human–AI Teams

A team should be able to change its mind about a product based on evidence. The product
owner names the user problem and decides whether the result merits more investment.
The technical lead explains what changed and what the team verified. The release owner
decides whether to expose the change to users. In a solo project one person may hold
all three responsibilities. Independent review still needs a separate reviewer.

The business case is less time reconstructing decisions, less rework after handoffs
and earlier detection of work that fails to help users. We will measure those effects
before claiming a gain. Teams can adopt Charter with their existing tickets, repositories
and release tools. The [delivery record](DELIVERY-RECORDS.md#following-one-change) links
those sources so that a change of tool does not erase the decision.

### Where automation belongs

The Software Factory belongs within Charter as an optional execution capability.
A deterministic check can compare revisions, inspect named results and report a mismatch.
People decide whether the tests address the need, whether risk is acceptable and what to
do after release. A dashboard such as DevDash may display the evidence. Neither a dashboard
nor a personal knowledge system is required to use Charter.

An accepted outcome gives the team a reason to start. Observation gives it a reason to
continue, revise or stop. A discovery task may end with a documented decision to stop.

The harness succeeds when it makes these behaviours routine:

- the Product Owner validates requirements before implementation is dispatched;
- the delivery orchestrator owns the plan and decomposes accepted outcomes into a
  dependency-aware task tree;
- planner context stays focused on intent, interfaces, decisions, and convergence while
  worker context stays bounded to one independently verifiable task;
- GitHub milestones, epics, tasks, pull requests, and repository documents point to one
  another without competing as sources of truth;
- roadmap, status, changelog, ADRs, and evidence are reconciled at defined lifecycle
  transitions;
- planning quality is measured partly by avoided rework, conflict, duplication, context
  churn, and agent spend—not by task or commit volume alone;
- teams capture delivery surprises so later human and agent trajectories become shorter.

The primary outcome, confirmed by the operator on 26 September 2026, is consistent
delivery of value at a sustainable pace, with deterministic quality gates, independent
review and coherent requirements, architecture and observed acceptance. This applies
to an individual and to a team. Commercial viability, marketing, professional reputation
and community benefit are optional project objectives. Their absence does not lower
core delivery maturity. Measure them only where the project has chosen them.

## Product principles

1. **Intent is scarce.** High-quality requirements and acceptance decisions are
   non-delegable Product Owner work, even when an agent drafts them.
2. **Planning is execution leverage.** Ambiguity removed by a capable planner reduces
   worker churn, context use, and total cost.
3. **One decision, one owner, one record.** Parallel planners may refine independent
   branches of a task tree; they may not decide the same cross-cutting question twice.
4. **State is durable and derived.** GitHub tracks work state; repository documents track
   intent, decisions, operating truth, and release history.
5. **Review is cheaper than rework.** Independent, decorrelated review lenses are part of
   the plan and budget, not an optional final flourish.
6. **Learning closes the loop.** Scope changes, surprises, and failed assumptions update
   the durable plan before more work is dispatched.

## Current focus

Make the existing delivery tools usable from project, user and plugin installations.
The bootstrap already creates the planning seed; the next improvement is a reliable
adoption journey and a clear account of what users must configure. See
[adoption acceptance](../requirements/ADOPTION-DELIVERY.md) and the [roadmap](ROADMAP.md).
Demonstrate value through a bounded adoption trial before claiming less rework or lower
cost. Broader traceability automation remains proposed, not an installed capability.
