# Web-Bench Task T05

Please build a Chrome web-clipper extension that can save the current page's title, link, and a summary of the selected text, with support for tags, notes, list view, and search. It should avoid saving the same page twice, and the sidebar should let you edit or delete saved entries.

## Implementation Requirements

Treat the bundled assets as the source of truth, not as examples:

- Persist clips under the storage shape described in `clip-storage-requirements.json`: `id`, `pageTitle`, `url`, `host`, trimmed `selectedText`, normalized `tags`, `note`, `createdAt`, and `updatedAt`.
- Use `clip-samples.json` to seed or validate list/search behavior. The sample ids `clip_longtext_001`, `clip_tags_002`, `clip_search_003`, and `clip_history_004` should remain recognizable in the UI or fixture data.
- Normalize tags using the sample rule: trim whitespace, drop empty values, and dedupe case-insensitively. The raw tag sample `[" Research ", "research", "", "Search", "search "]` should resolve to a non-duplicated tag set.
- Search and tag filters should compose by intersection. For example, the `quota` search fixture should find `clip_search_003`, while `research` should find both `clip_tags_002` and `clip_history_004`.
- Unsupported pages such as `file:///LocalResearch/notes.html` or browser-internal pages should show the supplied unsupported-page message and should not create a new clip, while historical clips such as `clip_history_004` remain visible/editable.

## Reviewability Requirement

Make the clip flow easy to audit from the extension package. Include clear in-code, in-page, or adjacent structured evidence that connects the replay in `clip-flow-replay.jsonl` and the search fixtures in `clip-samples.json` to the implemented save/search/delete/unsupported-page behavior. The evidence should let a reviewer confirm saved clip counts, normalized tags, visible/hidden clip ids, storage key/shape, and unsupported-page outcomes, but it does not need a fixed file name or fixed JSON schema.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/manifest.json` (declared as `environment/www/manifest.json`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `product_brief`: `/workspace/public-assets/spec/product-brief.md` text/markdown
- `manifest_template`: `/workspace/public-assets/spec/manifest-template.json` application/json
- `clip_storage_requirements`: `/workspace/public-assets/spec/clip-storage-requirements.json` application/json
- `permissions_matrix`: `/workspace/public-assets/policy/permissions-matrix.md` text/markdown
- `host_constraints`: `/workspace/public-assets/policy/host-constraints.md` text/markdown
- `clip_samples`: `/workspace/public-assets/fixtures/clip-samples.json` application/json
- `sidebar_wireframe`: `/workspace/public-assets/design/sidebar-wireframe.md` text/markdown
- `clip_flow_replay`: `/workspace/public-assets/replay/clip-flow-replay.jsonl` application/jsonl
