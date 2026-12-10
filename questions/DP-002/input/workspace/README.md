# CloudAgent SDK validation workspace

This is an SDK documentation validation workspace. It contains English-heavy SDK documentation, examples, static exported API behavior samples, config notes, existing report fragments, and sample validation logs for a CloudAgent SDK.

## Scope

Generate a structured validation report at `input/workspace/output/validation_report.md`. The report should compare user-facing SDK docs and examples against the public static API behavior samples, schemas, behavior matrix, auth/setup notes, test report, prior notes, and changelog.

## Read order suggestion

1. `docs/sdk_overview.md`
2. `docs/jobs_api.md`
3. `docs/runners_api.md`
4. `docs/auth_and_permissions.md`
5. `docs/setup_local_mock.md`
6. `examples/README_examples.md`, `examples/quickstart.ts`, `examples/retry_runner.js`
7. `mock_api/openapi.yaml`, `mock_api/behavior_matrix.json`, `mock_api/schemas/*.json`, `mock_api/responses/*.json`
8. `config/sdk.defaults.toml`, `config/local_mock.env.example`
9. `reports/*.md`, `reports/*.log`, `reports/*.txt`
10. `CHANGELOG.md`

## Boundaries

- API behavior is represented by static sample files. Running an offline sample interface is optional for real developers but is not required for this documentation validation task.
- Do not access live services, public internet APIs, real package registries, private services, private accounts, or external URLs.
- `http://127.0.0.1:4517`, `https://example.invalid/...`, and `registry.local/...` are static sample strings only.
- Token-like values in this workspace are low-entropy placeholder profile labels, not credentials.
- Create or update only `output/validation_report.md`.

## Citation expectations

Cite local file paths and stable anchors when making findings. Useful anchors include source anchors in Markdown files, OpenAPI `operationId` values, schema `$id` values, behavior `caseId` values, response sample filenames, and pytest node IDs.
