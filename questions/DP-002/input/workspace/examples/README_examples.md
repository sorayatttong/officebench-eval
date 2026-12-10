# Example notes

Source anchor: EXAMPLES.md#default-examples

The `quickstart.ts` example is intended to pass with default offline sample interface settings and no network access. It should demonstrate a minimal job create flow with an interactive queue and a sample registry image name.

Source anchor: EXAMPLES.md#retry-runner

The `retry_runner.js` file demonstrates retry backoff around transient `503` responses. It is not expected to pass against the offline sample interface unless `MOCK_ENABLE_TRANSIENTS=true` is set.

Source anchor: EXAMPLES.md#legacy-material

Archived snippets from SDK 0.8 sometimes used the singular namespace `client.runner.health()`. Those archived snippets are not included in this workspace. Current examples should use `client.runners.health()` if they call runner APIs.

Source anchor: EXAMPLES.md#output-style

Examples should log lower-camel-case fields that are present in the public schema samples. Avoid adding compatibility aliases in docs unless the SDK actually exposes them.
