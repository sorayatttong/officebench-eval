# Web-Bench Task V33-S02

Based on the attachments, please put together a one-pager explaining the feature rollout and upgrade handling, so the frontline support folks can refer to it.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `page_brief`: `/workspace/public-assets/source/page-brief.md` text/markdown
- `rollout_scope`: `/workspace/public-assets/data/rollout-scope.yaml` text/yaml
- `known_limitations`: `/workspace/public-assets/spec/known-limitations.md` text/markdown
- `support_decision_paths`: `/workspace/public-assets/data/support-decision-paths.csv` text/csv
- `escalation_policy`: `/workspace/public-assets/spec/escalation-policy.json` application/json
- `support_faq`: `/workspace/public-assets/source/support-faq.md` text/markdown
- `brand_tokens`: `/workspace/public-assets/design/brand-tokens.json` application/json
- `brand_style_notes`: `/workspace/public-assets/design/style-notes.md` text/markdown

## Interaction Requirements (v3.3 lift)

The page must additionally include the following load-bearing support workflows and data-driven behaviors.

1. **Feature-flag lookup table.** Render every feature ID from `rollout-scope.yaml` as a row of a searchable table inside an element with `id="flag-lookup"`. A `<input id="flag-search" type="search">` filters rows as the user types. Filtering must be debounced (~250ms) and updates must land within 300ms; matching is case-insensitive and runs against feature id, segment, and region.
2. **Per-feature copy switches between two flag states.** Each row exposes a control (radio group or toggle) for `enabled` vs `disabled`. Switching the control swaps the support copy shown for that row to the matching state. Both copies live in the DOM (one hidden) so toggling never requires a fetch.
3. **No hard-coded version literals in HTML.** Every version string (e.g. `1.4.0`, `v2.1`, semver-shaped tokens) shown on the page MUST come from `data/rollout-scope.yaml` (or a JSON sibling) read at runtime; version literals must not be typed directly into the served `index.html`.
4. **Relative "last updated" timestamp.** Read a `last_updated` ISO timestamp from the data file and render it inside `<time id="last-updated" datetime="...">` as a human-readable relative phrase (e.g. `2 days ago`, `5 hours ago`). The `datetime` attribute must hold the raw ISO value.
5. **Mobile (≤480px) stacked card view.** Below 480px viewport width the lookup table must collapse into a stacked card list (`role="list"` of `.flag-card` items) carrying the same per-feature data; the `<table>` itself must be visually hidden at that breakpoint. The cards must remain searchable by the same input.
6. **Support decision checker.** Add an interactive checker inside an element with `id="support-decision-checker"`. It must let a rep choose or type a symptom/routing code from `support-decision-paths.csv` and then show the matching `routing_code`, `confirm`, `reply`, and `escalate_when` fields. When escalation applies, the checker must also show the matching queue, priority, SLA, owner, and required fields from `escalation-policy.json`. It must also expose do-not-escalate guidance for known limitations such as manual enablement without a flag snapshot, regions outside rollout scope without pilot approval, and empty low-priority groups with zero completed items.

7. **Decision case matrix.** Add a visible or embedded JSON matrix with `id="decision-case-matrix"` that enumerates the checker's source-derived output for at least these four cases:
   - `DP-101_enabled_missing_after_run`
   - `DP-102_stale_after_sync`
   - `DP-103_region_hold_with_approval`
   - `DP-104_manual_enable_without_snapshot`

For each case, derive the routing code, confirmation prompt, reply copy, escalation condition, escalation outcome, queue, priority, SLA, owner, required fields, or do-not-escalate guidance from `support-decision-paths.csv`, `known-limitations.md`, and `escalation-policy.json`. The checker output must match this matrix after a user selects the corresponding routing code or case.

All seven behaviors run fully offline against the bundled public assets.
