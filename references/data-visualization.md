# Data Visualization

Use this file when the user provides CSV, Excel, statistical data, tables, experiment results, formulas, or asks for chart polishing.

## Principles

- Every chart must support a slide-level claim.
- Keep chart source data, cleaning code, plotting code, and rendered outputs in the task workspace.
- Use native PowerPoint charts for simple editable bar, line, pie, and scatter charts.
- Use Python/Matplotlib for polished scientific figures, multi-panel figures, dense annotations, heatmaps, distributions, error bars, and formula-adjacent visuals.
- Export PPT-ready PNG plus PDF/SVG when useful. Insert without changing aspect ratio.
- Use Chinese chart titles, Chinese axis labels, and Chinese captions unless the user asks for English.

## Recommended Workflow

1. Save raw files under `data/raw/`.
2. Save processed data under `data/processed/`.
3. Record each chart's claim and source in `planning/figure-plan.md`.
4. Generate chart files under `figures/<chart-name>/outputs/`.
5. Insert charts into PPTX and verify labels remain readable in slide previews.

## Visual Style

- Use clean axes, direct labels, minimal grid lines, and restrained color.
- Use SCUT red only for emphasis, not every element.
- Avoid crowded legends; prefer direct annotations when the chart is small.
- Keep figure captions short and useful.
