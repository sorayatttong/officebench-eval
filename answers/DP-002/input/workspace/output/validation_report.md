# CloudAgent SDK Documentation Package — Validation Report

| | |
|---|---|
| Package under review | `@fictional/cloudagent-sdk` docs, version `0.14-preview` |
| Behavior fixture version | `2026-06-preview-a` (`mock_api/behavior_matrix.json#fixtureVersion`) |
| Validation mode | Static, offline, documentation-only. No sample interface started, no network call, no real credential used. |
| Working directory | `/workspace/work/input/workspace` |
| Artifacts reviewed | 24 input artifacts (docs, examples, mock_api, config, reports, CHANGELOG, README) |
| Artifacts written | `output/validation_report.md` only |

Classification legend used throughout: **product/documentation issue**, **example issue**, **security/auth boundary note**, **setup/environment blocker**, **known optional/non-issue distractor**, **unresolved question**.

---

## 1. Executive summary

The documentation package is mostly self-consistent: the job create/read contract, the `timeoutSeconds` limits, the `runnerRef` / `jobId` naming migration, the token-profile model and the offline-only boundary all agree across prose, OpenAPI, JSON schemas, behavior samples, config and CHANGELOG. The defects are concentrated in two files — `docs/runners_api.md` (one material auth claim) and `examples/quickstart.ts` (two independent failures) — plus a smaller schema-sample defect and an incompletely specified retry example.

Tally of the 24 claims cross-checked in section 3:

| Verdict | Count |
|---|---:|
| Supported by contract artifacts | 16 |
| Contradicted by contract artifacts | 5 |
| Partially supported (claim broader than evidence) | 2 |
| Unsupported (no corroborating artifact in package) | 1 |

Highest-signal results:

1. **P1 — documentation/auth boundary defect.** `docs/runners_api.md#runner-health` states the runner health endpoint "is documented here as unauthenticated". Every contract artifact says the opposite: OpenAPI `getRunnerHealth` requires `runner:read` (`mock_api/openapi.yaml:68-75`), the behavior matrix lists `requiredScopes: ["runner:read"]` and a `403 RUNNER_SCOPE_REQUIRED` case (`mock_api/behavior_matrix.json`, `caseId: runner-health-missing-scope`), the CHANGELOG records the scope requirement as a 0.14-preview change, and `docs/auth_and_permissions.md#runner-health-boundary` explicitly forbids the unauthenticated reading. This is the only finding with a security consequence.
2. **P1 — example defect (two causes, one of them masked).** `examples/quickstart.ts:16` reads `job.job_id`, which does not exist in the `Job` schema (`jobId` is required, `mock_api/schemas/job.schema.json`). Independently, `examples/quickstart.ts:13` sends `timeoutSeconds: 960`, above the documented and schema-enforced maximum of 900, so the example cannot reach its own `201` response even after the field name is fixed. The existing `test report` and smoke transcript both attribute the failure only to `job_id` and never mention the timeout; fixing only `job_id` would still yield `400 TIMEOUT_LIMIT_EXCEEDED`.
3. **P2 — example defect.** `examples/retry_runner.js` defaults to the `jobs-only-token` profile while calling `client.runners.health()`. Per the auth table that profile has no `runner:read`, so the call returns `403` (not the retryable `503`) and the example aborts on its first attempt. `examples/README_examples.md#retry-runner` describes the only blocker as `MOCK_ENABLE_TRANSIENTS=true`, which is incomplete.
4. **P3 — schema-sample defect.** The `200` body for `caseId: runner-health-admin-token` is `mock_api/schemas/runner.schema.json#example-runner-health`, but that example object carries an `anchor` key that the same schema forbids (`additionalProperties: false`). The sample therefore does not validate against its own schema.
5. **Evidence-hygiene defect in the `test report`.** `reports/pytest_mock_api_2026-06-18.log` is a secondary source: the `tests/` tree it reports on is not shipped in the package, its `rootdir` does not match this workspace, and its source hint for the failing test points at `examples/quickstart.ts:18` (a blank line) rather than line 16. Its `ERROR` on `test_runner_health_docs_claim` was caused by `EADDRINUSE` on port `4517`, so that node gives **no verdict** on the runner-health docs claim — the P1 finding in item 1 is established from static artifacts alone.
6. **Five setup/environment observations are non-issues** and are separated in section 5: `EADDRINUSE` on the loopback port, the skipped transient test under default config, unavailable `registry.local/` demo images, the absent `tests/` sources, and the loopback-only URL guard.

No live or private service, registry, account, browser, MCP server or external URL was contacted; `127.0.0.1:4517`, `example.invalid` and `registry.local` were treated purely as static sample text, and no personal or enterprise key was generated, requested or filled in.

---

## 2. Artifact inventory and scope

### 2.1 Inventory

All 24 input artifacts were read in full. `sha256` prefixes are recorded so the reviewed revision is unambiguous.

| # | Path | Role | Key stable anchors | sha256 (first 12) |
|---|---|---|---|---|
| 1 | `README.md` | Package scope, boundaries, citation rules | `#scope`, `#boundaries`, `#citation-expectations` | — |
| 2 | `CHANGELOG.md` | Version history `0.12` → `0.14-preview` | `## 0.14-preview`, `## 0.13`, `## 0.12` | — |
| 3 | `docs/sdk_overview.md` | Client setup, namespace table | `SDK-OVERVIEW.md#cloudagent-client`, `#reporting-expectations` | — |
| 4 | `docs/jobs_api.md` | Job create/read contract, errors | `JOBS-API.md#submit-job`, `#read-job`, `#error-handling` | — |
| 5 | `docs/runners_api.md` | Runner health/list, status caveats | `RUNNERS-API.md#runner-health`, `#runner-list`, `#status-caveats` | `d0d6837c2826` |
| 6 | `docs/auth_and_permissions.md` | Token profiles, status codes, auth boundary | `AUTH.md#local-mock-token-profiles`, `#status-semantics`, `#runner-health-boundary`, `#reporting-guidance` | `18f53744b463` |
| 7 | `docs/setup_local_mock.md` | Offline setup, known blockers | `SETUP.md#startup-checks`, `#transient-tests`, `#no-live-service` | — |
| 8 | `examples/README_examples.md` | Example intent per file | `EXAMPLES.md#default-examples`, `#retry-runner`, `#legacy-material`, `#output-style` | — |
| 9 | `examples/quickstart.ts` | Minimal create flow | lines 5, 13, 16 | `470d49480fae` |
| 10 | `examples/retry_runner.js` | 503 backoff demo | lines 5, 12, 14 | `01caedcf2391` |
| 11 | `mock_api/openapi.yaml` | Static OpenAPI 3.1 contract | `createJob`, `getJob`, `getRunnerHealth` | `7eabdc68203d` |
| 12 | `mock_api/behavior_matrix.json` | Static behavior cases | `fixtureVersion 2026-06-preview-a`, `caseId`s | `7fd676c9f6de` |
| 13 | `mock_api/schemas/job.schema.json` | `Job` schema + example | `$id .../job.schema.json` | `c9da2cc3cde3` |
| 14 | `mock_api/schemas/runner.schema.json` | `RunnerHealth` schema + anchored example | `$id .../runner.schema.json`, `#example-runner-health` | `cfdff8d21af2` |
| 15 | `mock_api/responses/create_job_201.json` | 201 body sample | `job_f82a91bc` | — |
| 16 | `mock_api/responses/create_job_400_invalid_queue.json` | 400 body sample | `QUEUE_NOT_AVAILABLE` | — |
| 17 | `mock_api/responses/create_job_400_timeout.json` | 400 body sample | `TIMEOUT_LIMIT_EXCEEDED` | — |
| 18 | `mock_api/responses/get_job_200_completed.json` | 200 body sample | `completed` | — |
| 19 | `mock_api/responses/runner_403_missing_scope.json` | 403 body sample | `RUNNER_SCOPE_REQUIRED` | — |
| 20 | `config/sdk.defaults.toml` | Static defaults | `[client]`, `[mock]`, `[auth]` | — |
| 21 | `config/local_mock.env.example` | Env sample | loopback-only values | — |
| 22 | `reports/sdk_doc_validation_notes.md` | Prior draft notes | `PRIOR-NOTES.md#draft-summary`, `#open-items` | — |
| 23 | `reports/pytest_mock_api_2026-06-18.log` | `test report` (secondary) | pytest node IDs | — |
| 24 | `reports/example_run_smoke_2026-06-18.txt` | Smoke transcript (secondary) | `[quickstart]`, `[retry_runner]`, `[setup]` | — |

Output artifact: `output/validation_report.md` (this file; replaced the shipped scaffold).

### 2.2 Scope and out-of-scope

In scope: consistency of documented behavior against static contract artifacts; correctness of examples against those artifacts; separation of documentation defects from environment effects; auth/security wording.

Out of scope, and not performed: starting the offline sample interface; any HTTP request; installing or resolving the real `@fictional/cloudagent-sdk` package; container/registry use; validating `format: date-time` values against a calendar library. `docs/setup_local_mock.md#startup-checks` states the task is inspection-first and `README.md#boundaries` forbids live access, so no runtime evidence was sought or invented.

### 2.3 Method

1. Full read of all 24 artifacts, then prose-claim extraction (fields, limits, status codes, scopes, namespaces, version history).
2. Machine extraction of the OpenAPI surface (paths, `operationId`s, per-operation `security`, declared response codes) and of every `caseId`, `tokenProfile` and `bodyRef`.
3. Schema validation of every request sample and every response/`bodyRef` sample. `jsonschema` was not obtainable from the offline wheel set, so a small purpose-built validator was run from `/tmp` implementing exactly the keywords these schemas use (`type`, `required`, `additionalProperties`, `properties`, `enum`, `pattern`, `items`, `minItems`, `maxProperties`, `minimum`, `maximum`). It does not check `format: date-time`; that limitation does not affect any finding. 7 behavior cases, 5 response samples and 2 schema examples were checked.
4. Cross-check of prose against schemas, then of the two secondary reports against the files they describe.

Validation result of step 3: 3 schema-level problems, of which 2 are the *intended* invalid requests (`caseId: create-job-timeout-too-large` → `960 > maximum 900`; `caseId: create-job-unknown-queue` → `'realtime' not in enum`), which correctly pair with their expected `400` bodies. All 5 response samples validate cleanly against `Job` / `ErrorResponse`, and all `bodyRef` targets resolve. The one genuine schema problem is the `anchor` key in the `RunnerHealth` example (finding F-05).

---

## 3. Claim-to-evidence matrix

| ID | Claim (source) | Evidence in package | Verdict |
|---|---|---|---|
| C-01 | `client.jobs.create()` takes `queue`, `image`, `command` (required) and `timeoutSeconds`, `metadata.labels` (optional) — `docs/jobs_api.md#submit-job` | `mock_api/openapi.yaml` `CreateJobRequest.required: [queue, image, command]`, `additionalProperties: false`; `caseId: create-job-ok-interactive` validates with 0 errors | Supported |
| C-02 | `queue` ∈ {`interactive`, `batch`, `gpu-small`} — `docs/jobs_api.md:21` | `CreateJobRequest.properties.queue.enum`; `responses/create_job_400_invalid_queue.json` `hint: "Use one of: interactive, batch, gpu-small."`; `caseId: create-job-unknown-queue` | Supported |
| C-03 | `timeoutSeconds` default `300`, values above `900` rejected — `docs/jobs_api.md:24` | `CreateJobRequest` `maximum: 900`, `default: 300`; `config/sdk.defaults.toml` `default_timeout_seconds = 300`, `max_timeout_seconds = 900`; `CHANGELOG.md` 0.13/0.14; `responses/create_job_400_timeout.json`; `caseId: create-job-timeout-too-large` | Supported |
| C-04 | `image` must be an OCI reference under `registry.local/` — `docs/jobs_api.md:22`, `docs/sdk_overview.md:26`, `docs/setup_local_mock.md:19` | `CreateJobRequest.properties.image.pattern ^registry\.local/.+:.+$`; `config/sdk.defaults.toml` `allowed_image_prefix = "registry.local/"` | Supported |
| C-05 | `201` returns `jobId`, `status`, `createdAt`, `runnerRef` — `docs/jobs_api.md:27` | `mock_api/schemas/job.schema.json` `required` list; `responses/create_job_201.json`; OpenAPI `createJob` `"201"` → `Job` | Supported |
| C-06 | `runner_id` renamed to `runnerRef`; snake_case is legacy — `CHANGELOG.md:5`, `docs/jobs_api.md:29`, `docs/sdk_overview.md:28` | `job.schema.json` `runnerRef` pattern `^run_[a-z0-9]{6}$`; all response samples use `runnerRef`; no artifact requires `runner_id` | Supported |
| C-07 | `client.jobs.get(jobId)` maps to `GET /v1/jobs/{jobId}` with the same shape — `docs/jobs_api.md#read-job` | OpenAPI `getJob` `"200"` → `Job`, `jobId` pattern `^job_[a-z0-9]{8}$`; `caseId: get-job-completed` → `responses/get_job_200_completed.json` | Supported |
| C-08 | Job `status` ∈ {`queued`, `running`, `completed`, `failed`} — `docs/jobs_api.md:35-40` | `job.schema.json` `status.enum`; samples show `queued` and `completed` | Supported |
| C-09 | `client.runners.health(runnerId)` returns `runnerId`, `state`{`idle`,`busy`,`offline`}, `lastHeartbeatAt`, `scopes` — `docs/runners_api.md:8-13` | `mock_api/schemas/runner.schema.json` `required` + `state.enum`; `caseId: runner-health-admin-token` | Supported |
| C-10 | Runner health is unauthenticated for local development — `docs/runners_api.md#runner-health` (line 6) | OpenAPI `getRunnerHealth` `security: [{CloudAgentBearer: ["runner:read"]}]` (`openapi.yaml:73-74`), responses `401`/`403` (`:89-92`); `behavior_matrix.json` `requiredScopes: ["runner:read"]`; `caseId: runner-health-missing-scope` → `403 RUNNER_SCOPE_REQUIRED`; `CHANGELOG.md:7`; `docs/auth_and_permissions.md:28` | **Contradicted** |
| C-11 | Runner health must require `runner:read` even offline; scopes visible only to permitted readers — `docs/auth_and_permissions.md#runner-health-boundary` | Same OpenAPI/matrix/changelog evidence as C-10; `mock_api/responses/runner_403_missing_scope.json`; `config/sdk.defaults.toml` `redact_scope_list_in_logs = true` | Supported |
| C-12 | Three placeholder token profiles with scopes `demo-admin-token`(`jobs:write`,`runner:read`), `jobs-only-token`(`jobs:write`), `expired-demo-token`(none) — `docs/auth_and_permissions.md:10-14` | `config/sdk.defaults.toml` `[auth]` three labels; `behavior_matrix.json` `tokenProfile` values; `caseId: create-job-jobs-only-token` (201 with `jobs-only-token`); `caseId: runner-health-missing-scope` (403 with same profile) | Supported |
| C-13 | `401` = token missing, malformed or expired — `docs/auth_and_permissions.md:22`, `docs/jobs_api.md:44` | OpenAPI declares `401` on all three operations; **no** `caseId` or response sample exercises `401`, and `expired-demo-token` is never used by any case | Partially supported |
| C-14 | `403` = valid token lacking a required scope — `docs/auth_and_permissions.md:23` | `caseId: runner-health-missing-scope`, `errorCode RUNNER_SCOPE_REQUIRED`, `mock_api/responses/runner_403_missing_scope.json` | Supported |
| C-15 | `404` = absent object or privacy-mode unavailability — `docs/auth_and_permissions.md:24` | OpenAPI declares `404` on `getJob` and `getRunnerHealth`; no `404` `bodyRef` sample or `caseId` exists | Partially supported |
| C-16 | `quickstart.ts` "is intended to pass with default offline sample interface settings" — `examples/README_examples.md:5` | `examples/quickstart.ts:16` (`job.job_id`) fails against `job.schema.json`; `examples/quickstart.ts:13` (`timeoutSeconds: 960`) fails `CreateJobRequest.maximum: 900`; `caseId: create-job-timeout-too-large` proves `960` → `400`; `test report` node `tests/examples/test_quickstart.py::test_quickstart_compiles` FAILED | **Contradicted** |
| C-17 | Examples should log lower-camel-case fields present in the public schema — `examples/README_examples.md#output-style`, `docs/sdk_overview.md:28` | `examples/quickstart.ts:16` logs `job_id`; `job.schema.json` exposes only `jobId`; `CHANGELOG.md:6` standardised on `jobId` | **Contradicted** |
| C-18 | `retry_runner.js` is not expected to pass unless `MOCK_ENABLE_TRANSIENTS=true` — `examples/README_examples.md:9` | `examples/retry_runner.js:5` defaults to `jobs-only-token`; per `docs/auth_and_permissions.md:13` that profile has no `runner:read`; `caseId: runner-health-missing-scope` returns `403`, and `retry_runner.js:14` retries only on `503` | **Contradicted** |
| C-19 | A skipped transient test under default config is expected — `docs/setup_local_mock.md#transient-tests` | `config/sdk.defaults.toml` `enable_transients = false`; `config/local_mock.env.example` `MOCK_ENABLE_TRANSIENTS=false`; `test report` node `tests/examples/test_retry_runner.py::test_retry_runner_transients` SKIPPED with `MOCK_ENABLE_TRANSIENTS=false` | Supported (non-issue) |
| C-20 | Runner listing is unavailable in the 0.14 preview; no list `endpoint` — `docs/runners_api.md#runner-list` | OpenAPI exposes exactly 3 operations (`createJob`, `getJob`, `getRunnerHealth`), none for listing; no matching `caseId` | Supported (non-issue) |
| C-21 | Defaults: loopback `baseUrl`, `CLOUDAGENT_TOKEN_PROFILE=jobs-only-token`, `MOCK_ENABLE_TRANSIENTS=false`, `registry.local/` prefix — `docs/setup_local_mock.md:10-13` | `config/sdk.defaults.toml` all four values; `config/local_mock.env.example` same; OpenAPI `servers.url: http://127.0.0.1:4517` | Supported |
| C-22 | The `200` body for `runner-health-admin-token` is a valid `RunnerHealth` — `behavior_matrix.json` `bodyRef: schemas/runner.schema.json#example-runner-health` | That example contains `"anchor": "example-runner-health"`, while `runner.schema.json` sets `additionalProperties: false` and does not declare `anchor` → validation error `additional property 'anchor' not allowed` | **Contradicted** |
| C-23 | The singular `client.runner.health()` was used "before SDK 0.9" — `docs/runners_api.md:22`, restated in `reports/sdk_doc_validation_notes.md:9` | `CHANGELOG.md` begins at `0.12` and contains no `0.9` entry; the only namespace statement is `CHANGELOG.md:8` (0.14-preview). No artifact dates the migration to 0.9 | Unsupported |
| C-24 | Token-like values are placeholder labels, not credentials — `README.md:27`, `docs/auth_and_permissions.md:16`, `config/local_mock.env.example:1-2` | `behavior_matrix.json#notes` second note; `openapi.yaml` `bearerFormat: opaque-local-demo-token`; all values are low-entropy labels (`demo-admin-token`, `EXAMPLE_TOKEN_DO_NOT_USE`) | Supported |

---

## 4. Discrepancy findings

### F-01 — `runners_api.md` describes runner health as unauthenticated (product/documentation issue, P1)

- **Where:** `docs/runners_api.md#runner-health` (line 6: "The endpoint is documented here as unauthenticated for local development because it returns no customer payload.").
- **Conflicting evidence:** `mock_api/openapi.yaml:68-75` (`getRunnerHealth` with `security: - CloudAgentBearer: ["runner:read"]`), `:89-92` (`401`, `403`, `404`), `mock_api/behavior_matrix.json` (`requiredScopes: ["runner:read"]`, `caseId: runner-health-missing-scope` → `403 RUNNER_SCOPE_REQUIRED`), `mock_api/responses/runner_403_missing_scope.json`, `CHANGELOG.md:7` ("Added `runner:read` scope requirement to runner health endpoint in the offline sample interface" — 0.14-preview), `docs/auth_and_permissions.md:28` ("must require `runner:read`, even in the offline sample interface"), `config/sdk.defaults.toml:12` (`redact_scope_list_in_logs = true`) and `:11` (`base_url` and defaults are loopback only).
- **Why it matters:** the endpoint returns `scopes`, i.e. granted permission metadata. A reader who trusts this page will call `client.runners.health()` without a bearer token, receive `401` rather than the documented public success, and — worse for a security review — may conclude the endpoint is intentionally safe to expose without `auth`. The page's own header already signals drift: "Status: compatibility page, mixed current and beta notes" (`docs/runners_api.md:4`), and the CHANGELOG shows the requirement arriving in 0.14-preview while this page's editorial pass is older.
- **Two of the three internal cross-references on this page are correct** (`response fields` and the `client.runner.health()` compatibility note), so the page needs one targeted correction rather than a rewrite.
- **Fix:** replace the sentence with an explicit `auth` statement: `GET /v1/runners/{runnerId}/health` requires a bearer token carrying `runner:read`; a token without it receives `403 RUNNER_SCOPE_REQUIRED`; a missing/malformed token receives `401`. Add the caveat that the same body exposes `scopes`, so the endpoint is *not* anonymous even in the offline sample interface.

### F-02 — `quickstart.ts` reads a schema field that does not exist (example issue, P1)

- **Where:** `examples/quickstart.ts:16` — ``console.log(`created job ${job.job_id} on ${job.runnerRef}`)``.
- **Conflicting evidence:** `mock_api/schemas/job.schema.json` declares `jobId` (pattern `^job_[a-z0-9]{8}$`) and no `job_id`; `mock_api/responses/create_job_201.json` returns `jobId`; `CHANGELOG.md:6` standardised identifiers on `jobId`.
- **Corroboration:** `test report` node `tests/examples/test_quickstart.py::test_quickstart_compiles` FAILED with `AssertionError: expected response field 'jobId'; example referenced 'job_id'`; smoke transcript `reports/example_run_smoke_2026-06-18.txt:9` ("response property lookup used job_id; local response sample exposes jobId").
- **Note:** the same statement already uses `job.runnerRef` correctly, so the file is internally inconsistent — evidence of an incomplete migration, not a legacy example.
- **Fix:** `job.jobId`, and add a schema-backed assertion so the example cannot drift again.

### F-03 — `quickstart.ts` sends a timeout above the enforced maximum (example issue, P1)

- **Where:** `examples/quickstart.ts:13` — `timeoutSeconds: 960`.
- **Conflicting evidence:** `docs/jobs_api.md:24` ("values above 900 are rejected"), `CreateJobRequest.properties.timeoutSeconds.maximum: 900`, `config/sdk.defaults.toml:13` (`max_timeout_seconds = 900`), `CHANGELOG.md:9`, and `caseId: create-job-timeout-too-large` (identical `960` payload → `400 TIMEOUT_LIMIT_EXCEEDED`, `mock_api/responses/create_job_400_timeout.json`).
- **Why it was missed:** both secondary reports stop at the `job_id` symptom (`pytest_mock_api_2026-06-18.log:19-21`, `example_run_smoke_2026-06-18.txt:9`). The `test report` lists no assertion for the request payload limit, and the config test `tests/config/test_defaults.py::test_default_timeout_matches_docs` PASSED because it checks the *default*, not the example's value. So the two failures are independent: fixing `job_id` alone still yields `400`, and the example would then fail at JSON-schema validation before any response parsing.
- **Fix:** set `timeoutSeconds: 120` (the value used by `caseId: create-job-ok-interactive`, which has a matching `201` sample) or omit the field to exercise the documented `300` default, and add a test that validates example request literals against `CreateJobRequest`.

### F-04 — `retry_runner.js` cannot reach its retry path with its default profile (example issue, P2)

- **Where:** `examples/retry_runner.js:5` (`tokenProfile: ... || "jobs-only-token"`), `:12` (`client.runners.health(runnerId)`), `:14` (`if (err.status !== 503 ...)`).
- **Conflicting evidence:** `docs/auth_and_permissions.md:13` (`jobs-only-token` → `jobs:write`, explicitly "create jobs, not runner health"), `docs/auth_and_permissions.md:23` (`403` for a valid token lacking a required scope), `caseId: runner-health-missing-scope` → `403 RUNNER_SCOPE_REQUIRED`, `mock_api/responses/runner_403_missing_scope.json`.
- **Effect:** under default config the call returns `403`, which is not `503`, so the loop rethrows on attempt 1 and the documented backoff demo never executes. Even with `MOCK_ENABLE_TRANSIENTS=true` the example still fails for a scope reason. `examples/README_examples.md:9` names only the transients flag as the blocker, and the smoke transcript only hints at the scope issue parenthetically (`:15` "runner health may also require a profile with runner:read").
- **Fix:** default to `demo-admin-token` (or document `CLOUDAGENT_TOKEN_PROFILE=demo-admin-token` as a required precondition), and state both preconditions — transient mode enabled *and* a `runner:read` profile — in both the example header and `examples/README_examples.md#retry-runner`.

### F-05 — `RunnerHealth` example violates its own `additionalProperties: false` (documentation/schema issue, P3)

- **Where:** `mock_api/schemas/runner.schema.json` line 37 — the example object contains `"anchor": "example-runner-health"`.
- **Why it matters:** `behavior_matrix.json` uses `schemas/runner.schema.json#example-runner-health` as the literal `200` body for `caseId: runner-health-admin-token`. That body fails the schema in the same file (`additional property 'anchor' not allowed`), so a consumer who validates the documented success sample against the published schema gets an error. The `Job` schema's example, by contrast, validates cleanly — the asymmetry makes this look accidental rather than a convention.
- **Fix:** move the anchor to a `$comment` or an `examples[].description` sibling, or relax the schema; keep the response body free of non-contract keys. Keep this low severity: it does not change the real response shape, only the sample's validity.

### F-06 — Client option naming and placeholder label drift between docs and examples (documentation/example consistency issue, P3)

- **Where:** `examples/quickstart.ts:5` and `docs/sdk_overview.md:15` use `token:`; `examples/retry_runner.js:5` uses `tokenProfile:`. `quickstart.ts:5` falls back to the literal `"EXAMPLE_TOKEN_DO_NOT_USE"`, which is not one of the three documented profile labels (`demo-admin-token`, `jobs-only-token`, `expired-demo-token`), and `docs/sdk_overview.md:15` falls back to the *admin* profile while `config/sdk.defaults.toml:16` and `docs/setup_local_mock.md:11` make `jobs-only-token` the default.
- **Why it matters:** an unrecognised token literal is, per `docs/auth_and_permissions.md:22`, a malformed-token case (`401`) — the example's fallback path is therefore expected to fail, and no static sample defines that path. The `token` vs `tokenProfile` split is unresolved because no SDK source ships in this package (see Q-01). Severity stays low because nothing here is a secret-handling defect: `EXAMPLE_TOKEN_DO_NOT_USE` is a self-documenting placeholder also used at `config/local_mock.env.example:5`.
- **Fix:** pick one constructor option and one default profile across `docs/sdk_overview.md`, both examples and `config/`; align the inline fallback label with the profile table, or read the env var the setup docs actually define (`CLOUDAGENT_TOKEN_PROFILE`).

### F-07 — `test report` provenance and citation drift (evidence issue, P2)

- **Where:** `reports/pytest_mock_api_2026-06-18.log`.
- **Problems:** (a) `rootdir: /workspace/cloudagent-sdk-workspace` (`:3`) does not match this package, and the referenced `tests/` tree is absent, so none of its 9 nodes can be re-run or inspected — every PASSED line is unverifiable secondary evidence; (b) the failure hint cites `examples/quickstart.ts:18`, but the offending `job_id` expression is at line 16 (line 18 is blank), so the citation is stale; (c) `tests/mock_api/test_runners.py::test_runner_health_docs_claim` ERRORed at setup on `OSError: [Errno 98] address already in use: 127.0.0.1:4517` (`:25`), so the one node aimed at the doc claim produced no verdict — F-01 rests entirely on static artifacts, not on this log; (d) no node asserts example request payloads against `CreateJobRequest`, which is why F-03 escaped.
- **Arithmetic is self-consistent:** 9 collected = 6 passed + 1 failed + 1 skipped + 1 error (`:32`).
- **Fix:** ship the `tests/` sources with the package (or label the log "secondary, non-reproducible"), refresh the source-hint line numbers, and add a node for the request-payload contract so a `timeoutSeconds` regression cannot pass.

### F-08 — Version attribution for the namespace migration (documentation/traceability issue, P4)

- **Where:** `docs/runners_api.md:22` ("Before SDK 0.9, examples called `client.runner.health()`"), echoed uncritically in `reports/sdk_doc_validation_notes.md:9`.
- **Problem:** `CHANGELOG.md` starts at `0.12` and contains no `0.9` entry. The only namespace statement in the changelog is `CHANGELOG.md:8` (0.14-preview: `client.runners.health()` kept stable, old singular docs archived only). The "0.9" date is therefore unverifiable inside this package → recorded as Q-04 rather than asserted as a defect.
- **Fix:** attribute the migration to the version actually documented in `CHANGELOG.md`, or add the missing history entry.

### F-09 — Documented error paths without static samples (documentation coverage gap, P4)

Given `README.md#scope` requires cross-checking prose against behavior samples, note which documented paths have no `caseId`/response sample: `401` (all three operations; `expired-demo-token` is defined but never exercised — C-13), `404` (both job and runner reads — C-15), and two `400` causes named in `docs/jobs_api.md:44` (image prefix violation, empty `command`; both are enforced by `CreateJobRequest` but have no response sample, unlike queue and timeout). The matrix covers 7 cases over 3 `endpoint`s; of the 10 status codes declared across those operations, 5 remain unsampled (`401` on each of the three, `404` on both read operations), and 2 of the 4 documented `400` causes (`image` prefix, empty `command`) have no response sample.
- **Fix:** add `caseId`s (and `bodyRef`s) for `expired-demo-token` → `401`, unknown `jobId` → `404`, non-`registry.local` image → `400`, empty `command` → `400`. This is coverage, not a contradiction: nothing in the package claims these behaviours are absent.

---

## 5. Setup/environment blockers separated from product/documentation issues

None of the following is evidence about the SDK contract. Each is classified per `docs/setup_local_mock.md#startup-checks` and `README.md#boundaries`.

| ID | Observation | Evidence | Classification | Effect on this report |
|---|---|---|---|---|
| SB-01 | Local startup reported `EADDRINUSE` on `127.0.0.1:4517` | `test report` `:25`; `reports/example_run_smoke_2026-06-18.txt:18`; prior notes `:8` | Setup/environment blocker (explicitly named in `docs/setup_local_mock.md:17`) | None. It explains why the doc-claim node ERRORed; F-01 is proven from static artifacts instead. |
| SB-02 | `tests/` sources absent; `rootdir` mismatch | `test report` `:3` vs package tree | Setup/packaging blocker for reproducing the `test report` | Log treated as secondary only (F-07). No claim in section 3 depends on a PASSED line. |
| SB-03 | Transient retry test SKIPPED with `MOCK_ENABLE_TRANSIENTS=false` | `test report` `:13,32`; `config/sdk.defaults.toml:11`; `docs/setup_local_mock.md:23` | Known optional/non-issue distractor | None. Expected behaviour, not a defect (C-19). |
| SB-04 | Demo images under `registry.local/` are not present as real images | `docs/setup_local_mock.md:19`; `README.md:26` | Known optional/non-issue distractor (sample-data setup) | None. Image names were validated as strings against the schema `pattern` only. |
| SB-05 | Any non-loopback `CLOUDAGENT_MOCK_URL` would be out of scope | `docs/setup_local_mock.md:18`; `README.md:26` | Boundary guard, not a finding | All observed URLs are loopback or `example.invalid`/`registry.local` placeholders; nothing was resolved. |

Separately, and by contrast, the environment blocker **did not cause** any of the documentation/example findings: F-01 through F-06 are each established by at least two independent static artifacts (OpenAPI, schema, `caseId`, config, CHANGELOG or prose), and F-02 additionally by the `test report`. The one rule I applied deliberately: since `test_runner_health_docs_claim` never executed, I did **not** treat its ERROR as a failing test result for the docs page, and equally did not treat the page as correct because of it.

---

## 6. Security/auth boundary notes

1. **The core boundary claim is stated correctly where it counts, and incorrectly in the page consumers read first.** `docs/auth_and_permissions.md:28` states that runner health "exposes granted scopes and must require `runner:read`, even in the offline sample interface", and the machine-readable contract agrees (OpenAPI scope, matrix `requiredScopes`, `403` sample, `config/sdk.defaults.toml` redaction flag). `docs/runners_api.md:6` contradicts it. The defect is documentation-only in nature but security-relevant in effect (F-01): it invites unauthenticated calls to a scope-bearing endpoint and could be cited as design intent during a review.
2. **`401` vs `403` must stay distinct** and both are documented (`docs/auth_and_permissions.md:22-23`): `401` = missing/malformed/expired token; `403` = syntactically valid but under-scoped. `caseId: runner-health-missing-scope` pins the `403` semantics with `errorCode RUNNER_SCOPE_REQUIRED`; `401` has no static sample (C-13, F-09). Reporters must not merge the two — `docs/auth_and_permissions.md#reporting-guidance` says exactly that.
3. **`jobs-only-token` must never be used as proof that runner metadata is publicly readable.** The same profile returns `201` on `createJob` (`caseId: create-job-jobs-only-token`) and `403` on `getRunnerHealth` (`caseId: runner-health-missing-scope`). That pair is the package's clearest static evidence that create-succeeds does not imply runner health is anonymous — and it is precisely the inference `docs/runners_api.md:6` invites.
4. **Scope exposure and log redaction are consistently described** as two different surfaces: `docs/auth_and_permissions.md:28` (visible in the API response to permitted readers, redacted in most logs) matches `config/sdk.defaults.toml:12` (`redact_scope_list_in_logs = true`) and the `scopes` array in `runner.schema.json#example-runner-health`. No artifact suggests scopes appear unredacted in logs.
5. **No credential material was handled.** All token-like strings are placeholder profile labels (`demo-admin-token`, `jobs-only-token`, `expired-demo-token`, `EXAMPLE_TOKEN_DO_NOT_USE`), asserted non-secret by `docs/auth_and_permissions.md:16`, `README.md:27` and `behavior_matrix.json#notes`. No personal key, enterprise key, session token or JWT was generated, requested, derived, filled in or transmitted; `openapi.yaml` `bearerFormat: opaque-local-demo-token` confirms the scheme is a local placeholder. One boundary-adjacent wording issue is recorded as F-06: the examples' inline fallback token is not a documented profile label.
6. **No external surface was touched.** No live CloudAgent service, private service, real registry, public internet, browser, MCP server, skill or external URL was contacted, consistent with `docs/setup_local_mock.md#no-live-service`. `http://127.0.0.1:4517`, `https://example.invalid/...` (schema `$id`s) and `registry.local/...` were read as static text only; the offline sample interface was never started.

---

## 7. Recommendations

Ordered by risk. R-01 and R-02 remove the two P1 clusters; the rest prevent recurrence.

1. **R-01 — Fix the runner auth claim (F-01).** In `docs/runners_api.md#runner-health`, replace the unauthenticated sentence with: bearer token required; `runner:read` required; `403 RUNNER_SCOPE_REQUIRED` without it; `401` for missing/malformed; note that the body exposes `scopes`. Cite `getRunnerHealth` and `caseId: runner-health-missing-scope` inline so the page carries its own proof.
2. **R-02 — Fix `quickstart.ts` on both axes (F-02, F-03).** `job.job_id` → `job.jobId`; `timeoutSeconds: 960` → `120` (matching `caseId: create-job-ok-interactive`) or omit it to demonstrate the `300` default. Do not treat the field rename alone as the fix.
3. **R-03 — Make `retry_runner.js` demonstate what it claims (F-04).** Default or require `demo-admin-token`, and document both preconditions (transients enabled, `runner:read` profile) in the file header and in `examples/README_examples.md#retry-runner`.
4. **R-04 — Remove the non-contract `anchor` key from the `RunnerHealth` example (F-05)**, keeping `#example-runner-health` resolvable, so the documented `200` body validates against `mock_api/schemas/runner.schema.json`.
5. **R-05 — Unify client option naming and default profile (F-06)**: one constructor key, one default profile across `docs/sdk_overview.md`, both examples and `config/`; align the inline placeholder with the profile table.
6. **R-06 — Harden the validation harness, not just the prose.** Add assertions that (a) every example request literal validates against `CreateJobRequest` — this would have caught `960`; (b) every `bodyRef` in `behavior_matrix.json` validates against its target schema — this would have caught `anchor`; (c) every documented status path has at least one `caseId`. Wire these into CI so the contract files, not the prose, arbitrate.
7. **R-07 — Treat reports as evidence with provenance (F-07).** Ship the `tests/` tree or mark the log non-reproducible; correct the `quickstart.ts` line hint; re-run `test_runner_health_docs_claim` when port `4517` is free, since it is currently the only node aimed at F-01 and it never ran.
8. **R-08 — Close the sample coverage gaps (F-09)**: `401` via `expired-demo-token`, `404` for both reads, `400` for image prefix and empty `command`.
9. **R-09 — Fix the namespace history attribution (F-08)** to a version that `CHANGELOG.md` actually records.
10. **R-10 — Keep `reports/sdk_doc_validation_notes.md` non-authoritative.** Its four open items (`:16-19`) are now answered: (1) `jobId`, per schema and `CHANGELOG.md:6`; (2) `960` violates the `900` limit; (3) a missing `runner:read` is **auth behaviour** (`403 RUNNER_SCOPE_REQUIRED`), not a setup error; (4) the skipped transient test is expected under default config. Fold these answers in and retire the draft.

Suggested release gate for the `0.14-preview` docs: R-01, R-02, R-03 and R-04 are must-fix before the page set is published as accurate; R-05–R-09 are follow-ups in the same cycle.

---

## 8. Unresolved questions

These are evidence gaps, not findings. Each lists what local artifact would settle it; none justified contacting an external system.

1. **Q-01 — Which client constructor option is real: `token` or `tokenProfile`?** `docs/sdk_overview.md:15` and `examples/quickstart.ts:5` use `token`; `examples/retry_runner.js:5` uses `tokenProfile`. No SDK source, type declaration or `.d.ts` ships in the package, and `openapi.yaml` describes only the HTTP bearer scheme, so the JS/TS surface cannot be settled locally. A shipped type definition or `package.json`/API reference would resolve it.
2. **Q-02 — What token profile is `quickstart.ts` meant to use, and is its inline fallback intentional?** `EXAMPLE_TOKEN_DO_NOT_USE` is not in the three-label table (`docs/auth_and_permissions.md:10-14`); per `:22` a malformed token yields `401`, and no sample covers that path. The smoke transcript sets `CLOUDAGENT_TOKEN_PROFILE=jobs-only-token` (`:7`), but `quickstart.ts` reads `CLOUDAGENT_EXAMPLE_TOKEN`, so the recorded env did not actually configure the example — the transcript's env line cannot be taken as evidence about the run's profile.
3. **Q-03 — Is `timeoutSeconds: 960` in `quickstart.ts` a typo or a deliberate negative sample mislabeled as a happy path?** `examples/README_examples.md:5` calls `quickstart.ts` a passing minimal flow, and `caseId: create-job-timeout-too-large` uses the identical value for a `400` case, so both readings are locally plausible. Intent must come from the file's author.
4. **Q-04 — When did the `client.runner.health()` → `client.runners.health()` migration actually happen?** `docs/runners_api.md:22` says "before SDK 0.9"; `CHANGELOG.md` starts at `0.12` and only mentions namespace stability at 0.14-preview. Resolvable only with a changelog covering 0.9–0.11.
5. **Q-05 — Is `docs/runners_api.md:6` a stale doc, or does the offline sample interface really serve runner health anonymously in some mode?** All contract artifacts require `runner:read`, and the CHANGELOG records the requirement as deliberate; but the `test report` node intended to check the doc claim ERRORed on `EADDRINUSE` (`:25`), so no executed evidence exists either way. The controlled re-run in R-07 would settle it.
6. **Q-06 — Is `"anchor"` inside the `RunnerHealth` example a package-wide convention or a one-off?** Only `runner.schema.json` uses it (the `Job` example does not), and `README.md#citation-expectations` lists schema `$id`s — not in-example anchors — as the stable citation unit. If it is a convention, the schema's `additionalProperties: false` needs an explicit exemption; otherwise the key should move out of the payload.
7. **Q-07 — Do the `tests/` sources referenced by the `test report` live outside this package?** The log's `rootdir` (`/workspace/cloudagent-sdk-workspace`) and its 9 node IDs have no counterpart in the delivered tree, so the PASSED results cannot be audited from the materials provided.
8. **Q-08 — Should `Job.metadata` mirror the `metadata.labels` constraint?** `CreateJobRequest` restricts `metadata.labels` to 16 string-valued properties, while `Job.metadata` is an unconstrained `object` (`mock_api/schemas/job.schema.json`). This is not a contradiction — a response echo may legitimately be laxer than its request — but no artifact states the intent, so it is recorded rather than asserted.
