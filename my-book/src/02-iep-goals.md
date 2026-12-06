# Module 2: Using Fictional Data to Brainstorm Educational Goals and Targets

## Learning targets

- Prepare a concise, de-identified learner snapshot.
- Ask an LLM to brainstorm candidate individualized educational goals, service outcomes, or observable targets relevant to the selected case and professional role.
- Evaluate whether the goal is observable, measurable, individualized, and connected to baseline data.

## Choose the appropriate kind of target

If your role contributes to IEP goal development, use this module to brainstorm options for qualified educator and team review. If your role does not write IEP goals, use the same process to clarify a measurable educational question, service outcome, or observation target within your scope. Do not draft clinical goals, assessment conclusions, or IEP language outside your role or authority. The digital-access example below is one worked example, not a required case.

> [!IMPORTANT]
> **Stay within your role.** The model can brainstorm options, but only qualified professionals and the IEP team decide goals, services, and placement. If goal writing is outside your role, use this module to define an observation target or a list of questions for the authorized team.


Examples of other role-relevant targets include:

- **Deaf and hard-of-hearing education:** define observable access and participation indicators during classroom discussion, while recording the communication supports and conditions.
- **School psychology:** define a neutral, observable classroom outcome and specify multi-setting data needed to investigate competing hypotheses.
- **Speech-language pathology:** define a functional communication opportunity and record mode, function, partner support, and prompt conditions.
- **Mathematics reasoning:** distinguish problem representation, strategy selection, computation, and checking in a multi-step task.
- **Reading:** identify the specific construct being measured, such as decoding, accuracy, fluency, vocabulary, or comprehension.

## Step 1: Prepare a safe learner snapshot

Use a synthetic profile for practice. Do not paste a full IEP or evaluation. Include only details needed to understand the skill:

| Field | Example |
|---|---|
| Learner label | Learner A |
| Instructional or service area | Assistive technology or another case-relevant area |
| Target context | Accessing a digital classroom handout |
| Current skill | Opens the file with verbal cue; cannot independently locate zoom controls |
| Baseline | 4 independent successes in 10 opportunities across 3 sessions |
| Prompting | Verbal cue in 6/10 opportunities |
| Conditions | School Chromebook, built-in magnification, uncluttered practice document |
| Strengths/interests | Prefers keyboard shortcuts; recognizes familiar icons |
| Barriers to check | Device settings vary by classroom; task familiarity |

Avoid unnecessary disability labels and unique personal details. For an actual student, use only a district-approved system and minimum necessary information.

> [!CAUTION]
> **Use a synthetic profile for practice.** Do not paste a full IEP, an evaluation report, or any information that could identify a real learner into an AI tool unless your district has approved that exact tool and workflow.


## Step 2: Ask for goal options, not a final IEP

Copy and adapt this prompt:

> Act as a careful special education planning assistant supporting a qualified educator or service provider. My professional role and scope are: [state role]. Use only the learner information below and keep suggestions within that role. Do not infer disability impact, eligibility, services, placement, minutes, or family preferences.
>
> **Task:** Brainstorm three alternative measurable annual goal statements in the stated educational or related-service area. Then suggest up to two short-term objectives or benchmarks for each option, if appropriate for this learner and required by the learner's IEP context.
>
> **Learner information:** [Paste fictional or district-approved de-identified snapshot.]
>
> **Measurement rule for this training exercise:** The requested practice criterion is greater than 90% correct on at least three distinct data-collection sessions. Treat this as a requested draft criterion, not a universal standard. If it does not fit the skill, explain why and propose a more valid measure without silently changing it.
>
> **For each option, include:** skill/behavior, conditions, performance criterion, measurement method, prompt/independence definition, and generalization context. Keep baseline separate from the proposed goal criterion.
>
> **Do not:** choose the goal, invent baseline data, claim legal compliance, add services or accommodations, or assume the student uses a particular access method unless stated.
>
> **Output:** A table with three candidate goals, followed by a short list of missing information the IEP team should consider. Stop there.

> [!WARNING]
> **The 90% criterion is a training convention.** The prompt asks the model to treat it as a requested draft criterion and to say so if it does not fit the skill. Check whether the model silently changed the criterion or invented baseline data.


## Step 3: Ask targeted follow-up questions

The model should help identify what is not yet known. Ask one question at a time:

- “What operational definition would make ‘independently accesses’ observable?”
- “What counts as an opportunity, and how will staff record prompted versus independent responses?”
- “Does the skill need to occur across more than one device, person, or setting?”
- “What evidence supports the proposed criterion for this learner?”

Do not ask the model to fill gaps by guessing. Return to observation, assessment, student input, and team discussion.

> [!TIP]
> **Brainstorming is where variation helps.** If you run this prompt more than once, you will likely get different goal options each time. For brainstorming that is useful, because you collect more candidate ideas. It becomes a problem only when you treat any one output as the answer. [Module 7](09-ai-literacy-foundations.md#experiment-71-same-question-new-chat-different-answer) explains why the outputs differ.


## Step 4: Check the goal

A useful draft makes clear:

- **Who** performs the skill (the learner).
- **What** observable action is performed.
- **Under what conditions** the skill is measured.
- **How well** the learner is expected to perform.
- **How** performance is measured.
- **When/how often** progress is reported, consistent with the IEP.

IDEA requires measurable annual goals and a statement of how progress toward goals will be measured and when periodic progress reports will be provided. See [34 CFR § 300.320](https://sites.ed.gov/idea/regs/b/d/300.320). This course does not provide legal advice; follow state and district requirements.

> [!NOTE]
> **Check the source yourself.** Confirm the current regulation text and any additional state or district requirements directly, rather than relying on an AI summary of the law. [Module 9](11-critical-evaluation-lab.md) practices this check.


## Example goal draft (synthetic vision/access example)

“Given a digital classroom handout on the district-approved device with the learner's documented access settings enabled, Learner A will independently locate and use the magnification control to set a readable view in at least 10 of 11 scored opportunities (greater than 90%) across three consecutive, separate instructional sessions, as measured by a task-analysis checklist.”

This example is not a recommended goal for every student. The team must decide whether 10/11 opportunities, three sessions, and the stated conditions represent meaningful performance. Define “independently,” specify whether setup assistance is allowed, and consider performance with unfamiliar documents and in other classrooms.

## Important measurement distinction

Report both accuracy and assistance. A learner may complete a task accurately with verbal cues, modeling, or physical guidance. Those data are valuable, but they should not be recorded as independent performance. Define prompt levels before collecting data.

> [!WARNING]
> **Prompted is not independent.** If the model reports a single combined accuracy figure, ask it to separate independent and prompted performance, and do not record prompted responses as independent.


## Quality check

- Does the goal address a documented educational need?
- Is the behavior observable and teachable?
- Are baseline and target criterion distinct?
- Are conditions and access supports clear?
- Is prompt level measured?
- Is the measure valid for the skill?
- Has the IEP team, not the LLM, made the decision?

## Practice assignment

Choose the synthetic snapshot in this module or the role-relevant case you selected from the [unified Buendía-family case collection](multidisciplinary-case-studies.md). Generate up to three role-appropriate goal or outcome options. If IEP goal writing is outside your role, produce an observation target or questions for the authorized team instead. Highlight every phrase that needs a team decision. Revise one option without allowing the model to invent facts.

> [!TIP]
> **Keep your highlights.** The list of phrases that need a team decision is useful evidence. Save it with the option you revised and a note about what you changed and why.


