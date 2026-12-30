# Web-Bench Task V33-S15

Take a look at the interaction evidence for this claims drawer and put together a bug report for me.

## Evidence Traceability

Make the review report auditable from the bundled trace files. Include a compact evidence trail in `review-report.md` or a small adjacent JSON/table that connects event ids, DOM snapshots, accessibility nodes, state-log transitions, expected-vs-observed values, trace line citations, minimal repro steps, and state-spec rule ids. Use literal evidence identifiers and values where they are needed to re-walk a finding; do not substitute generic prose for traceability.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/review-report.md`

Do not place the final answer only in chat; write the report file.

## Report Expectations

The engineering handoff should contain the normal scope / findings / recommendations sections plus enough structured evidence for a teammate to verify the report from disk:

- Reconstruct the event timeline from `event-trace.jsonl` using event id, timestamp, action, and state-delta columns or clear equivalents. Preserve trace order and literal event ids/timestamps.
- Compare the relevant expected-vs-observed state snapshots and assertion probes. Include the snapshot/probe id, expected value, observed value, and a short diff note for each divergence you rely on.
- For each state divergence, cite the responsible `event-trace.jsonl` line number or a clear line-number mapping, and name the relevant state-spec rule id from the supplied component state spec.
- Under each high-severity finding, include a minimal repro: the smallest ordered user-action subset that reproduces the issue, with originating `evt-***` ids.
- Key findings and recommendations should carry source citations such as `event-trace.jsonl:<line_no>` or `<filename> <stable-id>` so engineers can trace the claim without re-reading the whole bundle.

## Public Assets

- `review_task_brief`: `/workspace/public-assets/brief/review-task-brief.md` text/markdown
- `component_state_spec`: `/workspace/public-assets/spec/component-state-spec.yaml` text/yaml
- `dom_snapshots`: `/workspace/public-assets/evidence/dom-snapshots.json` application/json
- `accessibility_tree`: `/workspace/public-assets/evidence/accessibility-tree.json` application/json
- `event_trace`: `/workspace/public-assets/evidence/event-trace.jsonl` application/jsonl
- `state_log`: `/workspace/public-assets/evidence/component-state-log.yaml` text/yaml
- `report_schema`: `/workspace/public-assets/spec/report-schema.json` application/json
- `report_guidance`: `/workspace/public-assets/spec/report-guidance.md` text/markdown
