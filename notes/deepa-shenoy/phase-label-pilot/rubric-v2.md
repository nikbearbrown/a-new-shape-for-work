# Phase rubric for O*NET detailed work activities

**Version:** v2, frozen December 29, 2026, before any audit sample is drawn. Both audit reviewers use this version unchanged.

**Changes from v1** (frozen December 17, 2026, used in the 100-item pilot): rule 2 is rewritten, rule 9 on repair is new, and rules 6 and 10 are added or clarified. Each change comes from the 15 pilot disagreements and how they were settled; the item numbers are in brackets. The six phases and the uncertainty scale are unchanged. See `CHANGES-v1-to-v2.md` for the full comparison.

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
| **Sustain** | Keep something running, safe or in good condition over time. | Continued operation: monitoring, maintenance, upkeep, security |
| **Coordinate** | Work with or through other people to align, direct or support their work. | Shared understanding or direction: communicating with colleagues, supervising, staffing, training staff |

## Decision rules for hard cases

1. **Purpose over verb.** "Review" can be Check (reviewing work against a standard) or Understand (reviewing materials to learn what is needed). Decide from the object and purpose, not the verb.

2. **Analysis, research and appraisal: work product or preparation.** *(rewritten in v2)*
   - Label it **Produce** only when the activity's wording, or its `context_iwa`, says the result goes to someone else as a work output: a report, forecast, map, model, recommendation or advice that a client, manager or the public receives.
   - Otherwise label it **Understand**: the result is information the worker uses for their own next step. Do not assume a report or other deliverable that the wording does not mention.
   - When you choose Understand only because no recipient is stated, set `alternative_phase` to Produce and `uncertainty` to medium.
   - Examples: "Analyze consumer trends" → Understand [19, 99]. "Research impacts of environmental conservation initiatives" → Understand [37]. "Prepare financial reports for management" → Produce (a deliverable is named).

3. **Documenting and record-keeping.** Writing records that are themselves the deliverable is **Produce**. Keeping records to track the state of ongoing operations is **Sustain**. Recording information to report compliance is **Check**.

4. **Advising, teaching and helping.** When advice, teaching or care for a client, patient, student or customer is the service the job provides, label it **Produce**. When it is directed at colleagues or staff to align their work, label it **Coordinate**.

5. **Communicating.** Communication whose purpose is to align or direct work among colleagues is **Coordinate**. Communication with clients to learn their needs is **Understand**. Communication that is itself the service (for example, presenting, performing or selling) is **Produce**.

6. **Measuring, monitoring, inspecting and evaluating.** *(clarified in v2)*
   - **Check** needs a standard or a judgment of whether something is good enough. The wording shows it with phrases such as "to ensure," "for compliance," "for defects," "properly," or by asking for an evaluation of fitness or usefulness [30, 63].
   - Measuring without a stated standard is **Understand**: the worker is finding out a fact [1].
   - Ongoing watching to keep a system or operation running is **Sustain**.
   - Finding out what effect something has (an impact, a trend) is **Understand**, not Check [81].

7. **Operating equipment.** If operating the equipment is how the job's output is made or delivered, label it **Produce**. If the equipment's named purpose is upkeep (for example, grounds maintenance equipment), label it **Sustain** and give Produce as `alternative_phase` [35].

8. **When two purposes are equally strong**, choose the phase of the activity's final result, record the other as `alternative_phase`, and set `uncertainty` to `high`.

9. **Repair: Sustain or Produce.** *(new in v2)*
   - Repairing the item that the customer or the job exists to serve, so the repaired item is what the worker hands back (furniture, clothing, a customer's vehicle or device), is **Produce** [9, 53].
   - Repairing or maintaining the tools, equipment, buildings or systems that the work depends on, to keep them running, is **Sustain**.
   - If the wording does not say whose item it is or why it is being worked on, do not assume a repair purpose: label the activity by what it plainly does [74], set `uncertainty` to high, and give the other phase as `alternative_phase`.

10. **Do not add a purpose the wording does not state.** *(new in v2)* Use the `context_iwa` to understand unclear words, but do not assume a later step (a report, a repair, a compliance test) unless the activity or its `context_iwa` names it. Preparing or collecting material that is then handed to others is **Produce** [23, 33]. Keeping one's own knowledge current by reading or study is **Understand**, not Sustain [7]. Creating an artistic or creative design that is itself the work's output is **Produce**; a design that specifies how later work will be done is **Plan** [77].

## Uncertainty scale

- **low**: the phase is clear from the wording.
- **medium**: one rule above was needed to decide.
- **high**: two phases are about equally plausible, or the wording is too general to tell.

## What to write in `reason`

One short sentence naming the purpose you identified and, if used, the rule number. Example: "No report or recipient is named, so the result informs the worker's next step (rule 2)."
