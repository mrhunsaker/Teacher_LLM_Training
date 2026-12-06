from diagram_lib import *
import os
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "images"))
D = {}

# ---------- E/I/U/X ----------
d = Diagram("eiux-method", 940, 440, "The evidence, inference, unknown, unsupported method",
            "Each important statement is sorted into one of four categories, each with a required action.")
d.box(220, 12, 500, 56, "Each important statement in an AI response", "", "neutral", hs=15)
cols = [("E: Evidence", "Explicitly present in the supplied information or a verified source.", "Keep it. Be able to point to the source.", "sheet"),
        ("I: Inference", "An interpretation or hypothesis that may be useful but needs review.", "Label it as a hypothesis. Review it before relying on it.", "ai"),
        ("U: Unknown", "Not established by the available information.", "Leave it open. Ask, observe, or assess.", "you"),
        ("X: Unsupported or error", "Invented, contradicted, or stated with unjustified certainty.", "Remove or correct it before any use.", "stop")]
cw = 215
for i, (h, b, a, k) in enumerate(cols):
    x = 10 + i * 232
    d.box(x, 120, cw, 150, h, b, k, bs=13)
    d.box(x, 300, cw, 100, "Action", a, "white", hs=13, bs=13)
    d.arrow([(470, 68), (470, 94), (x + cw / 2, 94), (x + cw / 2, 120)])
    d.arrow([(x + cw / 2, 270), (x + cw / 2, 300)])
D[d.name] = d

# ---------- Six-step review ----------
d = Diagram("six-step-review", 940, 560, "The six-step review sequence",
            "Six review steps, ending in one of four decisions.")
W = 280
xs = [10, 330, 650]
steps = [("1. Scope", "Does the response answer only the task requested? Did it cross a stop condition?"),
         ("2. Evidence", "Which statements are supported by the prompt, observations, raw data, or verified sources?"),
         ("3. Accuracy", "Are calculations, citations, dates, product details, and policy claims correct?"),
         ("4. Fit", "Does it fit this learner, task, setting, access needs, and instructional purpose?"),
         ("5. Accessibility and privacy", "Is it usable with access technologies, and was the information handled in an approved way?"),
         ("6. Decision", "Choose one outcome and record why.")]
for i, (h, b) in enumerate(steps):
    r, c = divmod(i, 3)
    d.box(xs[c], 20 + r * 160, W, 130, h, b, "you" if i == 5 else "neutral")
for r in range(2):
    for c in range(2):
        d.arrow([(xs[c] + W, 85 + r * 160), (xs[c + 1], 85 + r * 160)])
d.arrow([(xs[2] + W / 2, 150), (xs[2] + W / 2, 170), (xs[0] + W / 2, 170), (xs[0] + W / 2, 180)])
outs = [("Retain", "Use as is.", "sheet"), ("Revise", "Fix specific problems.", "ai"), ("Reject", "Do not use it.", "stop"), ("Gather more evidence", "Not enough to decide.", "you")]
for i, (h, b, k) in enumerate(outs):
    x = 10 + i * 232
    d.box(x, 400, 215, 90, h, b, k, bs=13)
    d.arrow([(xs[2] + W / 2, 310), (xs[2] + W / 2, 355), (x + 107, 355), (x + 107, 400)]) if False else None
d.arrow([(790, 310), (790, 355), (117, 355), (117, 400)])
d.arrow([(790, 355), (349, 355), (349, 400)])
d.arrow([(790, 355), (581, 355), (581, 400)])
d.arrow([(790, 355), (813, 355), (813, 400)])
d.text(470, 520, "Record the reason for the decision.", 14, True, "middle", "#374151")
D[d.name] = d

# ---------- Capstone ----------
d = Diagram("capstone-parts", 940, 340, "The five parts of the independent capstone",
            "Five parts in sequence: plan, refine, build, verify, and professional judgment.")
parts = [("Part 1: Plan and prompt", "Write a bounded prompt with one task, supplied facts, prohibited decisions, output structure, and a stop condition.", "you"),
         ("Part 2: Refine and inspect", "List supplied facts, hypotheses, and unknowns. Mark at least five unsupported claims.", "you"),
         ("Part 3: Build", "Create one practical artifact, such as a data sheet or observation guide.", "you"),
         ("Part 4: Refine and verify", "Check arithmetic, comparability, and accessibility. Revise at least one part.", "sheet"),
         ("Part 5: Professional judgment", "Say what can and cannot be concluded, and what must not be delegated to AI.", "you")]
bw = 172
for i, (h, b, k) in enumerate(parts):
    x = 10 + i * 186
    d.box(x, 20, bw, 230, h, b, k, bs=12)
    if i < 4:
        d.arrow([(x + bw, 135), (x + 186, 135)])
d.legend(10, 285, [("you", "Your work"), ("sheet", "Verification")])
D[d.name] = d

# ---------- Before you paste ----------
d = Diagram("before-you-paste", 940, 700, "Before you enter information into an AI tool",
            "A decision flow: approval, minimum information, removing identifiers, then reviewing the output.")
d.box(20, 20, 420, 90, "Has the district approved this specific tool and account type for this information?", "", "you", hs=14)
d.box(560, 20, 360, 90, "STOP", "Use fictional data or an approved internal workflow.", "stop")
d.arrow([(440, 65), (560, 65)], "No", False, 500, 57)
d.box(20, 170, 420, 90, "Can the task be done with fictional or less detailed information?", "", "you", hs=14)
d.arrow([(230, 110), (230, 170)], "Yes", False, 240, 144, lanchor="start")
d.box(560, 170, 360, 90, "Use fictional or less detailed information", "", "sheet")
d.arrow([(440, 215), (560, 215)], "Yes", False, 500, 207)
d.box(20, 320, 420, 100, "Have you removed names, IDs, birth dates, addresses, photos, recordings, and details that could identify a learner in combination?", "", "you", hs=13)
d.arrow([(230, 260), (230, 320)], "No", False, 240, 294, lanchor="start")
d.box(560, 320, 360, 100, "Remove them first", "A name alone is not the only identifier. Combinations can identify a person.", "stop", bs=12)
d.arrow([(440, 370), (560, 370)], "No", False, 500, 362)
d.box(20, 480, 420, 80, "Provide only the minimum information needed", "", "neutral", hs=14)
d.arrow([(230, 420), (230, 480)], "Yes", False, 240, 454, lanchor="start")
d.box(20, 600, 900, 80, "After you receive output", "Check for identifying details the model repeated or inferred. Verify factual, legal, technical, and mathematical claims. Save only reviewed work in a district-approved location.", "ai", bs=13)
d.arrow([(230, 560), (230, 600)])
D[d.name] = d

if __name__ == "__main__":  # run via build_diagrams.py to build everything
    for k, v in D.items():
        v.save(OUT); print("saved", k)
