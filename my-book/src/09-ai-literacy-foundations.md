# Module 7 — AI Literacy Foundations: What Generative AI Does and Does Not Do

## Purpose

This module gives educators a practical mental model of generative artificial intelligence (AI), especially large language models (LLMs). The goal is not to teach computer science. The goal is to help teachers predict common failure modes, choose appropriate tasks, and evaluate outputs before using them in professional work.

## Learning outcomes

By the end of this module, participants can:

- Explain in plain language what an LLM does when it generates a response.
- Distinguish an LLM from a search engine, a database, and a rules-based calculator.
- Explain why a fluent answer may still be incorrect, incomplete, biased, or fabricated.
- Identify how context, prompt design, model settings, and available tools affect outputs.
- Describe why model responses can vary across attempts.
- Distinguish a deterministic process (such as a spreadsheet formula) from a probabilistic one (such as an LLM generating text), and explain how that difference affects the way you use AI output.
- Explain at a basic level how settings such as temperature and seed affect how repeatable a model's output is, and why hosted chat tools and locally run models can differ.
- Run a controlled comparison of repeated and cross-tool responses, and document what stayed the same and what changed.
- Decide when an AI tool adds value and when not using it is the better choice.

> [!NOTE]
> **This module includes a hands-on experiment.** [Experiment 7.1](#experiment-71-same-question-new-chat-different-answer) takes about 45–60 minutes and requires two different chat-based AI tools, a word processor, and a spreadsheet. Plan to complete it in a single sitting so that the tools and settings stay consistent.


## A practical mental model

A large language model is a system trained on large collections of data to recognize patterns in language and generate likely continuations in response to input. It processes the prompt and available context and produces a sequence of tokens (small units of text or other data). The output can be useful because the model has learned many patterns and relationships. It is not proof that the model has checked the world, understood a learner as a person, or verified every statement.

A useful shorthand is:

- The prompt supplies a task and context.
- The model generates a response based on learned patterns and the context available to it.
- Additional tools, such as web search, file retrieval, or spreadsheet functions, may supply external information or calculations when enabled.
- The educator checks the result against authoritative sources, observations, policy, and professional knowledge.

Do not assume every chatbot response used live web search, read a file, remembered a previous conversation, or ran a calculation. Ask what sources or tools were actually used, and verify important claims independently.

> [!WARNING]
> **Ask what the tool actually did.** A chatbot can say that it "checked a source" or "ran a calculation" without having done either. Unless the tool visibly shows a search, a file read, or a calculation, treat the claim as unverified.


## LLMs, search engines, databases, and calculators

**LLM:** Generates language and other supported content from patterns and supplied context. It can summarize, draft, reorganize, brainstorm, and help inspect information. It can also invent plausible details.

**Search engine:** Retrieves and ranks indexed sources. Search results still require source evaluation; retrieval does not guarantee truth.

**Database:** Stores structured records. A database query returns records that match the query and access permissions; it does not independently interpret their educational meaning.

**Calculator or spreadsheet formula:** Executes specified mathematical operations. The result can still be wrong if the formula, input data, or interpretation is wrong.

Some AI products combine these capabilities. The interface may look like one assistant, but the underlying operations are different. Identify whether a task needs generation, retrieval, calculation, or a combination.

> [!TIP]
> **Ask "which operation is this?" before you open a tool.** Generation (drafting, brainstorming, reorganizing), retrieval (finding a current source), calculation, observation, and professional judgment each call for a different tool and a different way of verifying the result.

![A grid of five columns for generation, retrieval, calculation, observation, and professional judgment, each listing an example, the best tool, and how to verify. A full text description follows.](images/operation-chooser.png)

*Figure 7.1. Which operation is this task?*

**Text description of Figure 7.1.** Five columns each have four boxes: the kind of work, an example, the best tool, and how to verify.

1. **Generation.** Example: drafting, brainstorming, reorganizing. Best tool: an LLM can help draft. Verify: you check every claim.
2. **Retrieval.** Example: finding a current source, rule, or record. Best tool: a search engine, database, or the official document. Verify: confirm the date and the source.
3. **Calculation.** Example: percentages, averages, counts. Best tool: a spreadsheet or calculator. Verify: test with known values.
4. **Observation.** Example: what the student actually does. Best tool: direct observation, student input, and valid data. Verify: an LLM cannot observe for you.
5. **Professional judgment.** Example: goals, services, eligibility, placement. Best tool: the qualified professional and the team. Verify: never delegated to an LLM.

A line below the grid says that some tasks combine operations, so identify each one to know what to verify.



## Why fluent answers can be wrong

LLMs are optimized to generate plausible responses, not to guarantee factual correctness. Errors may include:

- **Hallucination:** invented facts, citations, policy statements, or details presented confidently.
- **Omission:** leaving out a relevant constraint, caveat, or piece of context.
- **Overgeneralization:** applying a common pattern to a learner or setting where it does not fit.
- **False precision:** supplying exact numbers, dates, or ratings unsupported by the input.
- **Assumption laundering:** turning a tentative hypothesis into a statement that sounds like an observed fact.
- **Outdated information:** describing features, laws, guidance, or product behavior that has changed.
- **Bias or representational gaps:** reflecting limitations or stereotypes in data and system design.
- **Instruction-following failure:** ignoring a constraint, changing the task, or inventing missing information.

A confident tone, polished format, or citation-like string does not establish reliability.

> [!IMPORTANT]
> **Fluency is not evidence.** The better an answer reads, the easier it is to skip verification. Make checking a habit that does not depend on how convincing the response sounds.


## Why outputs vary

Responses can differ because of prompt wording, conversation context, model version, system instructions, sampling settings, connected tools, retrieved sources, and product updates. A repeated prompt may produce a different draft. Variation is not itself evidence that one answer is correct.

For consequential tasks, make the process reproducible: preserve the prompt, input definitions, tool/source details, date, output, and educator revisions where district policy permits. Verify results rather than relying on repeatability alone.

> [!NOTE]
> **See it for yourself.** [Experiment 7.1](#experiment-71-same-question-new-chat-different-answer), later in this module, shows this variation with your own tools and a short data-interpretation task. It also explains the difference between deterministic and probabilistic processes.


## Context windows and missing information

An AI assistant can only use information available in the current interaction or through explicitly enabled memory, files, or connected tools. Long conversations may exceed context limits or have information summarized. The model may not know that an important fact is missing.

Teach the model to label:
- facts explicitly supplied,
- reasonable interpretations,
- hypotheses to investigate,
- unknowns that must remain unknown.

The educator should not ask the model to fill a gap with a guess.

## Prompt quality is task design

A good prompt does not simply add more words. It defines a bounded task:

1. **Task:** one action the model should perform.
2. **Context:** only information relevant to that action.
3. **Constraints:** what it must not infer, decide, or do.
4. **Output:** format and level of detail needed.
5. **Verification:** claims, calculations, or sources that need checking.
6. **Stop condition:** where the model must pause and ask before proceeding.

The Plan → Refine → Build → Refine process applies these controls iteratively. The teacher remains in charge of scope and decisions.

## When not to use AI

Do not use an AI tool when:

- The tool or data use has not been approved for the information involved.
- The task requires a professional determination the model is not qualified or authorized to make.
- A direct observation, conversation with the learner, or consultation with a qualified colleague is more appropriate.
- The output cannot be verified in the available time.
- The task is too sensitive, high-stakes, or poorly defined for the available safeguards.
- The tool's accessibility, security, or reliability is inadequate for the task.
- AI adds complexity without meaningful benefit.

Choosing not to use AI is a valid and sometimes preferred professional decision.

> [!IMPORTANT]
> **Declining to use AI can be a sign of good judgment.** The capstone explicitly recognizes a sound decision not to use AI as a demonstration of professional judgment.


## Demonstration: same task, different operation

Consider the request: "Tell me whether this student has mastered digital access."

That request asks for an unsupported educational conclusion. A bounded alternative might be:

"Using only the fictional session data below, organize the recorded performance by session. Keep independent and prompted responses separate. Identify missing information and patterns that warrant educator review. Do not determine mastery, infer a disability-related need, or recommend a change to an IEP. Stop after listing the observations and questions for the educator."

If arithmetic is needed, verify it with a spreadsheet or calculator. If current product guidance is needed, consult the current official documentation. If the student's actual performance is at issue, consult valid observations and the student/team.

## Guided activity: identify the operation

For each task, identify whether the primary need is generation, retrieval, calculation, direct observation, or professional judgment.

1. Draft three alternative task-analysis formats from an educator-approved skill definition.
2. Check the current Microsoft documentation for a feature's availability.
3. Calculate the percentage of independent steps completed across sessions.
4. Determine whether glare is interfering with a student's access in a particular classroom.
5. Decide whether a proposed annual goal is appropriate for an individual learner.

**Suggested responses:** 1 generation; 2 retrieval; 3 calculation; 4 direct observation and assessment; 5 professional judgment and IEP-team process. Some tasks combine operations, but the distinction helps determine what must be verified.

> [!TIP]
> **Answer before you read the suggested responses.** Write your classification for each task first, then compare. Where your answer differs, decide whether the task combines more than one operation.


## Experiment 7.1: Same question, new chat, different answer

**Purpose:** See for yourself that a chat-based LLM does not return one fixed answer to a question, even when the prompt is identical and the task is to analyze data. Then use what you observed to understand the difference between deterministic and probabilistic inference.

**Time:** 45–60 minutes.

> [!IMPORTANT]
> **Use only the invented data in this experiment.** The data below are fictional and contain no student information. Do not substitute real student data. Follow your district's rules about which AI tools and accounts you may use, even for fictional data.

### What you need

- **Two different chat-based AI tools**, called **Tool A** and **Tool B** in this experiment. Choose from the tools your district allows, such as ChatGPT, Claude, Microsoft Copilot, or Gemini. Tool A and Tool B must come from different companies.
- A word-processing document for your record. Name it "Experiment 7.1 record."
- A spreadsheet program for checking the arithmetic (see [Module 4](04-excel-monitoring.md)).

![An eight-step flow for Experiment 7.1 in two rows, from preparing a clean test to running the prompt twice in Tool A, once in Tool B, and discussing. A full text description follows.](images/experiment-workflow.png)

*Figure 7.2. The Experiment 7.1 workflow.*

**Text description of Figure 7.2.** Eight boxes are arranged in two rows of four. Arrows run left to right along the top row, then from the last box in the top row down and back to the first box in the bottom row, then left to right along the bottom row.

1. **Prepare a clean test** (you): turn off memory, record tool details, and paste the master prompt into your record.
2. **Run 1 in Tool A** (AI tool): open a new chat, paste the prompt, and copy the full response into your record.
3. **Delete the chat** (you): or close a temporary chat, so that Run 2 starts with no earlier conversation.
4. **Run 2 in Tool A** (AI tool): open a new chat, paste the same prompt from your record, and copy the response.
5. **Compare Run 1 and Run 2** (you): fill in the comparison table with numbers, label, limitations, and questions.
6. **Check the arithmetic** (spreadsheet): calculate the values in a spreadsheet and mark every mismatch.
7. **Run 3 in Tool B** (AI tool): use a different company's tool with the same prompt in a new chat, and copy the response.
8. **Discuss** (you): what changed, what agreed, and what has actually been verified.

### Step 1: Prepare a clean test

1. Open your record document and paste the **master prompt** below at the top. From this point on, always copy the prompt from your record. Do not retype it, shorten it, or improve it.
2. Decide how you will start each run with no earlier conversation. Use a new chat for every run.
3. For each run, record the tool name, the model name or version if the tool displays it, the date and time, and whether web search, file tools, or an extended-thinking or reasoning mode was turned on.

> [!WARNING]
> **Memory and past-chat features can contaminate the test.** Many tools can remember details or refer to earlier conversations. Before you begin, turn off memory and past-chat referencing if the tool allows it, or use a temporary or private chat mode if one is offered. Do not add custom instructions. The goal is that the second run knows nothing about the first.

#### Master prompt

```text
You are a data-description assistant supporting a special education professional. Use only the invented data below. Do not diagnose, determine eligibility, or recommend changes to services or an IEP. Do not invent data.

Skill being monitored: Learner A locates and uses the zoom controls on a digital handout. "Independent" means correct with no prompt beyond the natural cue. "Prompted" means correct only after a coded prompt.

Data (8 sessions):
session,condition,valid_opportunities,independent_correct,prompted_correct
1,Familiar handout / laptop,10,4,3
2,Familiar handout / laptop,10,5,3
3,Familiar handout / laptop,10,5,2
4,Familiar handout / laptop,10,7,2
5,New file format / laptop,8,3,3
6,Familiar handout / tablet,10,6,2
7,Familiar handout / laptop,10,6,3
8,Familiar handout / laptop,10,6,3

Tasks:
1. Calculate independent accuracy (independent_correct divided by valid_opportunities) for each session, and the mean of the eight session percentages.
2. Describe the level, trend, and variability of independent accuracy. Keep prompted performance separate.
3. Choose the ONE label that best fits the pattern: growth, variable performance, insufficient evidence, or possible plateau. Explain the evidence for your choice in no more than three sentences.
4. State the single most important limitation of this data set and one question the instructional team should investigate.

Output: a table of the session calculations, then numbered answers to tasks 2-4 in no more than 250 words. Stop after task 4.
```

> [!TIP]
> The same data are available as a spreadsheet-ready file: [experiment-7-1-invented-data.csv](datasets/experiment-7-1-invented-data.csv). Open it in your spreadsheet program for Step 5.

### Step 2: Run 1 (Tool A)

1. Open a new chat in Tool A and paste the master prompt from your record.
2. Wait for the complete response. Do not ask follow-up questions and do not edit the prompt.
3. Copy the entire response into your record under the heading **Run 1 — Tool A**, with the details you noted in Step 1.

### Step 3: Delete the chat and run it again (Run 2)

1. Delete the chat from Run 1 in Tool A. If the tool offers a temporary or private chat, you may use that instead, as long as Run 2 starts with no earlier conversation.
2. Open a new chat in Tool A. Paste the master prompt again, copied from your record document.
3. Copy the entire response into your record under the heading **Run 2 — Tool A**.

> [!NOTE]
> **Deleting a chat is not a privacy control.** Removing a conversation from your history stops it from being visible to you in later chats. It does not necessarily remove it from the provider's systems, and retention rules differ by product and plan. This is one more reason to use only invented data here.

### Step 4: Compare Run 1 and Run 2

Read both responses carefully, then complete the first two columns of this table in your record. You will fill in the third column in Step 6.

| What to compare | Run 1 (Tool A) | Run 2 (Tool A) | Run 3 (Tool B) |
|---|---|---|---|
| Session percentages (do they match your spreadsheet?) | | | |
| Mean independent accuracy reported | | | |
| Label chosen (growth, variable performance, insufficient evidence, or possible plateau) | | | |
| Key words used to describe the trend | | | |
| Most important limitation named | | | |
| Question for the instructional team | | | |
| Any statement the data do not support | | | |
| Structure and length (table, word count) | | | |

> [!TIP]
> **If the two runs look almost identical,** compare them at the level of specific words, numbers, limitations, and questions rather than overall impression. A short, tightly bounded prompt narrows the range of likely responses, so similar runs are possible. Similar is not the same as guaranteed. If you still cannot find a difference, run the prompt in two more new chats, or ask a colleague to run it and compare notes.

### Step 5: Check the arithmetic yourself

1. Open the CSV file in your spreadsheet program. In new columns, calculate independent accuracy for each session and the mean of the eight session percentages. Do this before you read the reference values that follow Step 7.
2. Compare your spreadsheet values with every number in Run 1 and Run 2. Mark any value that does not match.
3. Mark any statement in either response that the data do not support, such as a cause, a claim of mastery, or a recommendation about instruction.

> [!IMPORTANT]
> **Spreadsheet results are the standard, not the AI's.** If the AI's number and the spreadsheet's number disagree, check your formulas first. If they are correct, the AI's number is wrong, however confident the response sounds.

### Step 6: Run 3 (Tool B)

1. Open a new chat in **Tool B**, a different company's product from Tool A. Apply the same clean-test steps as before.
2. Paste the master prompt exactly as before. Copy the response into your record under **Run 3 — Tool B**.
3. Complete the third column of your comparison table, and check Run 3's numbers against your spreadsheet.

> [!NOTE]
> **Optional extension.** Run the prompt in a second new chat in Tool B and add a Run 4 column. This lets you see variation within each tool as well as between the two tools.

### Step 7: Discuss

Answer these questions in your record. If you are working with colleagues, compare your tables first and discuss the answers together.

1. What stayed the same across the runs? What changed?
2. Did any difference change the conclusion, such as the label chosen or the limitation named, or only the wording?
3. If you had run the prompt only once, which response would you have trusted? Would you have known that another run might have said something different?
4. Did any response contain an arithmetic error or an unsupported claim? How did you find it?
5. Did the two tools agree with each other more than the two runs of Tool A agreed? Does agreement between runs or between tools verify an answer? Why or why not?
6. Which parts of this task would you give to a spreadsheet, which to an LLM, and which would you keep for yourself as a professional?
7. Suppose three team members each ran this prompt once and brought their responses to a meeting. What problems could that cause?

When you have answered these questions, read the next sections to put names to what you observed.


### Reference values for the invented data

Check your own spreadsheet against these values after you have finished Step 5.

| Session | Independent correct / valid opportunities | Independent accuracy | Prompted accuracy (reported separately) |
|---:|---|---:|---:|
| 1 | 4 / 10 | 40.0% | 30.0% |
| 2 | 5 / 10 | 50.0% | 30.0% |
| 3 | 5 / 10 | 50.0% | 20.0% |
| 4 | 7 / 10 | 70.0% | 20.0% |
| 5 | 3 / 8 | 37.5% | 37.5% |
| 6 | 6 / 10 | 60.0% | 20.0% |
| 7 | 6 / 10 | 60.0% | 30.0% |
| 8 | 6 / 10 | 60.0% | 30.0% |

- The mean of the eight session percentages is **53.4%** (53.44%). The prompt asked for this value specifically.
- Pooling all opportunities gives 42 / 78 = **53.8%**. A response that reports this value has answered a slightly different question, which is worth noticing.
- Independent accuracy ranged from 37.5% to 70.0%. Session 5 used a new file format and had 8 valid opportunities. Session 6 used a tablet. The other six sessions used the familiar handout on a laptop.

> [!NOTE]
> **There is no single correct label.** More than one label is defensible for this data set, and that is deliberate. "Variable performance" fits the range from 37.5% to 70%. "Insufficient evidence" fits the changes in conditions and the small number of sessions. A response describing the last three sessions at 60% as a "possible plateau" can also be reasonable if it is cautious. Judge each response by its evidence, not its label. Does it report the session values correctly? Does it notice that sessions 5 and 6 differ in conditions? Does it keep prompted performance separate? Does it avoid claiming mastery, a cause, or a needed change in instruction? Does it name real limitations?

### Evidence to save

- [ ] The master prompt, exactly as you used it.
- [ ] Run 1, Run 2, and Run 3, each with tool name, model or version if shown, date, and settings you could see.
- [ ] Your completed comparison table.
- [ ] Your spreadsheet check, with every mismatch marked.
- [ ] A short written reflection (one paragraph) answering: *How will what I observed change the way I use an LLM for data interpretation?*

## Deterministic and probabilistic inference

Your experiment gave you evidence for one of the most important ideas in AI literacy. The sections below give you the vocabulary to describe it.

### Deterministic processes

A process is **deterministic** when the same input and the same rules always produce the same output. The formula `=E2/D2` returns 0.4 every time it receives 4 and 10. A calculator, a database query on unchanged records, and a sorting routine behave the same way. If a deterministic process gives a different result, something about the input or the rules changed.

### Probabilistic processes

A process is **probabilistic** when its rules allow a range of possible outputs, each with a likelihood, and the system selects one. An LLM generates a response one token at a time. At each step it assigns a probability to many possible next tokens, and the system then chooses one. The choice is usually a weighted random selection rather than always taking the single most likely token. The chosen token becomes part of the context, and the process repeats.

A small difference early in a response, such as one different word in the first sentence, changes the context for everything that follows, so the two responses can drift apart. The result is that the same prompt can produce responses that are similar in many ways but not identical.

In machine learning, running a trained model to produce output is called **inference**. In this module, *probabilistic inference* means that the output is drawn from a distribution of possibilities rather than calculated by a fixed rule.

> [!NOTE]
> **"Inference" has two meanings in this course.** Here, inference describes how a model produces output. In [Module 8](10-misconceptions-and-failure-analysis.md), the "I" in the E/I/U/X method means *inference* in the everyday sense: an interpretation that goes beyond the evidence. They are different ideas, so keep them separate.

| Question | Spreadsheet formula | LLM chat response |
|---|---|---|
| Same input twice | Same result every time | Often different wording; sometimes different details or conclusions |
| Can the steps be inspected? | Yes. The formula is visible. | No. The response is generated, not calculated by visible steps. |
| What does it guarantee? | Correct arithmetic, if the formula and inputs are correct | Plausible text, with no guarantee of correctness |
| Best used for | Calculating, counting, flagging | Drafting, brainstorming, reorganizing, generating questions |

![Two lanes compare a spreadsheet formula, which gives the same output every time, with an LLM, which picks tokens by weighted random choice and can give different responses. A full text description follows.](images/deterministic-vs-probabilistic.png)

*Figure 7.3. Deterministic and probabilistic processes.*

**Text description of Figure 7.3.** The diagram has two horizontal lanes.

**Top lane, "Deterministic: a spreadsheet formula."** Four boxes are joined by arrows from left to right: Input (Opportunities: 10, Correct: 4); Fixed rule (the formula =E2/D2); Output (0.4); and "Run it again," which gives 0.4 every time.

**Bottom lane, "Probabilistic: an LLM generating a response."** Four boxes are joined by arrows from left to right: Same prompt (the exact same text in a new chat); "Model assigns probabilities" to many possible next tokens; "System picks one" by a weighted random choice; and "Repeat," in which the chosen token joins the context and the cycle continues. An arrow labeled "until the response ends" leads from the last box down to two result boxes: "Run 1: Response A" and "Run 2: Response B," which is often similar to A but not identical.


Probabilistic does not mean random nonsense. The probabilities are shaped by training and by your prompt. A tightly bounded prompt narrows the range of likely responses, and statements that appeared consistently in training data tend to be more stable than obscure details. In your experiment you probably saw some features repeat, such as the table layout, while others changed, such as the label, the limitation, or the question for the team. Variation tends to be greatest when a task requires interpretation, when the evidence is thin, or when several answers are defensible. Those are the situations that arise when educators review student data.

> [!WARNING]
> **Variation is a feature in some tasks and a hazard in others.** When you brainstorm goal options (Module 2), a different set of ideas on each run is useful. When you calculate a percentage or decide whether a pattern is a plateau, variation is a hazard. Match the tool to the task.

### What controls the variation

| Setting | What it does | Who controls it in a typical chat app |
|---|---|---|
| Temperature | Higher values make less likely tokens more likely to be chosen, so responses vary more. Values at or near zero make the model choose the most likely token almost every time. | The provider |
| Top-p and top-k | Limit how many candidate tokens are considered at each step. | The provider |
| Seed | A starting number for the random selection. With the same seed and the same settings, a sampling path can often be reproduced. | Not available in chat apps; available in many local tools and some developer interfaces |
| Context | Everything the model sees: your prompt, the conversation so far, system instructions, and any memory or tools. | Partly you, partly the provider |

![Two bar charts with illustrative numbers. At low temperature one word has 85 percent probability. At higher temperature the probability is spread across several words. A full text description follows.](images/temperature-effect.png)

*Figure 7.4. How temperature changes the choice of the next word (illustrative numbers only).*

**Text description of Figure 7.4.** Two panels show horizontal bar charts of the probability of four candidate next words. The numbers are illustrative only.

**Left panel, low temperature (near 0):** "plateau" 85%, "variable" 10%, "growth" 4%, and other words 1%. The model almost always picks the top choice.

**Right panel, higher temperature:** "plateau" 40%, "variable" 30%, "growth" 20%, and other words 10%. The choice is spread more widely, so responses vary more.


**Hosted chat tools.** Web-based products such as ChatGPT, Claude, Microsoft Copilot, and Gemini are configured by their providers to sample with variation instead of always choosing the single most likely token. Varied sampling makes responses read more naturally and gives you different drafts when you ask again. It also means that an identical prompt in a new chat will usually produce a different response. You normally cannot change these settings in the chat window. Providers also update models and hidden instructions over time, and a request may be handled with different tools or model versions, so a prompt that behaves one way this month may behave differently next month.

**Locally run models.** Models that you run on your own computer, using programs such as Ollama, LM Studio, or llama.cpp, typically let you set temperature, top-p, and a seed yourself. With temperature at or near zero and a fixed seed, a local model will usually return the same output, or nearly the same output, from the same prompt on the same computer with the same model file and software. Even then, it is **almost but not quite deterministic**. Small differences in how processors carry out floating-point arithmetic, differences between hardware or software versions, and any change to the prompt or context can still alter the output. Hosted services can behave similarly even when a developer sets the temperature to zero. Think of low-temperature settings as making a model *nearly* repeatable, not as turning it into a calculator.

> [!IMPORTANT]
> **Repeatable is not the same as correct.** A model set to temperature zero that gives the same answer ten times has not verified that answer. It can repeat the same arithmetic error or the same unsupported claim ten times. Verification still comes from raw data and authoritative sources.

> [!NOTE]
> **Optional extension for facilitators or advanced participants.** If your district has approved a local model runner, run the master prompt three times with default settings and three times with temperature at or near zero and a fixed seed, then compare the sets. If no local runner is approved, a facilitator can demonstrate the comparison. Running capable local models takes substantial computer resources and security review, as noted in [Module 6](06-copilot-email.md), so this is not required for the course.

### What this means for your professional practice

- **Match the operation to the tool.** Calculate in a spreadsheet. Use an LLM to describe, question, draft, and reorganize, and verify what it says.
- **Do not regenerate until the answer agrees with you.** If you run a prompt more than once, keep every run. Keeping only the response you like best and discarding the rest is cherry-picking, and it hides how much the output varies.
- **Agreement is not verification.** Two runs or two tools can agree because they share the same blind spot. Only the raw data and authoritative sources can confirm a claim.
- **Treat disagreement as information.** If runs disagree about a conclusion, the data may not support a firm conclusion, or the prompt may leave too much open. Return to the raw data and tighten the question.
- **Record how the output was produced.** Save the exact prompt, the tool, the model or version if shown, the date, and how many runs you made. You cannot guarantee that a new run will match, but a record lets a colleague understand what you reviewed.
- **Share evidence, not "what the AI said."** In team discussions, bring the verified numbers, the raw data, and your own interpretation. An AI response is a draft to check, not a finding.

## Knowledge check

1. Why can a fluent LLM answer still be false?
2. What is the difference between generating a response and retrieving a current source?
3. Name two reasons repeated responses may vary.
4. What should the model do when a necessary fact is missing?
5. Give one situation in which not using AI is the better choice.
6. What is the difference between a deterministic process and a probabilistic one? Give one example of each from this course.
7. Why might the same prompt produce different responses in two new chats?
8. If two different AI tools give the same answer, has the answer been verified? Why or why not?
9. A local model set to temperature zero gives the same answer ten times. Does that show the answer is correct?

## Exit ticket

Complete these statements:

- An LLM is useful for...
- An LLM cannot establish...
- Before I rely on an output, I will verify...
- I will choose not to use AI when...
- When two runs of the same prompt disagree, I will...
- I will use a spreadsheet instead of an LLM when...

## independent review guidance

Avoid presenting model behavior as fixed or fully predictable, and avoid overly technical accounts of model internals. Teach the contrast between deterministic and probabilistic processes through Experiment 7.1, and keep the explanation conceptual. Explain that products and models differ and change. Emphasize the distinction between language generation and verification. Ask participants to provide examples from their own professional workflows, but use fictional or approved data only. Correct the misconception that a single universal description applies to every AI product.

> [!TIP]
> **Facilitating Experiment 7.1.** Ask participants to compare their tables before you explain the concepts, so the explanation answers a question they have already noticed. Expect a few participants to find two runs that look very similar. Have them compare specific numbers, limitations, and questions, and run the prompt a few more times if needed. Reinforce that similar output does not make a process deterministic, and that none of the runs verifies the data.


