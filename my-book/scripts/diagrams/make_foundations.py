from diagram_lib import *
import os
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "images"))
D = {}

# ---------- Course roadmap ----------
d = Diagram("course-roadmap", 960, 560, "Course roadmap",
            "Ten sessions in two units, with three assessment points.")
d.box(10, 12, 520, 40, "Before Session 1: applied-course pre-assessment", "", "assess", hs=14)
d.band(0, 70, 960, 160, "Unit 1: Applied workflows (Sessions 1–6)")
xs = [10 + i * 159 for i in range(6)]
t1 = ["1  Prompting and bounded tasks", "2  Plan, Refine, and IEP-related goal brainstorming", "3  Data collection and operational measurement",
      "4  Excel progress monitoring", "5  Data-based decisions and refinement", "6  Email triage and applied-course consolidation"]
for x, t in zip(xs, t1):
    d.box(x + 4, 104, 142, 110, t, "", "neutral", hs=13)
for i in range(5):
    d.arrow([(xs[i] + 146, 159), (xs[i + 1] + 4, 159)])
d.box(230, 262, 520, 40, "Immediately before Session 7: AI-literacy pre-assessment", "", "assess", hs=14)
d.arrow([(xs[5] + 75, 214), (xs[5] + 75, 282), (750, 282)])
d.band(0, 322, 960, 150, "")
d.text(946, 344, "Unit 2: AI literacy and independent performance (Sessions 7–10)", 14, True, "end", "#374151")
x2 = [10 + i * 240 for i in range(4)]
t2 = ["7  AI literacy foundations (includes Experiment 7.1)", "8  Misconceptions and failure analysis", "9  Critical evaluation lab", "10  Independent performance capstone"]
for x, t in zip(x2, t2):
    d.box(x + 4, 360, 222, 90, t, "", "neutral", hs=13)
d.arrow([(230, 282), (125, 282), (125, 360)])
for i in range(3):
    d.arrow([(x2[i] + 226, 405), (x2[i + 1] + 4, 405)])
d.box(230, 500, 520, 40, "After Session 10: both post-assessments", "", "assess", hs=14)
d.arrow([(x2[3] + 115, 450), (x2[3] + 115, 520), (750, 520)])
D[d.name] = d

# ---------- Design cycle ----------
d = Diagram("design-cycle", 820, 450, "Plan, Refine, Build, Refine cycle",
            "Four stages in a loop. The professional approves each transition.")
d.box(30, 20, 300, 140, "1. Plan", "State the question, the task, what is known, and what is unknown. Ask the model to organize the problem only.", "neutral", hs=16)
d.box(490, 20, 300, 140, "2. Refine", "Ask the model to challenge assumptions and identify missing observations. Correct errors and approve a narrow direction.", "neutral", hs=16)
d.box(490, 290, 300, 140, "3. Build", "Request one concrete artifact: a task analysis, data sheet, checklist, or draft lesson component.", "neutral", hs=16)
d.box(30, 290, 300, 140, "4. Refine", "Test the artifact in context. Collect evidence and student feedback, then identify needed revisions.", "neutral", hs=16)
d.arrow([(330, 90), (490, 90)])
d.arrow([(640, 160), (640, 290)])
d.arrow([(490, 360), (330, 360)])
d.arrow([(180, 290), (180, 160)], "Repeat as needed", True, 190, 232, lanchor="start")
d.box(335, 195, 150, 70, "You approve every transition", "", "white", hs=13, dashed=True)
D[d.name] = d

# ---------- Six-part prompt ----------
d = Diagram("six-part-prompt", 840, 540, "The six parts of a bounded prompt",
            "Role, task, context, constraints, output format, and stop condition.")
rows = [("1. Role", "What perspective should the model use? Include your own role and scope of practice.", "neutral"),
        ("2. Task", "One action only. For example: create three possible ways to measure this skill.", "neutral"),
        ("3. Context", "Only the minimum relevant background. No identifying student information.", "neutral"),
        ("4. Constraints", "What the model must and must not do, including decisions it must not make.", "neutral"),
        ("5. Output format", "A table, a short list, or specific headings.", "neutral"),
        ("6. Stop condition", "Exactly when to stop and what not to add.", "stop")]
y = 14
for i, (h, b, k) in enumerate(rows):
    d.box(20, y, 800, 62, h, b, k, hs=15, bs=13)
    if i < 5:
        d.arrow([(420, y + 62), (420, y + 80)])
    y += 80
d.box(20, y - 4, 800, 40, "Result: a draft response that you review, not a decision", "", "you", hs=14)
D[d.name] = d

# ---------- Interview workflow ----------
d = Diagram("prompt-interview", 920, 440, "Interview workflow for building a prompt",
            "Six steps alternating between the model and the professional.")
W, H = 270, 120
cx = [20, 325, 630]
d.box(cx[0], 20, W, H, "1. Model asks questions", "The model interviews you about the task, one question at a time. It must not answer for you.", "ai")
d.box(cx[1], 20, W, H, "2. You answer", "Record anything you do not know as “unknown.” Do not give identifying details.", "you")
d.box(cx[2], 20, W, H, "3. Model summarizes", "The model summarizes your answers and asks you to correct or approve them.", "ai")
d.box(cx[0], 235, W, H, "4. You approve the summary", "Correct errors. The model may not continue until you approve.", "you")
d.box(cx[1], 235, W, H, "5. Model drafts the prompt", "The model assembles the final task prompt and shows you the draft.", "ai")
d.box(cx[2], 235, W, H, "6. You test and run", "Approve the draft, test it, revise it, and only then run the approved prompt.", "you")
d.arrow([(cx[0] + W, 80), (cx[1], 80)])
d.arrow([(cx[1] + W, 80), (cx[2], 80)])
d.arrow([(cx[2] + W / 2, 140), (cx[2] + W / 2, 188), (cx[0] + W / 2, 188), (cx[0] + W / 2, 235)])
d.arrow([(cx[0] + W, 295), (cx[1], 295)])
d.arrow([(cx[1] + W, 295), (cx[2], 295)])
d.legend(20, 400, [("ai", "Model step"), ("you", "Your step")])
D[d.name] = d

# ---------- Data collection pipeline ----------
d = Diagram("data-collection-pipeline", 920, 440, "From operational definition to collected data",
            "Six steps from defining the skill to collecting data.")
d.box(cx[0], 20, W, H, "1. Define the skill", "Write an operational definition: what counts as a valid opportunity and a correct response.", "you")
d.box(cx[1], 20, W, H, "2. Set the data dictionary", "Agree on prompt levels and codes with the team, and define independent versus prompted.", "you")
d.box(cx[2], 20, W, H, "3. Ask the model for a draft", "Give it your definitions. It drafts a tailored data-collection sheet.", "ai")
d.box(cx[0], 235, W, H, "4. Test the form", "A second scorer uses only the form. Revise definitions where scorers disagree.", "you")
d.box(cx[1], 235, W, H, "5. Check accessibility", "Try it with the keyboard, screen reader, or other tools users actually rely on.", "you")
d.box(cx[2], 235, W, H, "6. Collect and enter data", "Record the data, then enter it in the Module 4 spreadsheet.", "sheet")
d.arrow([(cx[0] + W, 80), (cx[1], 80)])
d.arrow([(cx[1] + W, 80), (cx[2], 80)])
d.arrow([(cx[2] + W / 2, 140), (cx[2] + W / 2, 188), (cx[0] + W / 2, 188), (cx[0] + W / 2, 235)])
d.arrow([(cx[0] + W, 295), (cx[1], 295)])
d.arrow([(cx[1] + W, 295), (cx[2], 295)])
d.legend(20, 400, [("you", "Your step"), ("ai", "Model step"), ("sheet", "Spreadsheet step")])
D[d.name] = d

if __name__ == "__main__":  # run via build_diagrams.py to build everything
    for k, v in D.items():
        v.save(OUT); print("saved", k)
