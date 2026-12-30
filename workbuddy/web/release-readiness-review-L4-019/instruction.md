# Web-Bench Task T19

Please do a pre-launch review of this marketing landing page, focusing on mobile, keyboard accessibility, semantic structure, CTA clarity, and regression risk.

## Grounded Release Review

Make the report easy to audit from the supplied snapshot assets. For every blocker or major finding, include the DOM selector, file line, viewport note, or other bundled evidence that lets a teammate reproduce the issue. Pair severity with measurable evidence and user impact, give a concrete remediation target, and describe the retest that would close the finding.

Cover mobile layout, keyboard/focus behavior, semantic structure and CTA exposure, contrast or target sizing where relevant, motion/reduced-motion behavior, and screen-reader/ARIA concerns. Treat unsupported measurements, duplicate root causes, and findings contradicted by the supplied files as release-review problems.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/report.md` (declared as `environment/submission/report.md`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `release_brief`: `/workspace/public-assets/release/release-brief.md` markdown
- `page_index`: `/workspace/public-assets/page_snapshot/landing_page_preview/index.html` html
- `page_styles`: `/workspace/public-assets/page_snapshot/landing_page_preview/styles.css` css
- `page_script`: `/workspace/public-assets/page_snapshot/landing_page_preview/app.js` javascript
- `viewport_dom_summary`: `/workspace/public-assets/viewport_text/viewport-dom-summary.json` json
- `review_guidance`: `/workspace/public-assets/review/review-guidance.md` markdown
- `brand_copy_notes`: `/workspace/public-assets/review/brand-copy-notes.md` markdown
- `release_review_brief`: `/workspace/public-assets/spec/release-review-brief.md` markdown
