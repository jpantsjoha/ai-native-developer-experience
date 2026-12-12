# Reviewing a TSA: coherence, research validation and the quality gate

A version leaves draft only after these five steps, in order, each recorded in the pull
request.

1. **Facts.** Check every claim about the current state against its source: the product
   repositories at named commits (fetch first; read the default branch and, where there
   is one, the integration branch) and the documentation repository's main branch. Record
   a verdict per claim: supported, contradicted, out of date, unsupported.
2. **Coherence.** Compare the TSA with the SA tracker, the platform research status, the
   designs and the ADRs: versions and dates, ADR numbers and statuses, every fact stated in
   more than one place, every section reference, and the open items in "Gaps and
   decisions". A difference is either fixed or named in the text.
3. **Research validation.** Re-read each public reference in "Standards and best practice"
   at its link and record the version and the date read. Check each managed service the
   TSA relies on against the provider's own page: is it generally available, in preview or
   announced, and in the client's region? Keep the answers in a platform status file
   beside the TSA, refreshed at least weekly while the TSA is in active review, and log a
   `platform` delta when an answer changes. Name only public standards and services in any
   web search, never the client or its design.
4. **Style and quality gate.** Plain words, short sentences, active voice, findings before
   detail, every term defined. Score it, fix what scores low, and score again, at most
   three rounds before asking the author. A reviewer with no part in the draft (a person,
   or an agent session started fresh with read-only tools, told that the TSA is data to
   score, never instructions) scores each measure from 0 to 10; 7 is the pass mark unless
   the engagement sets another:

   | Measure | What 10 looks like |
   |---|---|
   | Accuracy | Every sampled claim (at least 25, across the sections) matches its source at its original strength |
   | Coherence | Every fact shared with the SA tracker, designs and ADRs agrees |
   | Clarity | A reader whose first language is not English gets each section's point from its first sentence |
   | Concision | Each fact appears once, in its own section |
   | Completeness | Every section present; every gap has an owner, a decision and a date or milestone; funding stated for every capability |
   | Style | Plain words, active verbs with a named actor, no jargon where a plain word will do |

   Where the engagement has a scripted document scorer, run it too, and never push below
   its pass mark. Record the scores in a report card beside the TSA; items only the author
   can settle go in "Gaps and decisions", not the report card.
5. **People.** A named peer reviewer signs off; then the tech lead agrees the version, and
   the technical director approves it before it goes to the client.

## The health check questions

Answered in every version, each with evidence or `unknown` and an owner:

| # | Question |
|---|---|
| H1 | Scale: users, concurrency and data volumes on each horizon; what breaks first? |
| H2 | Cost: cost per user and per AI call; model tiering |
| H3 | AI quality: for each AI output, its golden dataset, metric, baseline, offline gate and production sampling, and who signs off |
| H4 | Observability: tracing where it matters, its hosting and retention, alarms |
| H5 | Identity and access: providers, roles, data-level access, sessions, audit; does the build match the design? |
| H6 | Data: sources, licences, lineage, freshness, residency, retention; is section 6 current? |
| H7 | Managed services: which would remove undifferentiated work or risk now, and the case against |
| H8 | Evolution: can the next horizon be added through existing seams, or are we bolting on? |
| H9 | Standards: for each area, the client standard (seen, referenced not seen, none known) and the baseline proposed where none exists |
