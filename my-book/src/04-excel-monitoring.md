# Module 4: Excel Progress Monitoring and Criterion Flags

## Learning targets

- Enter session-level data in a structured Excel table.
- Calculate independent accuracy without confusing prompted and independent responses.
- Create a line chart and a transparent criterion flag.
- Verify formulas before relying on the workbook.

> [!NOTE]
> **Spreadsheets are deterministic.** Given the same inputs, an Excel formula returns the same result every time. A large language model does not work this way, as you will see in [Experiment 7.1](09-ai-literacy-foundations.md#experiment-71-same-question-new-chat-different-answer). That is why this course uses a spreadsheet, not an LLM, for the arithmetic behind a progress decision.


![Diagram of the workbook. Typed data on Sheet 1 feeds formula columns, which feed a count, a status message, and a chart on Sheet 2. A full text description follows.](images/workbook-data-flow.png)

*Figure 4.1. How data moves through the progress-monitoring workbook.*

**Text description of Figure 4.1.** The diagram has two panels side by side and a note below them.

**Left panel, Sheet 1: Data (one row per session).** Three boxes are stacked.

1. "You type these columns (A–G)": Session, Date, Setting, Opportunities, Independent Correct, Prompted Correct, and Incorrect/No Response. An arrow leads down to the next box.
2. "Formulas calculate these columns": column H, Independent Accuracy (E divided by D); column I, Qualifying Session? (H greater than 90%); and optional column K, Qualifying Run Length, for a consecutive-session rule.
3. "Column J: Notes": free text for context, not used in any formula.

**Right panel, Sheet 2: Dashboard.** An arrow leads from the formula box to this panel, which holds three boxes: a count of qualifying sessions (the Yes values in column I); a status message, either "Training criterion met" or "Not yet met," based on the team's rule; and a chart of independent accuracy by session with a 90% reference line. Prompted performance is not plotted.

**Note below the panels:** a flag is a review cue, not a decision. The professional and the team decide what the data mean.

## Workbook layout

Create a workbook with two sheets:

**Sheet 1: Data**
Use one row per session. Add these columns:

| Column | Heading |
|---|---|
| A | Session |
| B | Date |
| C | Setting |
| D | Opportunities |
| E | Independent Correct |
| F | Prompted Correct |
| G | Incorrect/No Response |
| H | Independent Accuracy |
| I | Qualifying Session? |
| J | Notes |
| K | Qualifying Run Length (optional helper; see the consecutive-session section) |

Convert the range to an Excel Table (Insert → Table) and name it `ProgressData`. Do not type over formula columns H, I, or (if you add it) K.

> [!TIP]
> **Use an Excel Table so formulas fill down automatically.** After you add a new row, confirm that the formula columns filled in before you enter data.


**Sheet 2: Dashboard**
Include the goal criterion, a chart, qualifying-session count, and a plain-language status.

## Formulas

In H2 (Independent Accuracy), enter and fill down:

```excel
=IFERROR(IF(OR(D2="",D2=0),"",E2/D2),"")
```

Format column H as Percentage. This formula intentionally returns a blank when no valid opportunities are entered.

For the requested training rule, a session qualifies when independent accuracy is **greater than** 90% and the row has at least one valid opportunity. In I2:

```excel
=IF(AND(ISNUMBER(H2),H2>90%),"Yes","No")
```

This simple version treats any session above 90% as qualifying. If the team-approved target or service plan requires minimum opportunities, a specific setting, or other conditions, add those conditions to the formula before use.

> [!WARNING]
> **"Greater than 90%" means 90% does not qualify.** A session of 9/10 (90%) does not meet the rule, while 10/11 (90.9%) does. Make sure the written goal, the formula, and the chart label all use the same rule.


On the Dashboard, if qualifying-session flags are in Data!I2:I101:

```excel
=COUNTIF(Data!I2:I101,"Yes")
```

To display whether at least three qualifying sessions have been recorded:

```excel
=IF(COUNTIF(Data!I2:I101,"Yes")>=3,"Training criterion met: 3+ qualifying sessions","Not yet met")
```

**Important:** This formula counts any three qualifying rows, not necessarily consecutive sessions. If the goal says “three consecutive sessions,” use a consecutive-run formula or verify the sequence manually. The written target or plan measurement rule must match the workbook logic.

## Create the graph

1. Select Session (column A) and Independent Accuracy (column H).
2. Choose Insert → Line or Area Chart → Line with Markers.
3. Add chart title: “Independent Accuracy by Session.”
4. Label the vertical axis “Independent accuracy (%)”.
5. Set the vertical axis from 0% to 100% if appropriate for the data.
6. Add a horizontal 90% reference line if your Excel version/workflow supports a helper series. Label it “90% reference”; remember the qualifying rule is **greater than** 90%, not equal to 90%.
7. Keep prompted performance separate. Do not plot prompted correctness as independent accuracy.

## Optional formula for a consecutive three-session rule

If the team's rule requires three **consecutive** qualifying sessions, use the optional helper column K, "Qualifying Run Length." It counts how many qualifying sessions in a row end at each row. Enter this formula in K2 and fill down. Use the same formula in every row:

```excel
=IF(I2="Yes",N(K1)+1,0)
```

How it works: if the row qualifies, the formula adds 1 to the count in the row above. If it does not qualify, the count resets to 0. In the first data row, the cell above is the column heading, which is text. The `N()` function turns text into 0, so the count starts at 1 without needing a special first-row formula.

Then the dashboard can use:

```excel
=IF(MAX(Data!K2:K101)>=3,"3 consecutive qualifying sessions","Not yet met")
```

For example, qualifying results of Yes, Yes, No, Yes, Yes, Yes produce run lengths of 1, 2, 0, 1, 2, 3, so the maximum is 3 and the rule is met.

> [!IMPORTANT]
> **This rule depends on the order of the rows.** Sessions must be sorted chronologically, and a missing session must not be mistaken for a consecutive one. Decide in advance whether an invalid or unscored session breaks the sequence, and adapt the rule to match the written goal.

> [!NOTE]
> **Why not compare three rows directly?** A formula that checks the current row and the two rows above it cannot be copied into the first two data rows, because those rows do not have two rows above them. The helper column avoids that problem.

## Validation checks

- Opportunities must be positive whole numbers for a scored session.
- Independent Correct cannot exceed Opportunities.
- Independent Correct + Prompted Correct + Incorrect/No Response should equal Opportunities if categories are mutually exclusive and exhaustive.
- Do not count “not observed” as incorrect.
- Confirm dates and session order.
- Test formulas with known cases: 9/10 = 90% (does not qualify); 10/11 = 90.91% (qualifies); 8/10 = 80% (does not qualify); blank opportunities = blank accuracy.
- Test three qualifying rows and fewer than three qualifying rows.
- If you use the optional consecutive-session helper, test Yes, Yes, No, Yes, Yes (longest run is 2, so the rule is not met) and Yes, No, Yes, Yes, Yes (longest run is 3, so the rule is met).
- Check the chart after adding a new row.

> [!IMPORTANT]
> **Run the test cases before you enter practice or real data.** If any known case gives an unexpected result, fix the formula first. A workbook that has not been tested with known values should not support a decision.


## Accessibility and safe use

Use clear labels, high contrast, keyboard-accessible tables, and no color-only status. Add text status in addition to any conditional formatting. Protect formula cells if appropriate, but ensure authorized staff can maintain the workbook. Store it only in district-approved locations.

## Scope of the status flag

“Training criterion met” means only that the entered rows meet the formula as written. It does not automatically mean the target is achieved, services or instruction should change, or the learner no longer needs support. Review data quality, independence, generalization, maintenance, and team-defined conditions before making instructional decisions.

> [!CAUTION]
> **A flag is a review cue, not a decision.** "Training criterion met" never means that a student has mastered a skill or that instruction should change. Those decisions belong to the responsible professional and the team.


