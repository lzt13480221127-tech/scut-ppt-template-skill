---
name: scut-ppt-template
description: "Create editable South China University of Technology / SCUT / 华南理工大学 / 华工 style academic PowerPoint decks and course reports from DOCX, PDF, notes, outlines, datasets, course materials, research papers, draft slides, or existing PPTX. Use when the user asks for 华工, 华南理工, SCUT, school-branded PPT, course report, academic report slides, thesis defense, group meeting, seminar deck, report-to-PPT conversion, formula-heavy slides, reproducible charts, speaker notes, preserving user edits, or generating editable PPTX/PDF deliverables."
---

# SCUT PPT Template

Create editable 华南理工大学 / 华工 style academic PPTX decks and course reports from user materials. Preserve user-provided templates, user-edited slides, formulas, charts, data files, and revision intent.

This skill does not include official SCUT logos by default. Prefer user-provided or authorized logo/template assets in `assets/logos/` and `assets/templates/`; do not redraw official marks with image generation.

## Quick Start

1. Create a task workspace:
   ```bash
   python scripts/create_workspace.py ./my-scut-deck --profile course-presentation
   ```
2. Put source materials in the task workspace:
   - `source/`: DOCX, PDF, Markdown, notes, datasets, or existing PPTX.
   - `assets/templates/`: user-provided 华工 PPT templates.
   - `assets/logos/`: authorized SCUT logos, college marks, lab logos, or project marks.
   - `data/raw/`: CSV, Excel, statistical tables, or raw computation data.
3. Read the source fully and identify the actual task: report, PPT, or report plus PPT.
4. If a PPT is requested, read [references/template-selection.md](references/template-selection.md) and choose a style.
5. If the task is a course report or formula-heavy academic work, read [references/prompt-rules-summary.md](references/prompt-rules-summary.md).
6. For revisions, read [references/revision-safety.md](references/revision-safety.md) before editing any existing deck.
7. Generate native editable slides: text boxes, shapes, tables, charts, diagrams, and notes. Use full-slide images only for charts/formulas that would otherwise break in WPS or PowerPoint.
8. Render previews, inspect every slide, fix overflow, then deliver the new versioned PPTX.

## Core Workflow

1. Extract title, audience, course/topic, deadline, required deliverables, and source sections.
2. Build the report logic first when the topic requires calculation, derivation, literature, or case analysis.
3. Convert the report into a slide claim spine: one clear claim per slide.
4. Map every claim to a proof object: formula, computation path, chart, table, case evidence, literature point, matrix, or comparison.
5. Keep each slide in a closed loop: problem, method, calculation/visual evidence, interpretation.
6. Apply the selected SCUT style system from [references/style-system.md](references/style-system.md).
7. Generate speaker notes when requested or when the deck is intended for live presentation; see [references/speaker-notes.md](references/speaker-notes.md).
8. Save reproducible data/code for charts and calculations in the workspace.
9. Run quality gates from [references/quality-gates.md](references/quality-gates.md).

## Default Structure For Course PPT

Use this structure unless the user supplies a stronger outline:

1. Cover: topic, subtitle, presenter, date only; do not put the core conclusion on the cover.
2. Agenda: write from the actual slide structure; add agenda links if the authoring tool supports them.
3. Method framework: definitions, concept boundaries, feasibility, and analysis route.
4. Case or task analysis: problem interpretation and solution path.
5. Computation and visualization: formula path, data processing, chart/table evidence, result interpretation.
6. Innovative extension: literature, external methodology, algorithm, or cross-case insight when material supports it.
7. Integrated conclusion: separate calculation, explanation, and decision implications.
8. Closing: use `感谢指正！ / Thank you for your comments!`

## Report Rules

When producing a report or using a report as the PPT foundation:

- Use formal academic language; remove task-instruction phrasing and conversational filler.
- Do not provide only results. Include formula, derivation logic, substituted values, calculation process, and conclusion.
- Use Chinese figure/table titles, axis labels, and captions.
- Use Chinese Songti for report Chinese text when generating Word/PDF; use Times New Roman for English and numbers.
- Use `[num]` citation markers as superscript-style references where the output format allows.
- Indent report body paragraphs by two Chinese characters; do not indent heading lines.

## Formula, Chart, And Table Rules

- Avoid broken LaTeX, mojibake, or English placeholder formula screenshots.
- Show formula paths clearly: original formula, derivation, substituted values, final result.
- For formulas that may break in WPS/PowerPoint, render a high-resolution formula image while keeping surrounding explanatory text editable.
- Use left explanation/right chart layout for chart slides when it fits the material.
- Put the slide conclusion near the bottom when the page contains dense calculation or chart evidence.
- Style tables cleanly: bold centered header, dark theme-color header with white text, alternating light rows, and enough surrounding explanation.
- Do not create data-only slides. Every table or chart must answer a visible analytical question.

## Revision Behavior

Always treat user edits as authoritative. When revising an existing PPTX, copy the newest user-edited deck to a timestamped new version first. Preserve:

- user-provided structure and slide order unless the user asks for restructuring
- manually inserted images and crops
- manually corrected text, notes, formulas, and data
- explicit style changes as persistent rules in `planning/revision-log.md`

## Resources

- [references/prompt-rules-summary.md](references/prompt-rules-summary.md): consolidated rules from the user's two course-report/PPT prompts.
- [references/template-selection.md](references/template-selection.md): SCUT style selection and template handling.
- [references/style-system.md](references/style-system.md): colors, typography, layouts, and SCUT visual defaults.
- [references/data-visualization.md](references/data-visualization.md): reproducible chart and scientific visualization rules.
- [references/revision-safety.md](references/revision-safety.md): non-destructive revision workflow.
- [references/speaker-notes.md](references/speaker-notes.md): speaker notes and script synchronization.
- [references/quality-gates.md](references/quality-gates.md): final verification checklist.
- `scripts/create_workspace.py`: creates a clean task workspace.
- `scripts/plot_style.py`: reusable Matplotlib styling helper for SCUT academic charts.
