# Web-Bench Task T11

Based on the API failure samples, QA repro notes, state matrix, and regression queries in the attachments, please build a search-suggest page. When the search API returns an HTML error page or other failure, the page should stay usable and clearly distinguish "no results" from "error" so users do not mistakenly think there are no matches.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Delivery Constraints

- The deliverable must be openable directly under a static file server. Don't rely on a Node.js backend, npm build steps, external CDNs, or fetching dependencies over the network.
- If you need to split out CSS, JavaScript, or data files, place them inside the inspected directory and reference them with relative paths from the entry HTML.

## Public Assets

- `incident_ticket`: `/workspace/public-assets/brief/incident-ticket.md` markdown
- `failed_html_response`: `/workspace/public-assets/fixtures/search-suggest-502.html` html
- `search_failure_trace`: `/workspace/public-assets/fixtures/search-suggest-failure.json` json
- `regression_queries`: `/workspace/public-assets/fixtures/regression-queries.json` json
- `ui_state_matrix`: `/workspace/public-assets/repro/ui-state-matrix.csv` csv
- `dom_state_summaries`: `/workspace/public-assets/repro/dom-state-summaries.json` json
- `product_notes`: `/workspace/public-assets/spec/product-notes.md` markdown
