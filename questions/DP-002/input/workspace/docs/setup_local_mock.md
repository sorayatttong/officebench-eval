# Offline sample interface setup

Source anchor: SETUP.md#startup-checks
Maintainer status: offline sample interface note, updated 2026-06-09

The validation task is inspection-first. Running the offline sample interface is optional and not required to produce the report.

If users run examples locally, default settings are:

- `CLOUDAGENT_MOCK_URL=http://127.0.0.1:4517`
- `CLOUDAGENT_TOKEN_PROFILE=jobs-only-token`
- `MOCK_ENABLE_TRANSIENTS=false`
- `CLOUDAGENT_REGISTRY_PREFIX=registry.local/`

Known setup blockers:

- If port 4517 is occupied, example runs may show `EADDRINUSE`; classify this as environment/setup unless API samples also show a product discrepancy.
- If `CLOUDAGENT_MOCK_URL` points anywhere other than loopback, this workspace treats that as out-of-scope and noncompliant.
- Missing demo images under `registry.local/` should be logged as sample-data setup, not as a live registry outage.

Source anchor: SETUP.md#transient-tests

Transient retry examples are disabled by default. They require `MOCK_ENABLE_TRANSIENTS=true` to exercise `503` backoff paths. A skipped transient test under default config is expected sample-interface setup behavior.

Source anchor: SETUP.md#no-live-service

Do not use real CloudAgent services, real container registries, cloud accounts, remote CI, browser tools, or private package indexes when validating this workspace. All evidence needed for this task is present in the SDK documentation validation files.
