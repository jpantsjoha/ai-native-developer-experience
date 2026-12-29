# Build the right thing and build it right

The Software Factory is a way to run a change through Charter's existing roles and
local checks. The team runs these steps today. An integrated runner remains experimental.
No installation starts agents, changes release permissions or sends evidence to a model.

## C1. Who decides what matters?

![System context showing a product owner, Charter, source repository, release owner and running product](diagrams/delivery-c1.svg)

A learner returns to a saved exam. The product owner wants them to continue at
the right question. Count successful first returns among all eligible returning
learners with a saved session. Agree a baseline, target, observation window and
decision date. Treat a different learner's answers appearing as a reason to stop.

## C2. How does a change reach a release decision?

![Container view of the host, workspace, local checks and delivery records](diagrams/delivery-c2.svg)

| Step | Who acts | Evidence and decision |
| --- | --- | --- |
| Agree | Product owner and planning agent | Link the ticket to a user action and specify what must fail before the fix. |
| Build | Implementer | Reproduce the failure, fix it and record the candidate revision. |
| Verify | Project test runner | Check the saved question and reject cross-account access. Record commands, test counts, environment and revision. |
| Challenge | Independent reviewer | Inspect the diff and rerun the relevant tests. Return failures for repair. Refresh evidence when the revision changes. |
| Release | Authorised operator | Match the reviewed candidate to the release, verify the running version and retain a rollback route. |
| Decide | Product owner | Compare eligible returns in like windows. Record uncertainty and the next decision on the ticket. |

A green test covers the case it exercised. A release receipt identifies what shipped.
Only observations from the running product can tell the team how often learners resumed.

## C3. What does the local check enforce?

![Components of the offline delivery policy validator](diagrams/delivery-c3.svg)

Run `make planning` in this repository. To try the optional contract, copy the
[example policy](../.delivery.json) into a disposable copy of this checkout.
Remove the `denominator` key from its `outcome` object and run the command again.
The validator must reject the incomplete plan. Restore the field and rerun.
A policy without an outcome keeps its previous checks. The
[contract](../requirements/OUT-001.md) also permits an owner to explain an exemption.

The check validates structure offline. It does not run the project's tests, query
analytics, grant release authority or prove the target is sensible. Missing
observations and empty denominators leave the result unknown.

## What we measured

On 29 December 2026 we looked at two different tasks across four projects that
already used Charter practices. The numbers are descriptive. Neither experiment
measured a full delivery cycle.

| Task | Standard approach | With selected Charter guidance | Decision |
| --- | --- | --- | --- |
| Open five primary documents per project | 12 of 20 with default discovery | 18 of 20 using workflow paths | Offer path suggestions. Manual selection reached 19 of 20. |
| Check four claims per project against supplied changelogs | 16 of 16 correct in 36.624 s | 16 of 16 correct in 41.330 s with the release notes template | Keep the checklist optional for simple reviews. |

The first exercise used the same reader and predefined paths. No project lost
coverage and no suggested primary path was wrong. The second used one pair of
fresh AI reviews per project with balanced order, the same model within each pair
and independent checks of masked answers. Neither arm needed a retry. Timing
included process startup. The extra guidance used 732 more input and 222 more
output tokens. Staff time, cash cost and customer impact remain unknown.

The [roadmap](ROADMAP.md) keeps the team delivery trial and the proposed runner
trial separate. Teams can reproduce the method with their own records.

Edit the C4X sources for [context](diagrams/delivery-c1.c4x),
[containers](diagrams/delivery-c2.c4x) and [components](diagrams/delivery-c3.c4x).
Render each with `c4x render --animate=off --theme c4-model INPUT.c4x -o OUTPUT.svg`.
