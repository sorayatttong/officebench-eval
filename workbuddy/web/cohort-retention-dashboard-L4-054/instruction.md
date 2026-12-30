# Web-Bench Task T54

The attachments contain retention data by signup week and active week. Please build a cohort dashboard where the trends are visible — ideally with a heatmap, a trend summary, and segment filtering.


## Calculation Reviewability

Make the retention math reviewable from the dashboard. Include a compact calculation note, embedded structured data, or adjacent JSON/table that explains how the CSV is parsed into cohort cells, segment-filtered rows, trend summary numbers, legend/tooltip values, and visual encoding. Use concrete cohort weeks, signup channels, percentages, and source filenames where useful, but do not rely on a fixed artifact name or fixed JSON schema.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/chart.html` (declared as `environment/submission/chart.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime Asset Packaging Requirement

The final `/workspace/submission/chart.html` will be served as a static file from its output directory. Treat `/workspace/public-assets` as an input location for build-time authoring, not as a runtime URL base for the delivered page. If the page needs the CSV after load, copy it next to the delivered page, for example `/workspace/submission/data/cohort-retention.csv`, and reference it with a relative URL such as `./data/cohort-retention.csv`; alternatively inline the parsed CSV data into the page. Do not fetch `../public-assets/...`, `/workspace/public-assets/...`, `/app/public-assets/...`, or external URLs from the final page.

## Public Assets

- `cohort_csv`: `/workspace/public-assets/data/cohort-retention.csv` text/csv
- `metric_definitions`: `/workspace/public-assets/spec/metric-definitions.md` text/markdown
- `retention_chart_product_notes`: `/workspace/public-assets/spec/retention-chart-product-notes.md` text/markdown
