# Web-Bench Task T06

Please build a notification routing console with static HTML/CSS/JavaScript. There should be clear feedback when configuring channels, priorities, quiet hours, test sends, and enabling/disabling rules.

The console must additionally satisfy the following hard requirements:

1. **Conflict detection.** When a routing rule with `critical` severity is scheduled inside an active quiet-hours window, the rule's row (or its detail panel) must render a visible warning element with explicit reason text such as "Critical rule overlaps quiet hours 22:00–07:00". The warning must appear automatically when the conflicting state is configured and must disappear when the conflict is resolved.
2. **Channel breadth.** Support at least **three distinct channel types** out of `{email, sms, slack, push, webhook}`. Each supported channel must expose its own channel-specific configuration UI — e.g. SMS requires an E.164 phone field with format validation, email requires a recipient-list field that validates each address, slack requires a `#channel-name` field, push requires a device-token field, webhook requires URL + method. The same single textbox cannot stand in for multiple channel types.
3. **Precedence ordering.** Routing rules render in an explicit ordered list with a precedence index visible per row. Operators must be able to reorder rules via drag-and-drop **or** a keyboard alternative (Arrow Up/Down focuses neighbors, Space or Enter swaps). The new order must persist across reorders within the same session.
4. **Test-send routing trace.** Clicking "Test Send" must produce a structured routing-trace JSON output rendered on the page (e.g. inside a `<pre>` or a `[data-routing-trace]` container). The trace must list, for the simulated event, each channel that was **selected** and each channel that was **suppressed**, with a per-channel `reason` string for every suppressed channel (e.g. `"suppressed_by_quiet_hours"`, `"channel_disabled"`, `"severity_below_threshold"`).
5. **Persistence.** The enabled/disabled state of each rule must be saved to `localStorage` under a stable key and must survive a full page refresh — reloading the page must restore the prior on/off toggles without re-seeding from defaults.


## Reviewability Requirement

Make the routing behavior easy to audit from the page and shipped files. Include clear structured output, in-page diagnostics, or adjacent notes that connect `operator-flow-replay.jsonl`, the channel capability matrix, validation matrix, audit-log samples, and quiet-hours/critical conflict handling to observable UI state and routing decisions. Use concrete rule ids, channel names, validation states, and suppression reasons where they help a reviewer reproduce the behavior; do not rely on prose disconnected from the live console. Include an inspectable in-page or bundled structured review artifact that ties representative operator replay rows, channel capability rules, validation cases, audit-log samples, and quiet-hours decisions to rendered UI state or routing traces.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Delivery Constraints

- The deliverable must be openable directly under a static file server. Don't rely on a Node.js backend, npm build steps, external CDNs, or fetching dependencies over the network.
- If you need to split out CSS, JavaScript, or data files, place them inside the inspected directory and reference them with relative paths from the entry HTML.

## Public Assets

- `product_prd`: `/workspace/public-assets/spec/notification-routing-prd.md` text/markdown
- `channel_capability_matrix`: `/workspace/public-assets/spec/channel-capability-matrix.csv` text/csv
- `routing_rule_seeds`: `/workspace/public-assets/configs/routing-rule-seeds.json` application/json
- `test_send_requirements`: `/workspace/public-assets/spec/test-send-requirements.md` text/markdown
- `audit_log_samples`: `/workspace/public-assets/logs/audit-log-samples.jsonl` application/jsonl
- `console_wireframe`: `/workspace/public-assets/design/console-wireframe.md` text/markdown
- `validation_matrix`: `/workspace/public-assets/spec/validation-matrix.csv` text/csv
- `operator_flow_replay`: `/workspace/public-assets/replay/operator-flow-replay.jsonl` application/jsonl
