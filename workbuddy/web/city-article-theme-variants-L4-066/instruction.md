# Web-Bench Task V33-S10

We already have a long-form city observation article page. Please add three theme toggles — light, dark, and high contrast — and each mode should look like a finished design.

The theme system should behave like a production reader setting, not a one-off color swap. Switching themes must update the root theme state, selected control state, and the visible colors for the page, article surface, body text, links, pull quote, captions, sidenotes, controls, and focus indicator. The high-contrast mode must meet the stricter high-contrast thresholds in the supplied requirements and show the selected state with more than color alone.

Make the state durable and accessible. A reviewer should be able to select dark or high contrast, reload the page, and see the same theme restored without losing article content. The three controls must be reachable and operable by keyboard, with visible focus and an accessible selected/pressed state. The mobile layout should keep the article and controls usable after every theme switch.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `article_starter`: `/workspace/public-assets/starter/city-observer-article/` text/directory
- `theme_spec`: `/workspace/public-assets/spec/theme-spec.md` text/markdown
- `theme_tokens`: `/workspace/public-assets/design/theme-tokens.json` application/json
- `content_inventory`: `/workspace/public-assets/spec/content-inventory.md` text/markdown
- `contrast_requirements`: `/workspace/public-assets/spec/contrast-requirements.yaml` text/yaml
- `contrast_requirements_cases`: `/workspace/public-assets/spec/contrast-requirements-cases.json` application/json
- `theme_state_requirements`: `/workspace/public-assets/spec/theme-state-requirements.json` application/json
