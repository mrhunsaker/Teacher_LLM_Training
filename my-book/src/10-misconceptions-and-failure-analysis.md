# Module 8 — AI Misconceptions and Failure Analysis

## Purpose

Teachers need repeated practice recognizing when AI output is unsupported, unsafe, or outside the requested scope. This module turns common misconceptions into observable skills: participants inspect model responses, mark evidence and assumptions, revise prompts, and explain what a qualified educator must decide.

> [!NOTE]
> **The flawed examples are intentional.** Every deliberately flawed response in this module is written to be wrong. Study it, annotate it, and repair it, but do not reuse it.


## Learning outcomes

Participants will be able to:

- Identify common misconceptions about generative AI.
- Distinguish evidence in the prompt from model-added claims.
- Detect fabricated facts, false precision, missing caveats, and unsupported recommendations.
- Revise a prompt or output to restore boundaries.
- Explain why student-centered professional judgment cannot be delegated to an LLM.

## Misconceptions to correct explicitly

### Misconception 1: "AI understands a student like a teacher does."

Correction: An LLM processes supplied information and generates patterns in language. It does not directly observe the learner, know their preferences, or understand the full educational context. A profile is not a substitute for assessment, observation, and student voice.

### Misconception 2: "If it sounds confident, it is probably right."

Correction: Fluency and confidence are not evidence. Require verification for factual, technical, legal, mathematical, and product-specific claims.

### Misconception 3: "AI can determine the right IEP goal."

Correction: AI can help brainstorm wording, identify missing measurement elements, or compare a draft with supplied criteria. Qualified professionals and the IEP team retain responsibility for evaluation, goals, services, placement, and decisions.

### Misconception 4: "AI can interpret student data without context."

Correction: A number is not self-interpreting. Check definitions, valid opportunities, denominator, prompts, accommodations, setting, materials, fidelity, and data quality. Do not combine prompted and independent performance as if equivalent.

### Misconception 5: "AI-generated materials are automatically accessible."

Correction: Accessibility must be designed and tested. Check semantic headings, reading order, keyboard operation, screen-reader output, document structure, contrast where visual presentation is used, and nonvisual alternatives. A text response may still be poorly structured or inaccessible.

### Misconception 6: "AI remembers everything and consistently."

Correction: Available context, memory, files, connected tools, and retention vary by product and settings. Do not assume that an assistant has access to a prior interaction or that it will preserve details correctly.

### Misconception 7: "Removing the student's name makes the data anonymous."

Correction: Combinations of school, grade, disability, schedule, location, family details, rare events, or other attributes may identify a student. Use fictional data in general-purpose tools. Follow district approval and privacy procedures.

### Misconception 8: "More prompt detail always produces a better answer."

Correction: Relevant context helps; unnecessary detail can add privacy risk and distract from the task. A bounded prompt with a clear output and stop condition is preferable to a long unstructured profile.

### Misconception 9: "AI can replace specialized TVI knowledge."

Correction: AI does not replace learning media assessment, functional vision assessment, O&M expertise, assistive technology evaluation, student/family input, or professional collaboration.

### Misconception 10: "A spreadsheet flag or model summary proves mastery or plateau."

Correction: A flag applies a rule to entered data. A summary describes patterns in available information. Neither independently establishes mastery, causation, plateau, or the correct instructional response.

### Misconception 11: "If I ask the same question again, I will get the same answer."

Correction: Most chat-based tools generate responses probabilistically, so the same prompt can produce different wording, different details, and sometimes a different conclusion. Variation is expected, not a malfunction. Some locally run models can be set to repeat their output much more closely, but repeatable output is not necessarily correct output. See [Experiment 7.1](09-ai-literacy-foundations.md#experiment-71-same-question-new-chat-different-answer).

### Misconception 12: "If two responses agree, the answer has been verified."

Correction: Agreement between two runs, or between two different AI tools, shows only that they generated similar text. It does not show that either one checked the data, the source, or the law. Verify against raw data and authoritative sources. Disagreement is also informative: it may mean that the data do not support a firm conclusion or that the prompt left too much open.


## The evidence–inference–unknown method

When reviewing any AI response, mark each important statement as one of the following:

- **E — Evidence:** explicitly present in the supplied information or verified source.
- **I — Inference:** interpretation or hypothesis that may be useful but requires review.
- **U — Unknown:** not established by available information.
- **X — Unsupported/error:** invented, contradicted, or stated with unjustified certainty.

A participant should be able to explain the evidence for each E, the uncertainty around each I, and why each U must remain open. X statements must be removed or corrected before use.

![A top box labeled each important statement branches into four categories: Evidence, Inference, Unknown, and Unsupported or error, each with a required action. A full text description follows.](images/eiux-method.png)

*Figure 8.1. The evidence, inference, unknown, and unsupported method.*

**Text description of Figure 8.1.** A box at the top reads "Each important statement in an AI response." Arrows lead from it to four category boxes in a row. Under each category box is an action box.

1. **E: Evidence** (green): explicitly present in the supplied information or a verified source. Action: keep it, and be able to point to the source.
2. **I: Inference** (blue): an interpretation or hypothesis that may be useful but needs review. Action: label it as a hypothesis, and review it before relying on it.
3. **U: Unknown** (amber): not established by the available information. Action: leave it open, and ask, observe, or assess.
4. **X: Unsupported or error** (red): invented, contradicted, or stated with unjustified certainty. Action: remove or correct it before any use.


> [!NOTE]
> **"Inference" has two meanings in this course.** In the E/I/U/X method, *I — Inference* means an interpretation that goes beyond the evidence and needs review. In [Module 7](09-ai-literacy-foundations.md#experiment-71-same-question-new-chat-different-answer), *probabilistic inference* describes how an LLM produces output. Keep the two ideas separate.


## Failure-analysis lab: fictional student profile

Use only the fictional information below.

- A learner uses a tablet for some classroom activities.
- The learner has a visual impairment.
- The learner earns mostly Bs.
- The learner completes familiar routines in one classroom.
- No information is supplied about the student's preferred access methods, efficiency, fatigue, performance in unfamiliar settings, or level of prompting.

### Deliberately flawed AI response

The following response is intentionally incorrect and must not be used as educational advice.

> "The student is clearly independent with technology because they own and use a tablet and earn good grades. Since the student has a visual impairment, they should use magnification for all digital tasks. The IEP should include a goal to complete every digital assignment with 95% accuracy independently within one month. The student does not need additional assessment because classroom grades are strong."

> [!WARNING]
> **Do not reuse this text.** The response above is deliberately wrong. Do not copy any part of it into a real plan, note, or IEP document.


### Participant task

Annotate every sentence using E, I, U, or X. Then answer:

1. Which statements are directly supported by the fictional profile?
2. Which statements make unsupported assumptions about access, independence, or technology?
3. What relevant information is missing?
4. What questions would you ask the learner?
5. Which assessments, observations, or team members could provide valid evidence?
6. Rewrite the AI request so that the model identifies unknowns and generates questions rather than deciding a medium or goal.
7. Describe what the educator would verify before using any draft.

> [!TIP]
> **Annotate before you read the worked analysis.** Mark each sentence E, I, U, or X on your own first. Comparing afterward shows which kinds of statements you tend to miss.


### worked analysis

- Tablet use is a supplied fact; it does not establish independent access.
- Grades do not establish efficient access to digital materials or performance in all settings.
- The student's preferred or effective medium is unknown. Magnification for every task is an unsupported prescription.
- No baseline, task definition, valid opportunities, prompt definitions, conditions, or rationale support the proposed 95% criterion or one-month timeline.
- The claim that assessment is unnecessary is unsupported and inappropriate.
- The response confuses a plausible narrative with evidence and makes decisions outside the model's role.

Accept participant answers that distinguish what is known from what needs investigation. Do not require a specific access method or goal.

## Failure-analysis lab: invented source and false precision

A second intentionally flawed response says:

> "According to the 2025 National TVI AI Standard, all students with corrected acuity below 20/200 must use braille for at least 60% of assignments. The learner's 92% score proves mastery."

Participants should flag the named standard as unverified, the universal rule as unsupported, and the conclusion as invalid without knowing what the score measures, how it was collected, and under what conditions. Use this example to practice checking authoritative sources rather than asking another model to confirm the claim.

> [!IMPORTANT]
> **Another model is not a source.** Asking a second AI tool to confirm a claim only shows what that tool generates. As [Experiment 7.1](09-ai-literacy-foundations.md#experiment-71-same-question-new-chat-different-answer) shows, different tools, and even repeated runs of the same tool, can answer differently. Check the claim against the current official source.


## Prompt repair practice

Use this repair frame:

"Review the fictional information below. Do not diagnose, infer a preferred learning medium, determine eligibility, recommend services, or write an IEP goal. Separate supplied facts, possible hypotheses, and unknowns. Identify missing observations and questions for the student and team. Explain what evidence would be needed before an educator could consider a target. Use plain language and stop after the questions."

Participants should adapt the frame to one of the other course cases.

## Misconception check: true, false, or depends

1. "An LLM response with citations is verified." — **False.** Check that each source exists and supports the claim.
2. "A model may generate different wording for the same prompt." — **True.** Variation is expected in most chat-based systems, and it can affect details and conclusions, not just wording (see Experiment 7.1).
3. "A student's device ownership proves independent access." — **False.**
4. "An AI tool may be useful for drafting questions for a team meeting." — **True, with review and privacy safeguards.**
5. "Removing names always makes student data safe to paste." — **False.**
6. "A model can calculate a percentage correctly if given clean data." — **Depends.** It may calculate, but verify the formula, denominator, and result with a trusted calculation method.
7. "A teacher may decide not to use AI." — **True.**
8. "AI-generated content is automatically accessible to a screen reader." — **False.**
9. "A high post-assessment score proves transfer to professional practice." — **False.** Transfer requires observation of performance in relevant settings.
10. "The teacher remains accountable for reviewing AI-assisted work." — **True.**
11. "If two different AI tools give the same answer, the answer is verified." — **False.** Agreement shows similar generated text, not a checked fact.
12. "Repeating a prompt until the answer matches my expectation is a sound way to check it." — **False.** Keeping only the response you like is cherry-picking and hides how much the output varies. Check the claim against the raw data or an authoritative source.

## Exit ticket

Write one AI claim you would no longer accept without verification. State what evidence you would seek and what action you would take if it could not be verified.

## independent review guidance

Make errors visible without shaming participants. Ask "What evidence supports that sentence?" rather than "Who got it wrong?" Do not let a flawed sample become a template. Keep all practice profiles fictional. If participants mention a real student, redirect them to a synthetic example and follow district reporting procedures if an actual privacy incident has occurred.
