# Web-Bench Task V33-S01

There's an existing SDK status page. Please extend it with a compatibility matrix that ships production-grade interaction: URL-encoded filter and expansion state, deep-linking with auto-scroll, keyboard navigation, an explicit empty-state, and markdown rendering of impact notes (see `spec/filter-and-disclosure-spec.md`).

## Acceptance highlights (observable behavior)

- Platform and support-status filter state encoded as URL search params such as `?platform=<value>&status=<value>`; changing either filter pushes a new history entry, and browser back/forward restores both filters and the visible count.
- Expandable row state persists across reload via URL search params (e.g. `?expanded=sdk-3_4_0-browser,sdk-3_2_1-node`) or `localStorage` under the stable key `t57.sdk-status.expanded`.
- Deep-link `?row=sdk-2_3_4&platform=android` (and any valid `row_id` + `platform`) selects the platform filter, expands the matching row, and scrolls it into view on initial load.
- If a deep link combines a valid `row` with a mismatching platform/status filter, the page must not show stale or empty results for the linked row. It should either adjust the filters so the linked row is visible or clear the row parameter and show a small visible note explaining the adjustment.
- The matrix must show a live risk summary for the current filtered view, with counts for low/medium/high risk and blocked/deprecated rows recomputed from the visible rows.
- Provide a share/copy-link control for the current matrix state. The copied or visibly exposed URL must include the current platform, status, and expanded-row state.
- Matrix supports keyboard navigation: ArrowDown / ArrowUp move focus between rows; Enter toggles the focused row's expansion.
- An empty filter result renders an explicit empty-state element with the text `No SDK matches your filter`.
- Impact descriptions render fenced markdown code blocks (` ``` `) inside the expanded panel as `<pre><code>` (markdown rendering, not raw text).


## Interaction Reviewability

Make the matrix behavior easy to audit from the page and shipped files. Include clear structured state, in-page diagnostics, or adjacent notes that connect filter expected counts, empty state, expanded note joins, URL platform/status encoding, reload persistence, deep links, mismatched-link handling, risk summary, copy-link state, keyboard navigation, and markdown rendering back to the bundled data. Use concrete row ids, query values, visible counts, and source filenames where useful, but do not rely on a fixed artifact name or fixed JSON schema.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `starter_status_page`: `/workspace/public-assets/starter/sdk-status-page-starter/` text/directory
- `compatibility_matrix`: `/workspace/public-assets/data/compatibility-matrix.json` application/json
- `version_impact_notes`: `/workspace/public-assets/spec/version-impact-notes.md` text/markdown
- `filter_and_disclosure_spec`: `/workspace/public-assets/spec/filter-and-disclosure-spec.md` text/markdown
- `preservation_requirements`: `/workspace/public-assets/spec/preservation-requirements.json` application/json
