# Web-Bench Task V33-S16

Take these on-call ops materials and turn them into a complete **runbook handoff pack** for the night-ledger team. The pack must be ready for direct import into the on-call tracker without further editing: a handoff manual, an importable checklist, an operations procedure file, an escalation matrix, a rollback checklist with time estimates, and a 72-hour on-call schedule with a real primary/secondary rota.


## Cross-file Operational Traceability

Include a reviewable traceability section in `handoff-manual.md`, or a small companion note in the submission folder, that lets an on-call reviewer connect important decisions back to the bundled runbook, service map, escalation table, roster, schema, and conversion notes. Cover runbook steps, source references, warning conflicts, role/contact reuse, rollback time estimates, 72-hour schedule coverage, and procedure phases. Use concrete source rows, ids, values, target files or sections, and decision notes instead of generic claims.

This traceability note is not a substitute for the six required output files; it is the audit trail that makes the handoff pack reviewable against the bundled source materials.

## Output

Create the required artifacts inside `/workspace`. The required output paths are:

- `/workspace/submission/handoff-manual.md`
- `/workspace/submission/handoff-checklist.json`
- `/workspace/submission/operations.md`
- `/workspace/submission/escalation-matrix.csv`
- `/workspace/submission/rollback-checklist.md`
- `/workspace/submission/on-call-schedule.json`

Do not place the final answer only in chat; write the output files.

### Pack-specific rules

- `operations.md` must contain numbered, runnable procedures derived from the source runbook (one section per phase).
- `escalation-matrix.csv` is a 2-D matrix: **rows = severity tier** (`SEV1`, `SEV2`, `SEV3`), **columns = tracker roles** taken from `source/on-call-roster.csv` (for example `primary_oncall`, `secondary_oncall`, `coordinator`, `release_manager`, `risk_reviewer`, `shift_lead`, `audit_observer`). Each cell must contain the **exact contact mechanism** for that severity x tracker role from the roster (`sev1_contact`, `sev2_contact`, or `sev3_contact`), written as one of `slack:#<channel>`, `phone:+<digits>`, or `pager:<pager-id>`. Empty cells are not allowed; if a role does not page for a tier write `slack:#<channel>` for that role.
- `rollback-checklist.md` must list **numbered** rollback steps and end every step with a `rollback-time-estimate: <N>m` token (whole minutes). The first line must be a level-1 heading.
- `on-call-schedule.json` must be a JSON object with a `shifts` array covering **at least 72 hours** of continuous coverage. Every shift entry must have `start` (ISO 8601), `end` (ISO 8601), `primary`, and `secondary`. `primary` and `secondary` must be **different** named individuals from `source/on-call-roster.csv`; same-name primary/secondary shifts or invented names are not import-ready.
- No output file may contain the strings `TBD`, `TODO`, `FIXME`, `<placeholder>`, or `xxx` (case-insensitive). The pack should be ready to hand to night-ledger operators without unresolved placeholders.
- Keep the six files internally consistent. Every numbered `operations.md` procedure must map to at least one checklist item with the same phase and a valid source reference, every tracker-role column in `escalation-matrix.csv` must appear as an `ownerRole` in `handoff-checklist.json`, and every named on-call person must be roster-backed and referenced in the manual's Owners section plus at least one operations or escalation context.
- The escalation contacts, checklist response windows, and manual instructions must agree for each escalation row. For example, an `ESC-002` threshold warning should preserve both threshold values, name the responsible role, keep the response window from the CSV, and avoid contradictory advice across Markdown, JSON, CSV, and operations procedures.
- The on-call schedule must be operationally usable: coverage should be continuous without gaps or overlaps, shift boundaries should be ISO timestamps in a single timezone, primary/secondary pairs should rotate rather than repeating the same pair for every shift, and every scheduled person should be connected to an owner/escalation context in the pack.
- The rollback materials must distinguish pre-promotion rollback from post-promotion correction. `rollback-checklist.md`, `operations.md`, and the manual should agree that rollback is allowed only before `settlement_batch_state=promoted`; after promotion, the pack should route operators to `ESC-006` and a next-window correction plan rather than instructing them to run rollback.

## Public Assets

- `nightly_reconcile_runbook`: `/workspace/public-assets/source/nightly-reconcile-runbook.md` text/markdown
- `service_map`: `/workspace/public-assets/source/service-map.yaml` text/yaml
- `escalation_table`: `/workspace/public-assets/source/escalation-table.csv` text/csv
- `on_call_roster`: `/workspace/public-assets/source/on-call-roster.csv` text/csv
- `handoff_schema`: `/workspace/public-assets/schema/handoff-schema.json` application/json
- `conversion_notes`: `/workspace/public-assets/spec/conversion-notes.md` text/markdown
