# Jobs API

Source anchor: JOBS-API.md#submit-job
Status: maintained; last editorial pass 2026-05-14

The CloudAgent SDK creates a job with `client.jobs.create()`.

```ts
const job = await client.jobs.create({
  queue: "interactive",
  image: "registry.local/cloudagent/demo-worker:1.2",
  command: ["node", "task.js"],
  timeoutSeconds: 120
});
```

Documented request fields:

| field | required | notes |
|---|---:|---|
| `queue` | yes | `interactive`, `batch`, or `gpu-small` |
| `image` | yes | OCI image reference. The offline sample interface accepts only `registry.local/...` names. |
| `command` | yes | array of strings |
| `timeoutSeconds` | no | default is 300; values above 900 are rejected |
| `metadata.labels` | no | up to 16 string pairs |

Expected response: `201 Created` with `jobId`, `status`, `createdAt`, and `runnerRef`.

> Note: Older beta clients used `runner_id`; current examples should use `runnerRef`.

Source anchor: JOBS-API.md#read-job

Read a job by id with `client.jobs.get(jobId)`. The offline sample interface maps this call to `GET /v1/jobs/{jobId}` and returns the same lower-camel-case response shape as job creation.

Common statuses:

- `queued`: accepted but not started
- `running`: started by a runner
- `completed`: finished successfully
- `failed`: finished with a non-zero process result

Source anchor: JOBS-API.md#error-handling

The SDK maps validation failures to `CloudAgentApiError`. For job creation, `400` can indicate unknown queue, image prefix outside the local registry, empty command, or timeout above the configured limit. `401` indicates a missing or malformed bearer token placeholder.
