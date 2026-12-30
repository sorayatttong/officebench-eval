# Web-Bench Task T30

Please build a multi-step customer intake questionnaire workflow in static HTML/CSS/JavaScript. Draft saving, branching jumps, validation, the review page, and the final submission content all need to match the user's choices.

The review step should be operational, not just a summary. A reviewer should be able to jump back from review to an earlier visible step, change a controlling answer, return to review, and see the step list, pruned fields, autosave state, and final payload update from the latest choices. After final submit, the success receipt should represent an immutable submitted record unless the user explicitly starts a new draft.


## Workflow Reliability Expectations

Treat the branching matrix as a set of real customer paths, not as static documentation. A reviewer should be able to exercise the baseline solo-virtual path, the highest-complexity group/in-person current-customer path, and at least one branch-change cleanup path. Visible steps, validation, autosave status, review summaries, pruned fields, and submitted payloads should all come from the same current branch state.

Expose enough runtime evidence in the page, review screen, receipt, or payload preview for a reviewer to understand what was saved or submitted. Do not require a special debug file, but do not hide the submitted record behind a transient toast either.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Delivery Constraints

- The deliverable must open directly under a static file server; don't rely on a Node.js backend, npm build steps, external CDNs, or network downloads for dependencies.
- If you need to split out CSS, JavaScript, or data-processing files, put them inside the inspected directory and reference them from the entry HTML using relative paths.

## Public Assets

- `program-brief`: `/workspace/public-assets/brief/program-brief.md` markdown
- `workflow-prd`: `/workspace/public-assets/spec/customer-intake-workflow-prd.md` markdown
- `field-catalog`: `/workspace/public-assets/spec/field-catalog.yaml` yaml
- `branching-matrix`: `/workspace/public-assets/spec/branching-matrix.csv` csv
- `validation-and-autosave`: `/workspace/public-assets/spec/validation-and-autosave-requirements.md` markdown
- `draft-session-example`: `/workspace/public-assets/fixtures/draft-session-example.json` json
- `final-submission-example`: `/workspace/public-assets/fixtures/final-submission-example.json` json
- `information-architecture`: `/workspace/public-assets/spec/information-architecture.yaml` yaml
