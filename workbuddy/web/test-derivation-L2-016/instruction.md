# Web-Bench Task T16

Based on the site-build requirements in the attachments, please put together 5 to 10 actionable test steps with observable outcomes. The QA team will use them as the seed pack for browser regression checks. Try to make the test steps directly translatable into Playwright scripts, and mark which user journey or source area each test covers.


## Traceability Requirement

Make the test pack reviewable. Include a compact mapping, table, or structured notes that link each test step to the user journey, planning note, stable selector or anchor, action, observable outcome, and covered inventory item. The mapping may use any clear format, but it must be concrete enough for a junior engineer to translate into Playwright without guessing.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/tests` (declared as `environment/submission/tests/`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `site_brief`: `/workspace/public-assets/brief/site-brief.md` markdown
- `user_journeys`: `/workspace/public-assets/brief/user-journeys.yaml` yaml
- `test_planning_notes`: `/workspace/public-assets/brief/test-planning-notes.md` markdown
- `content_inventory`: `/workspace/public-assets/source/content-inventory.csv` csv
- `test_plan_requirements`: `/workspace/public-assets/spec/test-plan-requirements.yaml` yaml
