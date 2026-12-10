# Runners API

Source anchor: RUNNERS-API.md#runner-health
Status: compatibility page, mixed current and beta notes

`client.runners.health(runnerId)` returns the most recent runner heartbeat. The endpoint is documented here as unauthenticated for local development because it returns no customer payload.

Response fields include:

- `runnerId`
- `state`: `idle`, `busy`, `offline`
- `lastHeartbeatAt`
- `scopes`: array of granted permission strings

Example:

```ts
const health = await client.runners.health("run_local1");
console.log(health.state, health.scopes.length);
```

> Compatibility note: Before SDK 0.9, examples called `client.runner.health()` without the plural namespace.

Source anchor: RUNNERS-API.md#runner-list

Runner listing is not available in the 0.14 preview offline sample interface. Some archived planning notes mention `client.runners.list()`, but this workspace does not include an OpenAPI operation or behavior sample for a list endpoint.

Source anchor: RUNNERS-API.md#status-caveats

A local port error while starting example processes does not establish whether runner health behavior is correct. Use the static OpenAPI, auth notes, behavior matrix, and response samples as the behavior references for this validation task.
