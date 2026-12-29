# Phase rubric for O*NET detailed work activities

**Version:** v1, frozen December 17, 2026. Both pilot reviewers use this version unchanged. If the pilot changes the rubric, save the change as v2 and use a fresh sample for the paper.

## The question to answer

For each activity, ask: **what is this activity for, in the work of the person doing it?** Label the activity by its main purpose, not by its verb alone.

Pick exactly one phase. If a second phase is also plausible, record it as `alternative_phase` and explain the choice in `reason`.

## The six phases

| Phase | The activity's main purpose | Typical result |
|---|---|---|
| **Understand** | Find out what is needed or what is going on, before deciding what to do. | Information the worker uses next: a need, a diagnosis, a fact, a requirement |
| **Plan** | Decide what will be done and how: design, schedule, specify, budget. | A plan, design, specification or decision about future work |
| **Produce** | Make or deliver the thing the job exists to provide. | The work output itself: a product, a service delivered, a document or analysis that someone else receives |
| **Check** | Judge whether something meets a standard. | A pass, fail or correction: inspection, testing, review, audit, compliance judgment |
| **Sustain** | Keep something running, safe or in good condition over time. | Continued operation: monitoring, maintenance, repair, security, upkeep |
| **Coordinate** | Work with or through other people to align, direct or support their work. | Shared understanding or direction: communicating with colleagues, supervising, staffing, training staff |

## Decision rules for hard cases

1. **Purpose over verb.** "Review" can be Check (reviewing work against a standard) or Understand (reviewing materials to learn what is needed). Decide from the object and purpose, not the verb.
2. **Analysis as the product versus analysis as preparation.** If the activity's result is delivered to someone else as the work output (a report, a forecast, a model, an analysis a client or manager receives), label it **Produce**. If the result mainly informs the worker's own next step, label it **Understand**. If the activity's wording doesn't say which, pick the more common reading across occupations that would plausibly do it, mark `uncertainty` as `high`, and give the other as `alternative_phase`.
3. **Documenting and record-keeping.** Writing records that are themselves the deliverable is **Produce**. Keeping records to track the state of ongoing operations is **Sustain**. Recording information to report compliance is **Check**.
4. **Advising, teaching and helping.** When advice, teaching or care for a client, patient, student or customer is the service the job provides, label it **Produce**. When it is directed at colleagues or staff to align their work, label it **Coordinate**.
5. **Communicating.** Communication whose purpose is to align or direct work among colleagues is **Coordinate**. Communication with clients to learn their needs is **Understand**. Communication that is itself the service (for example, presenting, performing or selling) is **Produce**.
6. **Monitoring versus checking.** Ongoing watching to keep a system running is **Sustain**. A one-time judgment against a standard is **Check**.
7. **Operating equipment.** If operating the equipment is how the job's output is made or delivered, label it **Produce**.
8. **When two purposes are equally strong**, choose the phase of the activity's final result, record the other as `alternative_phase`, and set `uncertainty` to `high`.

## Uncertainty scale

- **low**: the phase is clear from the wording.
- **medium**: one rule above was needed to decide.
- **high**: two phases are about equally plausible, or the wording is too general to tell.

## What to write in `reason`

One short sentence naming the purpose you identified and, if used, the rule number. Example: "Result is a forecast delivered to managers (rule 2)."
