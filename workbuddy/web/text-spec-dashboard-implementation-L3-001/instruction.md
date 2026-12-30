# Web-Bench Task T01

I'd like to build a data analytics page. The attachments include the content, data, responsive constraints, and layout notes. Please turn them into a usable HTML/CSS/JS page that reads well on mobile too. Stick to the content and numbers in the attachments — no placeholder values. It would be nice to have a simple data switcher or filter so people can look at different time ranges or metrics.


## Interaction and Data Expectations

Treat the CSV-backed chart, KPI cards, supporting table/detail rows, and filter controls as one dashboard state. When a range or metric changes, the visible KPI summaries, chart geometry/labels, active control state, and table/detail evidence should update together from the same source rows. If a selected state has no matching rows, show a clear empty state and then recover cleanly when the user returns to a valid range without leaving stale metrics on screen.

Make at least one filter or search path capable of reaching a no-match state, and make the selected range or metric survive a reload or reopen through a URL parameter/hash, localStorage/sessionStorage, or an equivalent explicit state snapshot. The goal is that a reviewer can reproduce the current dashboard state without guessing what was clicked before.

On mobile, keep the same data story in a sensible reading order: header, KPI cards, chart, controls, then supporting evidence. The mobile version should not replace the chart or details with unrelated summary copy.


## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `dashboard_text_source`: `/workspace/public-assets/source/dashboard-content-transcript.md` text/markdown
- `dashboard_dom_outline`: `/workspace/public-assets/source/dashboard-dom-outline.json` application/json
- `layout_wireframe`: `/workspace/public-assets/source/layout-wireframe.md` text/markdown
- `dashboard_series`: `/workspace/public-assets/data/dashboard-series.csv` text/csv
- `responsive_constraints`: `/workspace/public-assets/spec/responsive-constraints.md` text/markdown
- `layout_requirements`: `/workspace/public-assets/spec/layout-requirements.md` text/markdown
