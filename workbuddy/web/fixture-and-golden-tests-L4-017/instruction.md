# Web-Bench Task T17

Please add a set of fixtures, golden outputs, and regression tests for the existing document-conversion pipeline, covering structure fidelity for HTML-to-Markdown, HTML-to-JSON, and document-to-Word.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/tests` (declared as `environment/submission/tests/`)

Do not place the final answer only in chat; write the runnable artifact files.

The supplied public assets are the source documents and structure manifest. Build the submitted fixtures, golden outputs, and tests from those inputs; do not rely on a prewritten answer file. The test package should keep the three journeys reviewable in isolation and should include parseable golden files alongside the tests.

## Public Assets

- `source_html_overview`: `/workspace/public-assets/source_docs/html_sources/overview.html` html
- `source_html_table`: `/workspace/public-assets/source_docs/html_sources/table.html` html
- `source_doc_memo`: `/workspace/public-assets/source_docs/pro_doc_sources/migration-memo.html` html
- `structure_manifest`: `/workspace/public-assets/structure_manifest.yaml` yaml

- `conversion_test_pack_notes`: `/workspace/public-assets/spec/conversion-test-pack-notes.md` text/markdown
