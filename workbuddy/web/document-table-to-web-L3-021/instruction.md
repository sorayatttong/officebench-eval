# Web-Bench Task T21

Could you turn the HTML snapshot in the attachments into clean Markdown? This is for a docs migration workflow, so the result needs to preserve the article structure and source meaning rather than summarizing or rewriting it. Please also produce a small transformation ledger (`delta.json`) that lets a reviewer connect each non-trivial conversion choice back to the source.


## Transformation Traceability

Keep `/workspace/submission/delta.json` concrete enough for review and include a readable trace section in `output.md`. The trace should connect non-trivial conversion choices back to the source HTML and resource map: tables, code blocks, inline-code clusters, media notes, removed boilerplate, definition lists, blockquotes, mapped images, and kbd spans when present. Use source line ranges or stable source elements and target Markdown locations where useful, but do not rely on a fixed row schema.

## Output

Create the required artifacts inside `/workspace`:

- `/workspace/submission/output.md` (declared as `environment/submission/output.md`) - the converted document.
- `/workspace/submission/delta.json` (declared as `environment/submission/delta.json`) - the transformation ledger.

Do not place the final answer only in chat; write the runnable artifact files.

## Conversion expectations

1. Start `output.md` with a compact YAML frontmatter block declaring the source, the policy you chose for `<kbd>` spans, the policy you chose for definition lists, and how the file was generated.
2. Keep the article body in source order with a single top-level title and the original subsection hierarchy. Remove site chrome such as navigation, breadcrumbs, promo blocks, theme/search controls, and footer feedback.
3. Convert source tables to readable GFM tables without losing headers, rows, captions, or span semantics. For cells that span multiple rows or columns, flatten the meaning into a rectangular Markdown table rather than dropping a slot.
4. Convert fenced samples and inline code into Markdown code syntax. Apply any `<kbd>` policy consistently across the document.
5. Preserve text-first media descriptions from the resource map as prose. Only emit Markdown image syntax for resources that are actually mapped to a file.
6. Preserve definition-list and blockquote structure in a consistent Markdown or HTML-passthrough style when those elements appear in the source.
7. Keep `delta.json` concrete enough for review: it should enumerate each transformed source element that needed a structural decision, with source and target line ranges that point to the relevant snippets.

## Public Assets

- `source-html`: `/workspace/public-assets/source_docs/source.html` html
- `resource-map`: `/workspace/public-assets/source_docs/resource-map.json` json
- `markdown-style-guide`: `/workspace/public-assets/instructions/markdown-style.md` markdown
