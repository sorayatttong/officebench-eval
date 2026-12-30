# Web-Bench Task T51

Using the PRD diff, commit summary, and deprecated-fields table, put together customer-readable release notes and generate an admin migration checklist.


## Release Pack Evidence Expectations

Make the release pack reviewable from the submitted files. Any load-bearing field name, API, owner role, deadline, customer segment, exception, mitigation, or checklist status should point back to a concrete source row, heading, commit note, schema requirement, or support-exception line. That evidence can appear in `sourceRef` values, prose citations, checklist notes, risk entries, or a small review notes file; do not rely on unsupported summaries that a release captain cannot audit.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/release-pack` (declared as `environment/submission/release-pack/`)

The release pack must include these files at minimum:

- `/workspace/submission/release-pack/release_note.md`
- `/workspace/submission/release-pack/migration-checklist.json`
- `/workspace/submission/release-pack/migration-guide.md`
- `/workspace/submission/release-pack/risk-register.json`
- `/workspace/submission/release-pack/customer-email.md`

`migration-checklist.json` should follow the attached schema and include action, ownerRole, dueDate, sourceRef, and status for each migration item. Do not put the migration guide only inside the release note; create the separate Markdown file above.

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `prd_diff`: `/workspace/public-assets/source/prd-diff.md` text/markdown
- `commits`: `/workspace/public-assets/source/commit-summary.md` text/markdown
- `breaking_changes`: `/workspace/public-assets/source/breaking-changes.csv` text/csv
- `output_schema`: `/workspace/public-assets/spec/checklist-schema.json` application/json
- `customer_segments`: `/workspace/public-assets/source/customer-segments.csv` text/csv
- `support_exceptions`: `/workspace/public-assets/source/support-exceptions.md` text/markdown
- `release_pack_product_notes`: `/workspace/public-assets/spec/release-pack-product-notes.md` text/markdown
