# Web-Bench Task T25

There's CSV data in the attachments. Please use the Price column to build a Histogram + KDE chart that shows the price distribution clearly, with readable axes and a legend.

The deliverable must meet the following structural requirements:

1. **Side-by-side sub-axes.** The chart panel must contain two histogram sub-axes laid out side-by-side, one drawn with `n=20` bins and one with `n=50` bins, so the reader can compare bin-count effects. Both must share the same Price dataset.
2. **KDE bandwidth rule cited.** The KDE curve overlaid on each sub-axis must use a bandwidth selected by a named rule. Pick one of `Silverman's rule`, `Scott's rule`, or `cross-validation`, and print the rule name (verbatim) visibly on the chart (e.g. caption or sub-axis subtitle).
3. **Statistical summary box.** A visible summary panel must show `mean`, `median`, `standard deviation` (or `std`), and `IQR`, each computed from the Price column and rounded to 2 decimal places.
4. **Distinct visual encodings.** Histogram bars and the KDE curve must use clearly different visual encodings (different fill / stroke color / line style); neither may be invisible against the panel background.
5. **Axis labels include units.** X-axis label must include the price unit (e.g. `Price (USD)` or `Price (USD per gallon)`); Y-axis label must read `Density` (or `Frequency` with explicit normalization noted).
6. **Companion JSON.** The page must also produce `environment/submission/chart-summary.json` containing the computed statistics so reviewers can audit the values against the CSV without OCR. Required top-level keys: `mean`, `median`, `std`, `iqr`, `n`, `bandwidth_rule`, `bin_counts` (an array, e.g. `[20, 50]`). All numeric values rounded to 2 decimal places.


## Distribution Calculation Notes

Include reviewable calculation notes as an adjacent JSON file, an embedded JSON block in `chart.html`, or a clearly labeled table near the chart. The notes should let a reviewer trace the CSV row count, binning choices, KDE bandwidth, summary statistics, axis ranges/labels/units, and `chart-summary.json` values back to the Price column.

These notes are not a substitute for the chart or `chart-summary.json`; they are there so reviewers can audit the calculations without OCR or reverse-engineering the drawing.

## Output

Create the required artifacts inside `/workspace`. The required output paths are:

- `/workspace/submission/chart.html` (declared as `environment/submission/chart.html`)
- `/workspace/submission/chart-summary.json` (declared as `environment/submission/chart-summary.json`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Delivery Constraints

- The deliverable must open directly under a static file server; don't rely on a Node.js backend, npm build steps, external CDNs, or network downloads for dependencies.
- If you need to split out CSS, JavaScript, or data-processing files, put them inside the inspected directory and reference them from the entry HTML using relative paths.

## Public Assets

- `price-csv`: `/workspace/public-assets/data/prices.csv` csv
- `histogram-kde-spec`: `/workspace/public-assets/instructions/histogram-kde-spec.md` markdown
- `style-tokens`: `/workspace/public-assets/spec/style-tokens.json` json
