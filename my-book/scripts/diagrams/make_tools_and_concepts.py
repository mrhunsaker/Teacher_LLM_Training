from diagram_lib import *
import os
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "images"))
D = {}

# ---------- Workbook data flow ----------
d = Diagram("workbook-data-flow", 940, 500, "How data moves through the progress-monitoring workbook",
            "Typed data on Sheet 1 feeds formulas, which feed the dashboard on Sheet 2.")
d.band(0, 10, 600, 410, "Sheet 1: Data (one row per session)")
d.box(20, 46, 560, 100, "You type these columns (A–G)", "Session, Date, Setting, Opportunities, Independent Correct, Prompted Correct, Incorrect/No Response", "you")
d.box(20, 186, 560, 120, "Formulas calculate these columns", "H: Independent Accuracy (E ÷ D).   I: Qualifying Session? (H greater than 90%).   K (optional): Qualifying Run Length, for a consecutive-session rule.", "sheet")
d.box(20, 336, 560, 64, "Column J: Notes", "Free text for context. Not used in any formula.", "neutral", bs=13)
d.arrow([(300, 146), (300, 186)])
d.band(630, 10, 300, 410, "Sheet 2: Dashboard")
d.box(650, 46, 260, 100, "Count of qualifying sessions", "Counts the Yes values in column I.", "sheet")
d.box(650, 176, 260, 100, "Status message", "“Training criterion met” or “Not yet met,” based on the team’s rule.", "sheet")
d.box(650, 306, 260, 94, "Chart", "Independent accuracy by session, with a 90% reference line. Prompted is not plotted.", "sheet", bs=12)
d.arrow([(580, 246), (630, 246)])
d.box(20, 440, 900, 46, "A flag is a review cue, not a decision: the professional and the team decide what the data mean.", "", "you", hs=14)
d.legend(20, 426 - 2, [])
D[d.name] = d

# ---------- Data to decision ----------
d = Diagram("data-to-decision", 940, 560, "From session data to a team decision",
            "Seven steps from raw data to a team decision, with an optional model-assisted description.")
W = 205
xs = [10 + i * 225 for i in range(4)]
d.box(xs[2], 12, W, 74, "Optional: model describes verified numbers", "", "ai", hs=13, dashed=True)
d.box(xs[0], 130, W, 130, "1. Raw session data", "Valid opportunities, independent and prompted counts, and conditions for each session.", "neutral")
d.box(xs[1], 130, W, 130, "2. Verify the arithmetic", "Calculate percentages in the spreadsheet. Check every number.", "sheet")
d.box(xs[2], 130, W, 130, "3. Describe the pattern", "Level, trend, variability, data density, independence, and generalization.", "neutral")
d.box(xs[3], 130, W, 130, "4. Check the context", "Same definition? Same supports? Instruction delivered as planned? Prompt levels changing?", "you", bs=12)
d.arrow([(xs[2] + W / 2, 86), (xs[2] + W / 2, 130)], "check every number", True, xs[2] + W / 2 + 10, 112, lanchor="start")
for i in range(3):
    d.arrow([(xs[i] + W, 195), (xs[i + 1], 195)])
d.box(xs[0], 340, W, 150, "5. Choose a cautious label", "Growth, variable performance, insufficient evidence, or possible plateau. Use tentative language.", "you", bs=12)
d.box(xs[1], 340, W, 150, "6. List questions and next data", "What would you ask the student? What would you observe or collect next?", "you")
d.box(xs[2], 340, W, 150, "7. Team decision", "The responsible professional and the team decide. Record the decision and the review date.", "you")
d.arrow([(xs[3] + W / 2, 260), (xs[3] + W / 2, 300), (xs[0] + W / 2, 300), (xs[0] + W / 2, 340)])
d.arrow([(xs[0] + W, 415), (xs[1], 415)])
d.arrow([(xs[1] + W, 415), (xs[2], 415)])
d.legend(10, 520, [("neutral", "Data and description"), ("sheet", "Spreadsheet"), ("you", "Your judgment"), ("ai", "Optional model help")])
D[d.name] = d

# ---------- Email triage ----------
d = Diagram("email-triage-flow", 940, 420, "Human-in-the-loop email triage",
            "Five steps. The assistant only reads and reports. You verify and act.")
bw = 170
ex = [10 + i * 186 for i in range(5)]
d.box(ex[0], 20, bw, 160, "1. District inbox", "Real email stays inside the district-approved Microsoft 365 environment.", "neutral", bs=12)
d.box(ex[1], 20, bw, 160, "2. You run the prompt", "Use the read-only morning prompt in the approved assistant.", "you", bs=12)
d.box(ex[2], 20, bw, 160, "3. Assistant reports", "Urgent today, upcoming by date, waiting on others, reply needed, FYI.", "ai", bs=12)
d.box(ex[3], 20, bw, 160, "4. You verify", "Open the original messages. Check senders, dates, and urgency scores.", "you", bs=12)
d.box(ex[4], 20, bw, 160, "5. You act", "Complete each action yourself. Record what is handled.", "you", bs=12)
for i in range(4):
    d.arrow([(ex[i] + bw, 100), (ex[i + 1], 100)])
d.box(ex[1], 240, ex[2] + bw - ex[1], 120, "The assistant never sends, replies, forwards, deletes, archives, flags, or moves messages", "Decline if it offers to do any of these.", "stop", hs=14, bs=12)
d.arrow([(ex[1] + bw / 2, 180), (ex[1] + bw / 2, 240)], dashed=True)
d.box(ex[3], 240, ex[4] + bw - ex[3], 120, "Unclear date?", "If the report says “No date stated,” keep it that way. Do not invent a date.", "white", hs=14, bs=12, dashed=True)
d.arrow([(ex[3] + bw / 2, 180), (ex[3] + bw / 2, 240)], dashed=True)
d.legend(10, 385, [("neutral", "Data source"), ("you", "Your step"), ("ai", "Assistant step"), ("stop", "Boundary")])
D[d.name] = d

# ---------- Operation chooser ----------
d = Diagram("operation-chooser", 940, 500, "Which operation is this task?",
            "Five kinds of work, each with a different best tool and a different way to verify.")
cw = 176
cxs = [10 + i * 186 for i in range(5)]
heads = ["Generation", "Retrieval", "Calculation", "Observation", "Professional judgment"]
ex_ = ["Drafting, brainstorming, reorganizing", "Finding a current source, rule, or record", "Percentages, averages, counts", "What the student actually does", "Goals, services, eligibility, placement"]
tool = ["Best tool: an LLM can help draft", "Best tool: search engine, database, or the official document", "Best tool: spreadsheet or calculator", "Best tool: direct observation, student input, valid data", "Best tool: qualified professional and the team"]
ver = ["Verify: you check every claim", "Verify: confirm the date and the source", "Verify: test with known values", "Verify: an LLM cannot observe for you", "Verify: never delegated to an LLM"]
kinds = ["ai", "neutral", "sheet", "neutral", "you"]
for i in range(5):
    d.box(cxs[i], 14, cw, 70, heads[i], "", kinds[i], hs=15)
    d.box(cxs[i], 100, cw, 90, "Example", ex_[i], "white", hs=13, bs=13)
    d.box(cxs[i], 206, cw, 120, "", tool[i], "white", bs=13)
    d.box(cxs[i], 342, cw, 100, "", ver[i], "white", bs=13)
    d.arrow([(cxs[i] + cw / 2, 84), (cxs[i] + cw / 2, 100)])
d.text(470, 480, "Some tasks combine operations. Identify each one so you know what to verify.", 13, False, "middle", "#374151", True)
D[d.name] = d

# ---------- Deterministic vs probabilistic ----------
d = Diagram("deterministic-vs-probabilistic", 940, 560, "Deterministic and probabilistic processes",
            "A formula gives the same output each time. An LLM samples tokens and can give different outputs.")
d.band(0, 8, 940, 190, "Deterministic: a spreadsheet formula")
d.box(30, 60, 190, 110, "Input", "Opportunities: 10\nCorrect: 4", "neutral")
d.box(285, 60, 230, 110, "Fixed rule", "=E2/D2", "sheet")
d.box(580, 60, 150, 110, "Output", "0.4", "sheet")
d.box(775, 60, 140, 110, "Run it again", "0.4 every time", "white", dashed=True)
d.arrow([(220, 115), (285, 115)]); d.arrow([(515, 115), (580, 115)]); d.arrow([(730, 115), (775, 115)])
d.band(0, 215, 940, 335, "Probabilistic: an LLM generating a response")
d.box(30, 262, 150, 110, "Same prompt", "Exact same text, new chat", "neutral")
d.box(225, 262, 230, 110, "Model assigns probabilities", "to many possible next tokens", "ai")
d.box(500, 262, 210, 110, "System picks one", "A weighted random choice", "ai")
d.box(755, 262, 160, 110, "Repeat", "The chosen token joins the context; the cycle continues", "ai", bs=12)
d.arrow([(180, 317), (225, 317)]); d.arrow([(455, 317), (500, 317)]); d.arrow([(710, 317), (755, 317)])
d.arrow([(835, 372), (835, 405), (435, 405), (435, 430)], "until the response ends", False, 640, 397)
d.arrow([(740, 405), (740, 430)])
d.box(330, 430, 210, 90, "Run 1: Response A", "", "white", hs=14)
d.box(570, 430, 340, 90, "Run 2: Response B", "Often similar to A, but not identical", "white", hs=14, bs=13)
D[d.name] = d

# ---------- Temperature ----------
d = Diagram("temperature-effect", 940, 470, "Effect of temperature on the choice of the next word",
            "Illustrative bar charts of next-token probabilities at low and higher temperature.")
def panel(x0, title, vals, kind_fill):
    d.band(x0, 10, 450, 390, title)
    names = ["“plateau”", "“variable”", "“growth”", "other words"]
    for i, (n, v) in enumerate(zip(names, vals)):
        y = 70 + i * 80
        d._t(x0 + 20, y + 24, n, 14, True, "start")
        bw_ = 2.6 * v
        d.raw(f'<rect x="{x0+150}" y="{y}" width="{bw_:.0f}" height="34" rx="4" fill="{kind_fill}" stroke="#1D4E9E" stroke-width="2"/>')
        d._t(x0 + 150 + bw_ + 8, y + 24, f"{v}%", 14, True, "start")
panel(10, "Low temperature (near 0)", [85, 10, 4, 1], "#DBEAFE")
panel(480, "Higher temperature", [40, 30, 20, 10], "#DBEAFE")
d.text(470, 424, "Illustrative numbers only. Lower temperature: the model almost always picks the top choice.", 13, False, "middle", "#374151", True)
d.text(470, 446, "Higher temperature: the choice is spread more widely, so responses vary more.", 13, False, "middle", "#374151", True)
D[d.name] = d

# ---------- Experiment workflow ----------
d = Diagram("experiment-workflow", 940, 430, "Experiment 7.1 workflow",
            "Eight steps from clean setup to discussion.")
W = 205
xs = [10 + i * 225 for i in range(4)]
rows = [("1. Prepare a clean test", "Turn off memory. Record tool details. Paste the master prompt into your record.", "you"),
        ("2. Run 1 in Tool A", "New chat. Paste the prompt. Copy the full response into your record.", "ai"),
        ("3. Delete the chat", "Or close a temporary chat, so Run 2 starts with no earlier conversation.", "you"),
        ("4. Run 2 in Tool A", "New chat. Paste the same prompt from your record. Copy the response.", "ai"),
        ("5. Compare Run 1 and Run 2", "Fill in the comparison table: numbers, label, limitations, questions.", "you"),
        ("6. Check the arithmetic", "Calculate the values in a spreadsheet and mark every mismatch.", "sheet"),
        ("7. Run 3 in Tool B", "A different company’s tool. Same prompt, new chat. Copy the response.", "ai"),
        ("8. Discuss", "What changed, what agreed, and what has actually been verified?", "you")]
for i, (h, b, k) in enumerate(rows):
    r, c = divmod(i, 4)
    d.box(xs[c], 20 + r * 190, W, 150, h, b, k, bs=12)
for r in range(2):
    for c in range(3):
        d.arrow([(xs[c] + W, 95 + r * 190), (xs[c + 1], 95 + r * 190)])
d.arrow([(xs[3] + W / 2, 170), (xs[3] + W / 2, 195), (xs[0] + W / 2, 195), (xs[0] + W / 2, 210)])
d.legend(10, 395, [("you", "Your step"), ("ai", "AI tool run"), ("sheet", "Spreadsheet step")])
D[d.name] = d

if __name__ == "__main__":  # run via build_diagrams.py to build everything
    for k, v in D.items():
        v.save(OUT); print("saved", k)
