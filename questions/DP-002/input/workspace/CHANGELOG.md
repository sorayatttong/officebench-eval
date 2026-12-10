# CloudAgent SDK sample interface changelog

## 0.14-preview

- Renamed response property `runner_id` to `runnerRef` in job creation responses.
- Standardized job identifiers on `jobId` in public schemas and response samples.
- Added `runner:read` scope requirement to runner health endpoint in the offline sample interface.
- Kept `client.runners.health()` namespace stable; old `client.runner.health()` docs remain in archived examples only.
- Capped `timeoutSeconds` at 900 seconds for the offline sample interface.

## 0.13

- Added `timeoutSeconds` to job creation examples.
- Increased offline sample interface default timeout to 300 seconds.
- Added transient retry example behind `MOCK_ENABLE_TRANSIENTS=true`.

## 0.12

- Introduced placeholder token profile labels for docs and examples.
- Added local-only loopback setup notes for documentation validation.
