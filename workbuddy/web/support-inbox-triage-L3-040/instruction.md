# Web-Bench Task T40

I need a customer support inbox — conversation list on the left, chat history in the middle, customer info on the right. Should be filterable by unread, overdue, and tags, and let me assign conversations to agents.

The team has been burned by silently-broken interactions, so this round we need the following behaviours wired up end-to-end:

1. **Optimistic Assign with rollback.** Assigning a conversation to an agent must visually reflect the new owner immediately (queue row, header, right-rail "Owner" field) and then revert cleanly if the simulated backend rejects the write. Include a visible "Simulate assign failure" toggle in the UI (id `inject-assign-failure` or `[data-fault="assign"]`). When that toggle is on, the assign call must reject after ~400-800ms and every UI surface that briefly showed the new owner must roll back to the previous owner (or "Unassigned"); a small, dismissible error toast/banner must appear (test id `assign-error`).
2. **Live SLA badge recompute.** Each conversation row carries an SLA badge (`[data-sla]`) whose text is recomputed from `due_at` vs current time on a 30-second tick (status text such as `Overdue`, `Due in 2m`, `Due in 1h`, `On track`). The badge text must update without any user action; the buckets must change once `due_at` crosses each threshold relative to "now".
3. **"Overdue" filter is real.** When the Overdue filter chip is active, the visible queue must contain **only** rows whose `due_at` is strictly less than the current time. No "soon to breach" rows. Toggling the chip off restores the full filtered set.
4. **Debounced "mark read".** Clicking a conversation in the queue must trigger a debounced read-mutation (~500ms trailing edge). Rapid successive clicks across multiple rows within the debounce window must **not** mutate the unread state of every intermediate row — only the final selection's read state is flipped after the debounce elapses. Expose the debounce state via `[data-read-pending="true"]` on the row whose call is in-flight.
5. **Shift-click range bulk select.** Each queue row must have a checkbox (`[data-row-select]`). Clicking one checkbox then shift-clicking another must select the inclusive contiguous range. A "Bulk assign" control over the selection assigns every selected row to a chosen agent in one optimistic batch.
6. **Virtualized queue.** The conversation list must virtualize the bundled 200-item fixture at `data/conversations.large.json`: the queue container (`#conversation-list`) must render **at most 30** row DOM nodes at any time. Scrolling reveals more rows by recycling nodes (windowed rendering).

All six behaviours must be observable from the DOM without any auth or network.


## Conversation Workflow Review Notes

Include a compact implementation note in the page or alongside it that helps the support team understand how unread/overdue/tag filters, assignment success, assignment rollback, resolve flow, SLA recompute, debounced read marking, shift-click selection, and virtualization are wired to the bundled data. Use concrete conversation ids, visible selectors or state markers, observable state changes, timing/rollback notes, and source references rather than generic claims.

This note is not a substitute for working UI behavior; it is an implementation trail that makes the observable workflow easier to inspect.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `conversations`: `/workspace/public-assets/data/conversations.json` application/json
- `conversations_large`: `/workspace/public-assets/data/conversations.large.json` application/json
- `agents`: `/workspace/public-assets/data/agents.json` application/json
- `sla_rules`: `/workspace/public-assets/spec/sla-rules.md` text/markdown
