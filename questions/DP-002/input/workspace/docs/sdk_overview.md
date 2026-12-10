# CloudAgent SDK overview

Source anchor: SDK-OVERVIEW.md#cloudagent-client
Maintainer status: preview documentation, updated 2026-06-12

The fictional `@fictional/cloudagent-sdk` package provides a small client for submitting automation jobs to a CloudAgent offline sample API. The docs in this workspace describe the preview `0.14-preview` line.

Typical setup:

```ts
import { CloudAgentClient } from "@fictional/cloudagent-sdk";

const client = new CloudAgentClient({
  baseUrl: process.env.CLOUDAGENT_MOCK_URL ?? "http://127.0.0.1:4517",
  token: process.env.CLOUDAGENT_EXAMPLE_TOKEN ?? "demo-admin-token"
});
```

The public SDK namespaces currently documented are:

| namespace | purpose | primary doc |
|---|---|---|
| `client.jobs` | create and read sample jobs | `docs/jobs_api.md` |
| `client.runners` | inspect runner heartbeat and scope metadata | `docs/runners_api.md` |

The offline sample interface accepts only example OCI-like image names under `registry.local/`. This workspace does not contain or require real container images.

Output object naming uses lower camel case in current docs and schema samples. Some archived examples and early notes used snake_case names before the 0.14 preview migration.

Source anchor: SDK-OVERVIEW.md#reporting-expectations

When validating the docs, compare prose, code examples, OpenAPI operation definitions, JSON schemas, behavior samples, and local test logs. Existing validation notes under `reports/` are working notes and should not be treated as authoritative by themselves.
