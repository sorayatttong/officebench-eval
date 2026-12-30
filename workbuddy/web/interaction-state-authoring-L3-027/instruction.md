# Web-Bench Task T27

Please implement the state transitions for the product list filter drawer — opening the filter drawer, applying, cancelling, and sorting should all leave the state consistent. Follow the catalog, starting state, replay action, state rules, and component blueprint in the attachments to implement the filter counts, draft/applied state feedback, cancellation behavior, and the product order after applying. Derive the committed result from the catalog and rules rather than copying a precomputed final state.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `catalog-slice`: `/workspace/public-assets/data/catalog-slice.json` json
- `before-state`: `/workspace/public-assets/state/before-state.json` json
- `filter-action`: `/workspace/public-assets/state/action.json` json
- `state-rules`: `/workspace/public-assets/spec/state-rules.md` markdown
- `component-blueprint`: `/workspace/public-assets/spec/component-blueprint.yaml` yaml
