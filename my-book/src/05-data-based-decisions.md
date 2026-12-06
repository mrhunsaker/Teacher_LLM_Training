# Module 5: Interpreting Progress, Growth, and Possible Plateaus

## Learning targets

- Describe a data pattern accurately without overclaiming.
- Distinguish limited data, variable performance, slow progress, and a possible plateau.
- Use an LLM to organize questions while retaining professional judgment.

![A seven-step flow from raw session data to a team decision, with an optional step where a model describes numbers you have already verified. A full text description follows.](images/data-to-decision.png)

*Figure 5.1. From session data to a team decision.*

**Text description of Figure 5.1.** Seven boxes are arranged in two rows, with arrows running left to right. An arrow leads from the end of the top row down and back to the start of the bottom row. An optional dashed box sits above step 3.

**Top row:**

1. **Raw session data:** valid opportunities, independent and prompted counts, and conditions for each session.
2. **Verify the arithmetic** (spreadsheet): calculate percentages in the spreadsheet and check every number.
3. **Describe the pattern:** level, trend, variability, data density, independence, and generalization.
4. **Check the context:** was the same definition used, were the same supports available, was instruction delivered as planned, and are prompt levels changing?

**Bottom row:**

5. **Choose a cautious label:** growth, variable performance, insufficient evidence, or possible plateau, using tentative language.
6. **List questions and next data:** what would you ask the student, and what would you observe or collect next?
7. **Team decision:** the responsible professional and the team decide, and record the decision and the review date.

**Optional step above step 3:** a dashed box reads "Optional: model describes verified numbers." A dashed arrow labeled "check every number" leads from it to step 3.

## Read the graph in context

Review these features:

- **Level:** Typical performance and current range.
- **Trend:** Direction and rate of change over time.
- **Variability:** How much performance changes from session to session.
- **Data density:** Number and spacing of valid sessions.
- **Independence:** Whether performance is unprompted or supported.
- **Generalization:** Whether the skill appears with different people, materials, routines, or environments.
- **Maintenance:** Whether performance persists after time or reduced teaching.
- **Fidelity and access:** Whether instruction and required access supports were consistently available.

A single low score is not a plateau. Three identical points do not automatically establish a plateau. A flat trend may reflect insufficient opportunities, inconsistent access, changing task difficulty, absence, measurement error, or instruction that was not delivered as planned.

> [!IMPORTANT]
> **Describe the pattern; do not explain it.** Words such as "plateau," "regression," or "mastery" imply a cause or a conclusion. Until you have checked comparability, prompt levels, and context, use descriptive language such as "has remained at 60% for the last three sessions."


## A cautious plateau review

Before using the word “plateau,” ask:

1. Are there enough recent, valid, comparable data points to identify a trend?
2. Was the same operational definition used?
3. Were opportunities and access supports consistent?
4. Was instruction delivered as planned and at an adequate frequency?
5. Are prompt levels changing even when accuracy is stable?
6. Is the skill too easy, too difficult, or measured in a way that misses meaningful progress?
7. Does the learner demonstrate the skill in another context?
8. Have student voice, fatigue, sensory access, motivation, and environmental barriers been considered?

Use district or team procedures to define the review window. This course does not impose a universal number of sessions for declaring a plateau.

## Safe LLM analysis prompt

> You are a data-description assistant for a special education professional. Analyze only the synthetic, de-identified session data below.
>
> **Goal and measurement definition:** [Paste exact goal and operational definition.]
>
> **Data:** [Paste date/session, opportunities, independent correct, prompted correct, setting, and relevant access notes.]
>
> **Task:** Describe the observed level, direction of trend, variability, and any differences between independent and prompted performance. Identify data limitations and plausible questions for the instructional team. State whether the pattern is consistent with growth, variable performance, insufficient evidence, or a possible plateau; use cautious language and explain the evidence.
>
> **Boundaries:** Do not diagnose, determine eligibility, change an IEP or service plan, recommend service minutes, infer causes, or invent missing data. Do not treat correlation as cause. If data are insufficient, say so. Do not declare mastery solely because a percentage threshold was reached.
>
> **Output:** 1) factual summary, 2) limitations, 3) questions to investigate, 4) possible next data to collect. Stop.

> [!WARNING]
> **Do not rely on the model's arithmetic.** Calculate the percentages yourself, or in the [Module 4](04-excel-monitoring.md) workbook, before you ask for a description. Check every number in the response against your own. An LLM can describe a pattern fluently and still miscalculate a percentage or misstate a trend.


## Example interpretation

Synthetic data show independent accuracy of 40%, 50%, 50%, 60%, 60%, and 60% over six comparable sessions. A careful description is: “Performance increased from 40% to 60% and has remained at 60% for the last three sessions. The small number of observations and absence of cross-setting data limit conclusions. This pattern may reflect slowing progress, but does not establish a plateau. Review instructional fidelity, prompt use, task difficulty, and performance with classroom materials before changing instruction.”

> [!TIP]
> **Notice the careful wording.** The example says what the numbers show, says what the data cannot establish, and names what to check next. Use it as a model for your own descriptions and as a standard for judging an AI response.


## Decision record

| Date reviewed | Evidence reviewed | Data limitations | Student/context factors | Team question | Next step and review date |
|---|---|---|---|---|---|
| | | | | | |

## Quality check

- Did you separate facts from interpretations?
- Did you describe prompt levels and conditions?
- Did you account for data quantity and quality?
- Did you avoid claiming that AI identified the cause?
- Is the next step a question or action for the team to verify?

## Practice assignment

Use the synthetic example above. Ask an LLM to describe the pattern, then compare its response to your own. Mark any unsupported causal claims, overconfident plateau statements, or invented context.

> [!NOTE]
> **Try it more than once.** Ask the same question in a new chat and compare the two descriptions. If the label (growth, variable performance, insufficient evidence, or possible plateau) changes between runs, that tells you how much weight any single response deserves. [Experiment 7.1](09-ai-literacy-foundations.md#experiment-71-same-question-new-chat-different-answer) is built around exactly this comparison.


