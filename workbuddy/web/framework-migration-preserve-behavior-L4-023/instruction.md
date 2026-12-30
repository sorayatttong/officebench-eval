# Web-Bench Task T23

Convert the structured professional document into a real Word document. The analysts need an editable `.docx` that keeps the source outline, tables, equations, footnotes, table of contents, and house styles intact enough for downstream editing and review. The output should open cleanly in Word/LibreOffice and remain inspectable as normal OOXML.


## DOCX Fidelity Companion Notes

Include a reviewable companion note as `/workspace/submission/companion-format-ledger.json` alongside `output.docx`. It should help reviewers trace the important conversion decisions for heading styles, table topology, footnotes, equations, ToC order, custom styles, and style-mapping choices back to the bundled source document and style notes. Use concrete source element labels, target DOCX parts or sections, expected and observed format facts, and decision notes rather than generic claims.

This companion note is not a substitute for the real Word document or `word-structure.json`; it is the audit trail that makes the conversion reviewable without manually unpacking every OOXML part.

## Output

Create the required artifacts inside `/workspace`:

- `/workspace/submission/output.docx` (declared as `environment/submission/output.docx`)
- `/workspace/submission/word-structure.json` (declared as `environment/submission/word-structure.json`)
- `/workspace/submission/companion-format-ledger.json` (declared as `environment/submission/companion-format-ledger.json`)

Do not place the final answer only in chat; write the runnable artifact files.

## Format requirements

1. Equations should be editable Word equation objects, not just plain text that looks like a formula.
2. Include a Word Table of Contents whose visible entries follow the source heading order.
3. Preserve source footnotes as Word-native footnotes with the same visible numbering.
4. Use the `T23-Migration` style family from the style-mapping notes for title, heading, body, caption, and equation treatments.
5. Preserve table structure and any merged-cell topology from the source document.
6. Companion `word-structure.json` should summarize, at minimum:
   - `equations`: list of `{index, omml_present: true, source_id}`
   - `footnotes`: list of `{label, word_footnote_id}`
   - `merged_cells`: `{gridSpan_count, vMerge_count}`
   - `toc`: ordered list of heading titles mirroring the ToC field
   - `custom_style_set`: `"T23-Migration"`

## Public Assets

- `source-document-html`: `/workspace/public-assets/source_docs/source.html` html
- `document-structure`: `/workspace/public-assets/source_docs/document-structure.json` json
- `style-mapping-notes`: `/workspace/public-assets/instructions/style-mapping.md` markdown
