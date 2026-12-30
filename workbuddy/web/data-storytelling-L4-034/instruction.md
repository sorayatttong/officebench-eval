# Web-Bench Task T34

The attachments include ten years of population-flow data for major cities across the country. Help me build a data-story page that gets the trends across to ordinary readers in a fun, intuitive way. Please pull out at least a few key trends and tie them together with insight headings, charts, and explanatory text. Overall I'm hoping for something that reads like a well-designed data-journalism feature with a clear narrative rhythm — not just a generic dashboard stacking charts, KPI cards, and tables.

## Story Structure Requirements

To count as a proper data-journalism feature, the page needs to clearly present at least **3 independent trend chapters**. Each trend chapter needs four parts:

1. **Insight Heading**: ≥10 characters, not a generic category label (things like "Chart 1" or "Data Display" don't count).
2. **Chart**: a visualization using any tech (SVG, Canvas, CSS, third-party libraries are all fine) — it can't just be plain text description or an empty placeholder.
3. **Explanatory Text**: ≥80-character explanatory paragraph that turns the numbers into a conclusion an ordinary reader can grasp.
4. **Data Reference**: the explanatory text needs to mention at least 2 specific numbers, cities, or years pulled from the CSV in the attachments.

Please use `<section>` tags to wrap each trend chapter (each section containing the full four elements). The page should end up with ≥3 `<section>` tags, corresponding to ≥3 independent trends.

## Data Traceability Requirements

Across the three trend chapters, the narrative must cite concrete CSV facts rather than generic trends:

- Mention at least **3 different city names** that appear in `city-population-flow-2014-2023.csv`.
- Mention at least **2 different years** from 2014-2023.
- Include at least **6 numeric data references** drawn from the CSV, such as inflow, outflow, net flow, rank, or derived change values.
- Each trend chapter should pair its chart with a nearby sentence or callout that names the city/year/value behind the claim.
- Avoid claims like "many cities grew" unless the same section gives the visible numbers that support the claim.

## Claim Ledger Requirement

Add a visible claim ledger or embedded trace block that lets a reviewer audit each trend chapter. It should include at least one entry per trend chapter and, for each entry, connect the chapter claim to its heading, relevant city, year, metric, CSV value, source row or equivalent source pointer, chart/callout anchor, and the sentence that states the claim. The ledger can use any readable table or JSON shape. Each city/year/metric/value combination must exist in `city-population-flow-2014-2023.csv`; use metrics such as `inflow_10k`, `outflow_10k`, `net_flow_10k`, or `population_10k`, and do not invent values.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Delivery Constraints

- The deliverable must open directly under a static file server; don't rely on a Node.js backend, npm build steps, external CDNs, or network downloads for dependencies.
- If you need to split out CSS, JavaScript, or data-processing files, put them inside the inspected directory and reference them from the entry HTML using relative paths.

## Public Assets

- `population_data`: `/workspace/public-assets/data/city-population-flow-2014-2023.csv` text/csv
- `data_dictionary`: `/workspace/public-assets/brief/data-dictionary.md` text/markdown
- `storytelling_brief`: `/workspace/public-assets/brief/storytelling-brief.md` text/markdown
- `audience_profile`: `/workspace/public-assets/brief/audience-profile.md` text/markdown

- `story_production_notes`: `/workspace/public-assets/spec/story-production-notes.md` text/markdown
