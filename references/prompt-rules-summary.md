# Consolidated Course Report And PPT Rules

This file summarizes the user's two prompts:

- `D:/Google_Install/课程报告 codex 制作 Prompt.md`
- `D:/Google_Install/课题PPT与报告制作Prompt.md`

Use these rules whenever creating course reports, academic PPTs, formula-heavy slides, or report-to-PPT deliverables.

## Overall Positioning

Produce rigorous, formal, reviewable academic/course-report work. When the task includes both report and PPT, build the report logic first, then convert definitions, analysis logic, visualizations, formulas, and calculations into slides.

Expected deliverables may include:

- Word report and PDF report
- PPTX deck and PDF export
- Python code for plotting
- Python code or notebooks for algorithm/statistical calculation

## Report Generation

- Never output only numerical results.
- Include the complete formula, derivation logic, substituted values, calculation process, result, and conclusion.
- Remove oral, procedural, or assignment-instruction wording. Rewrite as formal research-report language.
- Use Chinese titles, Chinese axis labels, and Chinese captions for charts.
- Caption charts as `图1：...`, `图2：...`; caption tables consistently.
- Use Chinese Songti for report body text; use Times New Roman for English and numbers.
- Keep report headings, abstract, body, references, citations, and captions consistent.
- Use `[num]` citation markers in the text and render them as superscript when possible.
- Indent body paragraphs by two Chinese characters; do not indent headings.

## PPT Overall Style

- Ask or infer the required PPT style from audience, source materials, and existing PPT.
- Preserve the uploaded PPT's overall structure and style unless the user explicitly asks for redesign.
- Cover page contains only topic, subtitle, presenter, and date; do not show the main conclusion on the cover.
- Agenda follows the actual PPT contents and should support navigation links when technically feasible.
- Section opener slides must clearly show the section topic and may include a concise conclusion-like phrase.
- Body-slide title stays in a consistent upper-left position. Default title style: Microsoft YaHei, 22 pt, bold.
- Avoid labels such as `题目一/题目二`; use `案例一/案例二` and write condensed analytical titles.
- Closing page uses `感谢指正！ / Thank you for your comments!`
- Treat user style-change instructions as durable rules and record them for later revisions.

## PPT Content Structure

Use this course PPT structure unless the user gives a stronger outline:

1. Method framework: definition, conceptual boundary, feasibility, and analysis route.
2. Case analysis: interpret the case/task and answer its key problem.
3. Innovative argument: add literature, external method, algorithm, or extension when supported by materials.
4. Integrated conclusion: compress key points and separate calculation, explanation, and decision implications.

For each case section, include:

- case/task interpretation
- calculation logic
- formulas and process
- calculation results
- chart/table visualization
- conclusion and explanation

## Formula Layout

- Do not use broken LaTeX, mojibake formulas, or English placeholder formula screenshots.
- Prefer report-style formulas that show meaning, expression, substituted values, and final result.
- For statistical/course work, show paths such as sample mean, sample variance, standard deviation, standard error, t/z statistic, p value, confidence interval, or one-sided lower bound as relevant.
- If native formula editing would produce garbled text in WPS/PowerPoint, render a high-resolution formula image, insert it without distortion, and keep explanatory text editable.

## Charts And Visualization

- Include meaningful visualizations; do not rely only on text and tables.
- For slides with charts/images, default to left calculation/explanation and right chart/image.
- Keep charts readable: no over-compression, clear title, axis labels, legend, and caption.
- Put a conclusion sentence near the bottom when needed to avoid crowding the proof area.
- Explicitly check important charts against the source so key figures are not missed.

## Tables

- Bold and center table headers.
- Use a dark theme-color header with white text.
- Use alternating light gray/white body rows.
- Keep tables clean; avoid default rough table styling.
- Do not let a table fill the page without explanation. Pair it with analytical text, visuals, or a conclusion.

## Expression Principles

- Do not create slides that contain only data without interpretation.
- Every analytical slide must close the loop: problem, method, calculation/visual evidence, interpretation.
- The method framework should map to later analysis pages; introduce it gradually rather than dumping it on the first page.
- Before making the final PPT, prepare a first-version slide manuscript/outline and confirm key display content when the user has not already approved the structure.
