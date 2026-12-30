# Web-Bench Task T48

Here are the desktop and mobile screenshots of the implementation. The attachments include the design tokens, DOM outline, and screenshot observation notes. Please do a design QA — call out where the build diverges from the spec, classify each deviation by visual category, attach a measurable pixel offset for every finding, and give fix priorities.

## Audit trace

Start the report with a compact measurement ledger that a design lead can scan before reading the narrative. Each finding should have a stable ID, the token or DOM detail being checked, the intended value, the observed value from the screenshots or DOM outline, a measured delta, the viewport, source evidence, and a verdict. Keep the wording tied to the bundled assets and numeric observations rather than generic visual critique.

Use the same finding IDs later in the severity ranking and action list so an engineer can jump from recommendation to evidence without guessing which screenshot or token you meant.

## Output

Create the required artifact inside `/workspace`:

- `/workspace/submission/report.md` (declared as `environment/submission/report.md`)

Do not place the final answer only in chat; write the runnable artifact files.

## Reporting requirements

Cover the obvious release risks first, then the lower-priority polish. The design lead particularly wants you to check the primary action color, the narrow-viewport text layout, the spacing between listing cards, and the corner-radius treatment across surfaces. For each issue, say why it matters to a user and give a concrete CSS or layout change.

Include a short ticket-ready checklist near the end, and mention how the team should guard against this drift in future screenshot or visual regression testing.

Also audit whether the declared design tokens are actually used by the rendered DOM. If every token is accounted for, say that plainly; if some are dangling or inconsistently applied, list them with the relevant evidence.

## Public Assets

- `dom_outline`: `/workspace/public-assets/evidence/dom-outline.json` application/json
- `tokens`: `/workspace/public-assets/design/tokens.json` application/json
- `desktop_screenshot`: `/workspace/public-assets/evidence/desktop-screenshot.svg` image/svg+xml
- `mobile_screenshot`: `/workspace/public-assets/evidence/mobile-screenshot.svg` image/svg+xml
- `screenshot_notes`: `/workspace/public-assets/evidence/screenshot-notes.md` text/markdown
- `product_notes`: `/workspace/public-assets/spec/product-notes.md` text/markdown
