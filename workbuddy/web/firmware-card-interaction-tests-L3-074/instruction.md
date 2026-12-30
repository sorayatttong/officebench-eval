# Web-Bench Task V33-S18

The attachments include a firmware package card component and its fixture data. Please add a set of Playwright tests covering tab switching, expanding the description, sorting, copying, and the empty state. The suite should also catch realistic interaction regressions: keyboard tab navigation, fixture isolation between routes, clipboard failure fallback, and stable ordering after switching filters and sort modes.


## Test Traceability

Make the Playwright pack reviewable. Include compact notes beside the specs that connect the main user-visible behaviors, fixture routes, and failure paths to executable assertions. Any clear format is acceptable; the notes do not replace runnable tests.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/tests`

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `component_story`: `/workspace/public-assets/component/firmware-card-story/` text/directory
- `firmware_fixtures`: `/workspace/public-assets/fixtures/firmware-fixtures.json` application/json
- `test_requirements`: `/workspace/public-assets/spec/test-requirements.md` text/markdown
