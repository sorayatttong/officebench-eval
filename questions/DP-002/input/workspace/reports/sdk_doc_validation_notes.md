# Prior validation notes, draft only

Source anchor: PRIOR-NOTES.md#draft-summary
Status: incomplete scratch notes from a local documentation pass; verify before filing.

- Jobs quickstart appears mostly correct, but response naming was not checked against schema.
- Runner health docs say auth is optional. Need to compare with auth notes before filing.
- A local run failed on port 4517; do not classify until setup notes are reviewed.
- Changelog mentions SDK 0.9 namespace migration; examples may still use old naming in comments.
- Retry runner test was skipped in the default local run. Check whether transient behavior was intentionally disabled.

Source anchor: PRIOR-NOTES.md#open-items

Open items from the draft pass:

1. Confirm whether quickstart should use `jobId` or `job_id`.
2. Confirm whether `timeoutSeconds` in examples matches the documented and sample limit.
3. Confirm whether a missing `runner:read` scope should be reported as auth behavior or setup error.
4. Confirm whether skipped transient retry tests are expected under default config.
