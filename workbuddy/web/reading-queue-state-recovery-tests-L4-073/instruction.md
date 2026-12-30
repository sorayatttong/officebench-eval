# Web-Bench Task V33-S17 - Reading Queue State Restore Playwright Tests

Write a Playwright test suite for the bundled reading queue target. The suite should go beyond the starter reload path and cover offline restore, fresh-context restore, queue capacity and FIFO ordering, cross-context consistency, hard reset recovery, corrupt storage recovery, legacy schema migration, and offline restore in a fresh context.

## State Recovery Coverage Notes

Include brief review notes beside the Playwright specs that explain how the executable tests cover persistence assertions, reload restore, new-context restore, offline restore, FIFO eviction, cross-context consistency, localStorage clear recovery, v0 migration, FIFO ordering, concurrent write arbitration, corrupted storage recovery, offline + new-context restore, and stable selectors. The notes may be a small table, README section, or comments near the relevant tests, but they should point to concrete test names, setup/action/assertion details, storage or browser-context checks, and the bundled source cases they exercise.

These notes are not a substitute for executable Playwright tests. They exist so a reviewer can understand the coverage without guessing, while the behavioral evidence still comes from real test bodies and concrete assertions.

## Output

Create the required artifact inside `/workspace`. The submission should include:

- `/workspace/submission/tests` - one or more Playwright `.spec.ts` files.

Do not place the final answer only in chat; write the test files. Do not modify anything under `/workspace/public-assets`.

## What You Need To Cover

Use the bundled requirements and target source as the source of truth. The major behaviors should be represented by executable `test(...)` blocks and should rely on stable `data-testid` / `data-article-id` selectors for queue identity and order checks.

1. Reload restore of saved queue, topic filter, saved-view selector, UI state, and parsed localStorage.
2. Fresh BrowserContext restore using `storageState`, `addInitScript`, or an equivalent pre-navigation seed.
3. Offline simulation with `context.setOffline(true)` or request aborts, including offline banner/readability assertions.
4. Capacity eviction at five saved articles with FIFO removal and storage/UI length checks.
5. Cross-context consistency using two independent browser contexts and a real storage/BroadcastChannel-style synchronization signal.
6. Recovery after `localStorage.clear()` with page-error tracking and default schema reinitialization.
7. Legacy v0 to v1 schema migration for the queue/topic/view fields described in `state-hardening-requirements.md`.
8. FIFO order after saving known articles and reloading/restoring state.
9. Concurrent write arbitration across two contexts with deterministic, de-duplicated, capacity-bounded storage reflected in both UIs.
10. Corrupted storage recovery with no page errors and a safe default UI/storage state.
11. Offline + fresh-context restore with matching UI selectors and parseable storage JSON.

## Public Assets

- `reading_queue_target`: `/workspace/public-assets/target/reading-queue-target/`
- `state_recovery_cases`: `/workspace/public-assets/spec/state-recovery-cases.md`
- `state_hardening_requirements`: `/workspace/public-assets/spec/state-hardening-requirements.md`
- `mock_articles`: `/workspace/public-assets/fixtures/mock-articles.json`
- `preference_seed`: `/workspace/public-assets/fixtures/user-preferences-seed.json`
- `test_requirements`: `/workspace/public-assets/spec/test-requirements.md`

## Engineering Constraints

- No `test.skip`, `test.fixme`, `test.only`, or unconditional early returns.
- No `getByText` / `text=` / target-app class selectors for queue item identity or order assertions.
- No live network and no modifying public assets.
- Keep major behaviors in separate test blocks so failures point to the recovery path that regressed.
