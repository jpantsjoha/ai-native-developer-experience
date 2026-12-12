# About DevEx Charter

What happens when writing code stops being the hard part?

That is the question that led me to build this repository. I did not start out trying to
write a grand framework. I built DevEx Charter out of necessity, across my own weekend
projects (including [C4X](https://jpantsjoha.com/apps)) and real delivery work, because I
wanted a repeatable way to get consistent value outcomes from AI agents without losing my
mind or my engineering standards.

The model is no longer the hard part.

## PDLC over SDLC

Here is my take, and it sits behind everything in this harness: the Software Development
Lifecycle (SDLC) is being commoditised right in front of us. Planning tasks, writing
implementation code, wiring tests, running first-pass reviews — coding agents already do
that at a pace no human team could match two years ago.

Working code is becoming a commodity.

So where does the real work go? Straight up into the **Product Development Lifecycle
(PDLC)**: user journeys, user experience, sharp requirements, user-centric design, and
whether the thing you built actually moved a business value outcome for a real person.

Shipping is a step. Adoption is the score.

You see, that is what DevEx Charter is really trying to do. It treats the SDLC mechanics
— specs before code, risk tiers, isolated lanes, deterministic checks, independent review,
release readiness — as a reliable, repeatable engine you can standardise and get out of
the way, so you and your team can spend your brains on the PDLC. I wrote that argument up
in full in
[The Code Is the Easy Part. RIP SDLC. Long Live PDLC.](https://jpantsjoha.com/blog/the-code-is-the-easy-part-rip-sdlc)
and unpacked the harness side of it in
[The Harness Is the Moat](https://jpantsjoha.com/blog/the-harness-is-the-moat).

## The management problem

Plenty of teams install a coding agent, see fast pull requests in week one, and then hit a
wall in week four. Context fragments. Half-baked asks slip into sprints. Nobody is quite
sure what was decided, what is actually proven, or who owns the outcome.

That is not a model failure. It is a human alignment and management failure.

Who owns the outcome? Who decides when scope drifts off the target architecture? Who
proves the change worked for a user rather than just passing a local test suite?

I dug into this in
[Your AI Agents Have a Management Problem. It Just Might Be, You.](https://jpantsjoha.substack.com/p/your-ai-agents-have-a-management).
When you move from typing every line yourself to directing agents, your habits matter more
than your prompts. Micromanage every diff and you bottleneck the team; fire-and-forget
with vague intent and agents will build the wrong thing at breakneck speed. DevEx Charter
is the practical operating model for the middle ground: clear intent, explicit human
authority, a shared target solution architecture, and deterministic checks that prove the
work.

Scaling agents is one thing. Scaling the humans working with them is quite another.

## Where it has been tested

I want to be honest about where this harness has been proven and where it has not.

- **Solo and weekend projects:** this is where it started and where I battle-test new
  ideas first — one owner holding every seat, pushing whole milestones from vision to
  release.
- **Google Developer Expert (GDE) community:** I have been validating and stress-testing
  these patterns with peers across the GDE community, mostly individuals and small groups
  comparing notes on what actually holds up in practice.
- **Team delivery (up to about a dozen people):** I have adopted and trialled this harness
  on two different team projects, up to roughly a dozen people. At that size, the shared
  context and the Target Solution Architecture (TSA) stay compact, coherent, and owned by
  the team delivering the product.

What about beyond a dozen people, or across a multi-product programme? I have not
personally trialled it larger than that, and I am not going to pretend otherwise. My read
is that once you stretch beyond a single product and a single business-value artefact, the
shared context grows too big to keep coherent under one roof. If you have multiple
sub-products or offshoots, I reckon you are better off replicating a separate harness and
TSA per product team (each owning its own value outcome) rather than forcing one giant
shared harness across everything — unless you deliberately want to battle-test scaling it
further and tell me what broke.

## Opinionated, not rigid

Fair enough: every team has its own rhythm. You might run Scrum with two-week sprints and
daily stand-ups, or Kanban, or shape-up cycles. You might track work in GitHub Issues,
Jira or Linear, and keep your architecture docs in this repository, a separate docs repo,
Confluence or Notion.

Keep your rituals. Tweak the harness to fit your ways of work.

DevEx Charter is my definitive, opinionated take on how to see software delivery through
with AI agents, not a straitjacket. What I will not compromise on are the fundamentals
underneath: clear accountability, named human ownership, an honest definition of done,
shared context across the team, and good engineering discipline. Bolting fast AI code
generation onto fuzzy ownership and missing checks does not make a team agile; it just
generates rework faster.

Start small. Get one repo initialised, codify where your source of truth lives, and grow
adoption incrementally across the team as everyone builds trust in the same shared
context.

## Read more and weigh in

If you want the wider narrative behind this harness, it all connects across my site,
Substack and book:

- **Website:** [jpantsjoha.com](https://jpantsjoha.com)
- **Substack:** [jpantsjoha.substack.com](https://jpantsjoha.substack.com)
  - [Ambition Is All You Need](https://jpantsjoha.substack.com/p/ambition-is-all-you-need)
    — human alignment, the harness analogy, and business engineering
  - [Trust at Breakneck Speed Running AI Agents](https://jpantsjoha.substack.com/p/trust-at-breakneck-speed-running)
    — operational evidence, AgentOps and Business EvalOps
  - [How Do We Measure AI Spend vs Value?](https://jpantsjoha.substack.com/p/how-do-we-measure-ai-spend-vs-value)
    — value over activity, and protecting a creativity budget
  - [Your AI Agents Have a Management Problem. It Just Might Be, You.](https://jpantsjoha.substack.com/p/your-ai-agents-have-a-management)
    — the four management styles and moving from copilot to AI pods
- **Blog essays:**
  - [The Harness Is the Moat](https://jpantsjoha.com/blog/the-harness-is-the-moat)
  - [The Code Is the Easy Part. RIP SDLC. Long Live PDLC.](https://jpantsjoha.com/blog/the-code-is-the-easy-part-rip-sdlc)
- **Book:** [*Building the Agentic Enterprise on Google Cloud*](https://jpantsjoha.com/book)
  (Packt, 2026)

Build on clear intent. Prove the work with checks. Focus your energy on the product, not
the boilerplate.

If you try DevEx Charter — solo or with your team — what held up, and what needed
tweaking for your ways of work? I genuinely welcome the feedback. Connect with me on
[LinkedIn](https://www.linkedin.com/in/johas), follow and leave comments on
[Substack](https://jpantsjoha.substack.com), or open an issue here on GitHub.

Best of success,
JP
