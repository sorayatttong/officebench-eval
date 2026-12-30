# Web-Bench Task T07

Based on the error logs, page-state summary, and repair goals in the attachments, please reimplement a frontend page that can be opened directly — it should load cleanly, match the target state, and avoid blank screens or errors.


## Reviewability Requirement

Make the repair easy to audit from the rendered page and shipped files. Include either a small JSON/debug companion or clear in-page diagnostic state that ties each handled error shape, replay action, page-state snapshot, and toast lifecycle back to the bundled assets. Use concrete source ids, states, selectors, or values where they help a reviewer reproduce the behavior, but do not ship a prose-only checklist that is disconnected from the live UI.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)
- `/workspace/www/debug-state.json` (declared as `environment/www/debug-state.json`) — JSON snapshot of the current page state, kept in sync with the DOM so another engineer can compare it with the rendered page.

Do not place the final answer only in chat; write the runnable artifact files.

## Hardened Acceptance (v3.3)

The page should support the following replayable behaviors in Chromium. All of them are part of the repair target:

1. **Explicit handling of at least 3 error codes** from the supplied
   `runtime-error.txt`. For each handled code, keep the route from
   crashing and render a visible fallback UI element tied to the
   affected area, such as tours, permissions, or a content-manager
   loading failure.
2. **Initial state snapshot match.** The live DOM should expose a
   serialized page-state snapshot, for example on a `data-page-state`
   attribute or an equivalent debug companion, and it should match the
   supplied page-state summary and replay fixture after first paint.
3. **Action-replay regression.** The 5 user actions in the supplied
   fixture should produce the expected visible state after each step:
   search input, two filter toggles, row selection, and breadcrumb
   navigation.
4. **`debug-state.json` companion** is present at the path above,
   readable as JSON, and mirrors the current state.
5. **Error toasts auto-dismiss after a short delay.** When a handled
   error fires, a toast element appears and is removed without
   requiring a manual refresh.

## Runtime and Delivery Constraints

- The deliverable must be openable directly under a static file server. Don't rely on a Node.js backend, npm build steps, external CDNs, or fetching dependencies over the network.
- If you need to split out CSS, JavaScript, or data files, place them inside the inspected directory and reference them with relative paths from the entry HTML.

## Public Assets

- `runtime_error_log`: `/workspace/public-assets/logs/runtime-error.txt` text/plain
- `page_text_transcript`: `/workspace/public-assets/source/page-text-transcript.txt` text/plain
- `page_state_summary`: `/workspace/public-assets/source/page-state-summary.md` text/markdown
- `repair_goals`: `/workspace/public-assets/spec/repair-goals.md` text/markdown
- `repair_target_dom`: `/workspace/public-assets/spec/repair-target-dom.md` text/markdown
- `error_session_replay`: `/workspace/public-assets/replay/error-session.jsonl` application/jsonl

- `product_notes`: `/workspace/public-assets/spec/product-notes.md` text/markdown
