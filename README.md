# Special Education Professional Learning: Practical LLM Use

A ten-session professional-learning course for special education teachers, teachers of students with visual impairments (TVIs), teachers of deaf and hard-of-hearing students, school psychologists, speech-language pathologists (SLPs), occupational therapists (OTs), physical therapists (PTs), adapted physical education (APE) teachers, general education teachers, related-service providers, and classroom partners.

The course teaches bounded, privacy-conscious use of large language models (LLMs) and Microsoft 365 Copilot for educational planning, related-service workflows, IEP-related preparation, observation, progress monitoring, data review, and professional communication. Participants select one fictional case from a unified Buendía-family collection and use it throughout the course. All ten cases follow the same learning pathway. Case 1 (vision and access) is the default case; choose another if it better fits your professional role.

## What you need

- **A web browser** to read the book. The included GitHub Actions workflow publishes it to GitHub Pages; the address depends on your repository settings. You can also build it locally (see [Build and preview the mdBook](#build-and-preview-the-mdbook)).
- **A district-approved AI tool.** Participants without one can use the offline options in the practice labs. For [Experiment 7.1](my-book/src/09-ai-literacy-foundations.md#experiment-71-same-question-new-chat-different-answer) in Session 7, you need **two different chat-based AI tools from different companies** (for example, two of ChatGPT, Claude, Microsoft Copilot, or Gemini). The experiment uses only invented data.
- **A spreadsheet program** (Excel) for Sessions 4, 5, and 7.
- **A word processor** for your prompt log, evidence portfolio, and the Experiment 7.1 record.
- **No programming experience.** The scripts in this repository are for course authors, not participants.

**Time.** Sessions 1–6 and 8–10 take about 75–90 minutes each. Session 7 takes about 120–150 minutes because it includes Experiment 7.1. The full course is about 13–16 hours of planned learning activities.

## How to read the book

- **Callouts.** Colored boxes mark notes, tips, important requirements, warnings, and cautions. The legend is in [Getting Started](my-book/src/getting-started.md#how-to-read-the-callouts-in-this-course). Treat **Caution** boxes as stop-and-confirm points.
- **Diagrams.** Sixteen diagrams show the course roadmap, the Plan → Refine → Build → Refine cycle, the prompt, data, and email workflows, the Experiment 7.1 procedure, how deterministic and probabilistic processes differ, and the review and privacy decision flows. Each has alt text and a complete text description directly beneath it, so nothing depends on seeing the image.
- **Experiment 7.1.** In Session 7 you run the same data-interpretation prompt twice in one AI tool (deleting the chat between runs) and once in a second tool, then compare the responses and check the arithmetic in a spreadsheet. The experiment shows that chat-based AI tools do not give one fixed answer, and it introduces deterministic versus probabilistic inference.

## Start here

1. Read the [Course Overview](my-book/src/summary.md).
2. Follow the [Course Map and Assessment Plan](my-book/src/course-map-and-assessment-plan.md). It is the definitive ten-session sequence and assessment schedule.
3. Read [Getting Started](my-book/src/getting-started.md).
4. Select one role-relevant case from the [unified Buendía-family case collection](my-book/src/multidisciplinary-case-studies.md).
5. Complete the assessments at the times specified in the course map.
6. Use the [Final Special Education Capstone Workbook](my-book/src/08-final-workbook.md) and [Practical Competency Checklist](my-book/src/practical-competency-checklist.md) to organize and review your work.

## Ten-session curriculum map

| Session | Focus | Time | Participant evidence |
|---|---|---|---|
| 1 | Bounded prompting | 75–90 min | Prompt and revision |
| 2 | Plan, Refine, and brainstorm role-appropriate goals or targets | 75–90 min | Planning brief and candidate target options |
| 3 | Data collection and operational measurement | 75–90 min | Operational definition and aligned data tool |
| 4 | Excel progress monitoring | 75–90 min | Excel-ready tracker and verified data summary |
| 5 | Data-based decisions and refinement | 75–90 min | Data interpretation and next-step plan |
| 6 | Copilot email triage using simulated messages | 75–90 min | Advisory action report with source verification |
| 7 | AI literacy foundations, including Experiment 7.1 | 120–150 min | Explanation of model limits and tool selection; Experiment 7.1 comparison record |
| 8 | Misconceptions and failure analysis | 75–90 min | E/I/U/X annotation and revised prompt |
| 9 | Critical evaluation | 75–90 min | Verified claims, calculations, sources, accessibility, and privacy review |
| 10 | Independent performance capstone | 75–90 min | Artifact, verification record, reflection, and 0–3 capstone rubric |

Sessions 1–6 are detailed in the [Self-Directed Practice Guide](my-book/src/self-directed-practice-guide.md). Sessions 7–10 are detailed in the [AI Literacy Self-Study Guide](my-book/src/ai-literacy-self-study-guide.md). Together, these guides provide the complete independent learning pathway.

## Assessment schedule

- **Before Session 1:** Applied-course pre-assessment.
- **Before Session 7:** AI-literacy pre-assessment.
- **During Session 10:** Independent performance capstone.
- **After Session 10:** Both parallel post-assessments.

The [Course Map and Assessment Plan](my-book/src/course-map-and-assessment-plan.md) explains how to interpret the assessments and distinguish their scoring systems. The competency checklist uses item-level 0–2 ratings for formative self-review and optional peer review. The capstone uses a separate 0–3 domain rubric. Do not combine the scores.

## The instructional design cycle

The course is built around **Plan → Refine → Build → Refine**, not one-shot prompt generation:

1. **Plan:** Define one educational or related-service question, meaningful task, context, learner strengths, facts, and unknowns.
2. **Refine:** Use the LLM to surface assumptions, missing information, and questions. The professional narrows and approves the plan.
3. **Build:** Draft one bounded artifact, such as a task analysis, observation form, communication-access check, or data summary.
4. **Refine:** Test the artifact, review evidence and learner/staff feedback, and revise it.

The professional remains responsible for decisions within their role. AI does not diagnose, determine eligibility, interpret standardized assessments in place of qualified professionals, decide placement or services, make IEP-team decisions, or replace clinical, instructional, or school-psychology judgment.

## Selecting a case

Choose one of the ten fictional cases in the [unified Buendía-family case collection](my-book/src/multidisciplinary-case-studies.md): Úrsula (vision and access; the default case), José Arcadio (deaf and hard-of-hearing education), Aureliano (school psychology), Amaranta (speech-language pathology), Rebeca (mathematics reasoning), Arcadio (reading), Fernanda (occupational therapy), Petra (physical therapy), Melquíades (adaptive physical education), and Pilar (general-education Tier 3 reading intervention). These are alternatives, not ten required assignments. Use one case throughout the modules and workbook. Each case identifies known facts, unknowns, a bounded practice task, and professional boundaries.

## Participant and self-directed learning resources

- [Participant Lesson Handouts](my-book/src/participant-lesson-handouts.md)
- [Participant Pre- and Post-Assessment](my-book/src/participant-assessments.md)
- [AI Literacy and Misconception Assessment](my-book/src/ai-literacy-assessment.md)
- [Practical Competency Checklist](my-book/src/practical-competency-checklist.md)
- [Reusable Prompt Library](my-book/src/prompt-library.md)
- [Hands-on Practice Labs](my-book/src/practice-labs.md)
- [Privacy, Responsible Use, and District Implementation](my-book/src/responsible-use-and-implementation.md)
- [References and Further Learning](my-book/src/references.md)
- [Accessibility and Release QA Checklist](my-book/src/accessibility-and-release-checklist.md)

## Workbook and spreadsheet files

The [Final Special Education Capstone Workbook](my-book/src/08-final-workbook.md) is a text-based Markdown workbook within the course. It is not a separate Excel file. CSV files provide spreadsheet-ready practice data and templates:

- [Synthetic example progress-monitoring data](my-book/src/progress-monitoring-example.csv)
- [TVI data-collection template](my-book/src/tvi-data-collection-template.csv) — vision-specific.
- [Classroom data-collection template](my-book/src/classroom-data-collection-template.csv) — adapt for other disciplines.
- [Improving progress dataset](my-book/src/datasets/improving-progress.csv)
- [Variable performance dataset](my-book/src/datasets/variable-performance.csv)
- [Possible plateau dataset](my-book/src/datasets/possible-plateau.csv)
- [Experiment 7.1 invented data](my-book/src/datasets/experiment-7-1-invented-data.csv) — the data used in the Session 7 experiment.

No standalone XLSX workbook is included in this repository.

## Important safeguards

- Use fictional or synthetic information for course practice. Removing a name alone does not establish de-identification.
- For real work, use only specifically district-approved tools and data workflows; follow privacy, retention, sharing, and reporting requirements.
- Do not infer functional vision, communication, behavior, cognition, literacy, independence, or educational need from a diagnosis, eligibility label, test score, acuity, grades, or device ownership alone.
- Distinguish independent from prompted performance. Define valid opportunities, operational measures, accommodations, communication modes, and task conditions.
- The greater-than-90%-across-three-sessions rule is a configurable training convention, not an IDEA or universal legal standard.
- LLM output and spreadsheet flags are aids, not authorities. Verify claims, calculations, and sources.
- Copilot email triage is advisory. Review original messages and deadlines; do not permit autonomous send, delete, archive, or commitments.
- A decision not to use AI is appropriate when risk, privacy, accessibility, or task value makes it unsuitable.

## Create or update participant documents

The editable Word documents are generated from Markdown source files.

1. Edit or add a source document in `my-book/handouts/markdown/`.
2. Use a descriptive filename ending in `.md`. Keep participant-facing language in the source file.
3. From the repository root, run:

       python -m pip install python-docx
       python my-book/handouts/scripts/build_handouts.py

4. The matching Word files are written to `my-book/handouts/docx/`. Open the DOCX files in Microsoft Word or a compatible editor to review layout, page breaks, tables, and print formatting before distribution.
5. Commit both the Markdown source and its generated DOCX. GitHub Actions also regenerates DOCX files when the source files or generator change.

The generator processes every Markdown file in `my-book/handouts/markdown/`. The handout index at `my-book/handouts/README.md` lists the participant-facing documents and download locations.

## Build and preview the mdBook

Install [mdBook](https://rust-lang.github.io/mdBook/) **version 0.5 or later** using the instructions for your operating system. Check with `mdbook --version`. Earlier versions do not render the callout boxes (`> [!NOTE]` and similar), which would appear as plain quoted text. The book configuration is `my-book/book.toml`; the navigation and chapter content are maintained in `my-book/src/SUMMARY.md` and `my-book/src/`.

From the repository root, run:

    cd my-book
    mdbook build

The local build output is written to `my-book/docs/`. To open a local preview in your browser, run:

    mdbook serve --open

Keep that terminal running while reviewing the book. mdBook serves a local preview and refreshes it when source files change. Stop the preview with Ctrl+C.

To return to the repository root after building, run `cd ..`. The GitHub Actions workflow at `.github/workflows/mdbook.yml` builds the published site from the same sources using `mdbook build --dest-dir docs/html` and deploys `my-book/docs/html` when changes are pushed to `main`. The generated HTML is an output; make content edits in `my-book/src/`, not in `my-book/docs/html/`. For first deployment, set repository Settings → Pages → Build and deployment → Source to GitHub Actions.


## Build the companion PDF

The repository includes Bash and PowerShell build entry points. The PDF build reads the chapter list and order directly from `my-book/docs/pandoc/pdf/src/SUMMARY.md`; add, remove, or reorder links there rather than editing a chapter list in the build scripts.

1. Copy `.env.example` to `.env` in the repository root.
2. Set `PANDOC_DATA_DIR` to the Pandoc data directory that contains the `templates/` folder. For example, on macOS this may be `/Users/your-user/.local/share/pandoc`.
3. Ensure the Eisvogel template is installed as `templates/eisvogel.latex` inside that directory.
4. Install Pandoc and XeLaTeX (or the PDF engine configured by `PDF_ENGINE`) and make their executables available on `PATH`.
5. Run `./mdbook_generate.sh` on macOS/Linux or `./mdbook_generate.ps1` in PowerShell.

The mdBook HTML output is built first, followed by `my-book/docs/pandoc/pdf/TeacherLLMTraining.pdf`. To build only the PDF, run `./pandoc_generate.sh` or `./pandoc_generate.ps1`. The local `.env` file is ignored by Git; commit configuration changes only to `.env.example`, never to `.env`.

The PDF sources in `my-book/docs/pandoc/pdf/src/` are Pandoc native-format documents despite their `.md` extensions, so the PDF script explicitly reads them with Pandoc's `native` reader.

## Accessibility and release checks

The course is text-first. Essential content is not conveyed only through images or color. Every diagram has alt text and a full text description directly beneath it. Tables should remain simple, and graph interpretation should have a text explanation. Before release, complete the [Accessibility and Release QA Checklist](my-book/src/accessibility-and-release-checklist.md). Verify internal links, rendered heading hierarchy, keyboard navigation, and representative content using the screen readers and access technologies used by participants. A successful mdBook build does not by itself establish accessibility; record the test environment and results.


## Repository layout

```text
my-book/
  book.toml               mdBook configuration
  custom.css              site styling
  src/                    all chapters, guides, datasets, and images (edit here)
    SUMMARY.md            navigation and chapter order
    images/               diagram PNGs (used in lessons) and SVGs (editable sources)
    datasets/             CSV practice datasets
    pdf-style.tex         LaTeX styling for the PDF, including callout boxes
  handouts/               Markdown sources, generated DOCX files, and the generator
  scripts/diagrams/       diagram generator scripts
  docs/                   generated output (HTML and PDF); do not edit by hand
mdbook_generate.sh/.ps1   build the book and the companion PDF
pandoc_generate.sh/.ps1   build only the PDF
canvas_api_full_curriculum_sync.py   export to Canvas (see CANVAS_EXPORT_README.md)
.github/workflows/        publish to GitHub Pages; regenerate handout DOCX files
```

## Authoring conventions

**Callouts.** Use mdBook's built-in blockquote syntax. The first line names the type, and the box content follows on lines that start with `>`:

```markdown
> [!WARNING]
> **Watch for scope creep.** If the model starts drafting goals before you asked, stop.
```

| Type | Use it for |
|---|---|
| `NOTE` | Background, context, or a clarification |
| `TIP` | A shortcut or a good practice |
| `IMPORTANT` | Something required to complete the activity correctly |
| `WARNING` | A common error or a risk to accuracy, scope, or privacy |
| `CAUTION` | A risk to a student, to privacy, or to a professional decision |

Only these five types exist, and they do not take custom titles, so begin the text with a bold lead-in instead. Leave a blank line before and after each callout, and do not place one directly against another blockquote.

**Figures.** Every diagram needs both of these in the lesson Markdown:

```markdown
![Short alt text: diagram type, main parts, and that a full description follows.](images/example.png)

*Figure 1.1. Caption.*

**Text description of Figure 1.1.** The full content of the diagram, in reading order, as a list or short paragraphs.
```

Put the meaning in the box text, not in color alone.

**Fictional data.** All students, observations, and data in the course are invented. Do not add real student information to the repository.

**Case references.** There are ten cases, and Case 1 (Úrsula, vision and access) is the default. If you add or remove a case, search for every count and case list (README, `summary.md`, `getting-started.md`, the course map, both guides, the labs, the capstone, and the handout workbook) so they stay consistent.

**Before you commit.**

1. Run `mdbook build` from `my-book/` and check for warnings.
2. Check that new internal links and anchors resolve. Heading anchors are the lowercased heading text with spaces turned into hyphens and punctuation removed.
3. If you edited a handout source, regenerate the DOCX files.
4. If you edited a diagram, regenerate the images (next section) and update the text description.

## Diagram generator

The diagrams are generated by scripts, so they can be edited and rebuilt consistently. The scripts write SVG (editable source) and PNG (used in the lessons, because the PDF build cannot embed SVG reliably) into `my-book/src/images/`.

    python -m pip install -r my-book/scripts/diagrams/requirements.txt
    python my-book/scripts/diagrams/build_diagrams.py

The scripts need Python 3, Pillow, CairoSVG (which needs the Cairo graphics library), and the DejaVu Sans font. See [the diagram generator README](my-book/scripts/diagrams/README.md) for the file list, which lesson uses each image, and how to add or change a diagram.

## Export to a learning management system

`canvas_api_full_curriculum_sync.py` can export the book as an IMS Common Cartridge package for Canvas without any credentials, or sync directly through the Canvas API. The recommended path is the offline export:

    python -m pip install markdown
    python canvas_api_full_curriculum_sync.py --export-imscc dist/curriculum.imscc

See [CANVAS_EXPORT_README.md](CANVAS_EXPORT_README.md) for both workflows.

## Troubleshooting

- **Callouts appear as plain quoted text.** Your mdBook is older than 0.5. Upgrade it.
- **Images are missing in the built book.** Confirm the files exist in `my-book/src/images/` and that the Markdown path is relative to the chapter (`images/name.png`).
- **Diagram text is cut off or fonts look wrong.** Install DejaVu Sans, or set `DIAGRAM_FONT_DIR` to the folder that holds it.
- **The PDF build fails.** Check `.env`, Pandoc, XeLaTeX, and the Eisvogel template as described in [Build the companion PDF](#build-the-companion-pdf).
- **The Word handouts did not update.** Run `python my-book/handouts/scripts/build_handouts.py` and commit both the Markdown source and the DOCX.
- **The "edit this page" link in the book returns a 404.** Check `edit-url-template` in `my-book/book.toml`.

## Standalone participant handouts

The participant handout collection is also distributed as **nine individual handouts plus one reusable session-close sheet**, each in two formats:

- [Handout index and download links](my-book/handouts/README.md) — complete file-by-file inventory.
- [Editable Word documents (DOCX)](my-book/handouts/docx/) — ready to open, edit, print, and distribute.
- [Individual Markdown source files](my-book/handouts/markdown/) — source files for generating other formats or tailoring materials.
- [Generation script](my-book/handouts/scripts/build_handouts.py) — regenerates the DOCX files from the Markdown sources.

The consolidated [Participant Lesson Handouts](my-book/src/participant-lesson-handouts.md) chapter remains in the mdBook. The standalone files are companion resources, not additional lessons. Markdown is the source of truth for the generated Word files; run `python my-book/handouts/scripts/build_handouts.py` from the repository root after editing a source file. GitHub Actions also regenerates DOCX files when handout sources or the generator change.
