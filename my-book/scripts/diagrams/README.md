# Diagram generator

These scripts produce every diagram in the course as an SVG (editable source) and a PNG (used in the lessons, because the PDF build cannot embed SVG reliably). Running them rewrites `my-book/src/images/`.

## Run

```
python -m pip install -r my-book/scripts/diagrams/requirements.txt
python my-book/scripts/diagrams/build_diagrams.py
```

Requirements: Python 3, Pillow, CairoSVG, and the DejaVu Sans font. CairoSVG needs the Cairo graphics library (included on most Linux systems; on macOS use `brew install cairo`; on Windows install a GTK or Cairo runtime). If the font is not found, set `DIAGRAM_FONT_DIR` to the folder that contains `DejaVuSans.ttf` and `DejaVuSans-Bold.ttf`.

## Files

| File | Purpose |
|---|---|
| `diagram_lib.py` | Drawing helpers: `Diagram`, `box`, `band`, `arrow`, `legend`, `text`. Wraps text to fit and raises an error if text overflows a box. |
| `make_foundations.py` | Course roadmap, design cycle, six-part prompt, prompt interview, data-collection pipeline |
| `make_tools_and_concepts.py` | Workbook data flow, data-to-decision pipeline, email triage, operation chooser, deterministic vs probabilistic, temperature effect, experiment workflow |
| `make_review_and_privacy.py` | E/I/U/X method, six-step review, capstone parts, before-you-paste decision flow |
| `build_diagrams.py` | Runs all three modules and saves every diagram |

## Where each diagram is used

| Image file | Lesson |
|---|---|
| `course-roadmap` | Course map and assessment plan |
| `design-cycle`, `six-part-prompt`, `prompt-interview` | Module 1 |
| `data-collection-pipeline` | Module 3 |
| `workbook-data-flow` | Module 4 |
| `data-to-decision` | Module 5 |
| `email-triage-flow` | Module 6 |
| `operation-chooser`, `experiment-workflow`, `deterministic-vs-probabilistic`, `temperature-effect` | Module 7 |
| `eiux-method` | Module 8 |
| `six-step-review` | Module 9 |
| `capstone-parts` | Module 10 |
| `before-you-paste` | Responsible use and implementation |

## Change or add a diagram

1. Edit the matching `make_*.py` file. A diagram is a `Diagram(name, width, height, title, desc)` followed by `box(...)` and `arrow(...)` calls. Add it to the module's `D` dictionary.
2. Run `build_diagrams.py`.
3. Open the PNG and check that nothing overlaps or is cut off.
4. In the lesson Markdown, reference the image and write **both** of these:
   - **Alt text:** one or two sentences naming the diagram type, its main parts, and that a full description follows.
   - **A text description** directly under the image that gives all of the information in the diagram, in reading order, as a list or short paragraphs.

   Every existing diagram follows this pattern. Do not rely on color alone: put the meaning in the box text.

Box colors used: amber for your steps, blue for model steps, green for spreadsheet or verified steps, red for stops and boundaries, purple for assessments, gray for neutral items.

## Notes

- The `title` and `desc` arguments become the SVG `<title>` and `<desc>` elements, which helps if you open an SVG directly. The PNG that readers see gets its alt text from the Markdown.
- The temperature chart uses invented, illustrative numbers and is labeled that way.
