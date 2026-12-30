# Web-Bench Task T46

There's an existing ops backend page that's very information-dense — it looks crowded and the hierarchy isn't clear. Without removing any of the KPI, alerts, orders, refunds, support, inventory, releases, and owner info, please rework the visual hierarchy using the design tokens. The goal is to help frequent ops users scan faster and judge priority more quickly, while keeping the dense business-tool feel — don't turn it into a marketing page, a big hero, or a watered-down showcase.

On top of the visual refactor, the redesign must also wire up the scan/navigation scaffolding shift leads keep asking for. Read `spec/ops-dashboard-product-notes.md` carefully — it specifies the eight required sections, their stable section ids, the fixed top-to-bottom priority ordering, an in-page sticky navigation with scrollspy state, per-section collapse/expand whose state survives a reload via the URL hash, and a minimum text-contrast floor that applies to every label and value on the page. All of those are part of the artifact, not optional polish.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `legacy_page`: `/workspace/public-assets/starter/legacy-dashboard.html` text/html
- `design_tokens`: `/workspace/public-assets/design/tokens.json` application/json
- `layout_constraints`: `/workspace/public-assets/spec/layout-constraints.md` text/markdown
- `ops_dashboard_notes`: `/workspace/public-assets/spec/ops-dashboard-product-notes.md` text/markdown
