# Web-Bench Task T24

Please change this grouped bar chart into a stacked bar, add quarterly total labels, drop the error bars, and tidy up the legend.

Use the attached CSV as the chart's data source or as an explicit data table that drives the rendered SVG/HTML. Segment heights and quarterly total labels should come from the same data path, so changing a row in the source data would update the visible stack and its total together rather than requiring separate hand edits.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/chart.html` (declared as `environment/submission/chart.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `source-chart`: `/workspace/public-assets/source_chart/source-chart.xml` xml_source
- `edit-brief`: `/workspace/public-assets/instructions/edit-brief.md` markdown
- `source-data`: `/workspace/public-assets/data/chart-data.csv` csv
- `target-chart-spec`: `/workspace/public-assets/spec/target-chart-spec.json` json
- `chart-production-notes`: `/workspace/public-assets/spec/chart-production-notes.md` markdown
