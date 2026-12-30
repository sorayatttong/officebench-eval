# Web-Bench Task T43

I'd like an ops rule configurator where I can add condition groups and actions, preview which users a sample event would match, and get warnings on invalid configs.


Treat the configurator like a working review tool, not a one-shot form. It should support a reversible editing workflow: after a user builds a nested rule, changes/removes a group, and then uses an undo or restore-last-snapshot control, the visible builder, previewed matched ids, selected actions, and exported JSON should all return to the same prior rule state. The current rule should also be shareable or recoverable through a visible saved-state control, URL hash, localStorage entry, or import textarea so another reviewer can reload the page and inspect the same tree without reconstructing it manually.

The tool should support more than the bundled baseline smoke case. A reviewer should be able to save or compare at least two different rule scenarios against `events.json`, including one country-plus-spend style rule and one materially different rule using plan, country, spend, or days-since-signup. Editing one scenario should not silently contaminate the other scenario's preview, action, or exported JSON.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `events`: `/workspace/public-assets/data/events.json` application/json
- `operators`: `/workspace/public-assets/spec/operators.json` application/json
- `rule_builder_product_notes`: `/workspace/public-assets/spec/rule-builder-product-notes.md` text/markdown
