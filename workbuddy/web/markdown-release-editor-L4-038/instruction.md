# Web-Bench Task T38

I want to build a release-note editor — write Markdown on the left, live preview on the right, with support for inserting templates, checking required sections, and exporting both the Markdown and a structured summary.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

The editor must support these workflows:

- Load the provided draft and insert the full release template with eight required sections.
- Show concrete missing-section warnings for the current Markdown.
- Render a readable preview that updates after editing.
- Generate/export both the current Markdown and a summary JSON matching `summary-schema.json`.
- Validate all three scenarios from `scenario-matrix.json`, deriving distinct `missingSections` and `riskLevel` results from the content and risk rules rather than from fixed labels.
- Persist the edited draft or selected scenario in localStorage and restore it after page reload.

## Public Assets

- `release_template`: `/workspace/public-assets/templates/release-template.md` text/markdown
- `required_sections`: `/workspace/public-assets/spec/required-sections.json` application/json
- `draft`: `/workspace/public-assets/fixtures/draft.md` text/markdown
- `summary_schema`: `/workspace/public-assets/spec/summary-schema.json` application/json
- `scenario_matrix`: `/workspace/public-assets/fixtures/scenario-matrix.json` application/json
- `release_editor_notes`: `/workspace/public-assets/spec/release-editor-product-notes.md` text/markdown
