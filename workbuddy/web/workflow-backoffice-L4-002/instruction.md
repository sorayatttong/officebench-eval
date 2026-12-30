# Web-Bench Task T02

This table back-office needs a filter bar and query-state persistence — the filter, pagination, and post-refresh state all have to stay in sync. Extend the supplied starter project rather than replacing it wholesale, and use the ticket, state matrix, query examples, replay trace, and table requirements as the implementation source of truth.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Packaging Requirements

The final deliverable will be opened directly with a static file server at `/workspace/www/index.html`. If you use Vite, React, or TypeScript sources, please run the build first and copy the built `dist` artifacts to `/workspace/www`, or ship an equivalent statically-runnable page. Don't let the final entry rely on unbuilt `/src/...` modules, CSS/JSON module imports, TypeScript sources, or the Vite dev server.

## Public Assets

- `starter_project`: `/workspace/public-assets/project/employee-directory-table-starter.zip` application/zip
- `task_ticket`: `/workspace/public-assets/spec/task-ticket.md` text/markdown
- `query_param_examples`: `/workspace/public-assets/spec/query-param-examples.json` application/json
- `state_matrix`: `/workspace/public-assets/spec/state-matrix.md` text/markdown
- `filter_table_requirements`: `/workspace/public-assets/spec/filter-table-requirements.md` text/markdown
- `state_transition_replay`: `/workspace/public-assets/replay/state-transition-replay.jsonl` application/jsonl
