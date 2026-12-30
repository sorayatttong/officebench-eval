# Web-Bench Task T15

Snake works fine for the first few runs, but then the red square disappears. Don't just fix it — first pinpoint the root cause and give me the evidence plus a fix recommendation.

The team needs more than a narrative: tie every claim back to the captured fixtures so a reviewer can verify it without re-running the game. Concretely, when you describe what happened, quote at least five distinct rows from `multi-run-observation-log.csv` (include the row index plus the timestamp you read off the row), and at least four paint event records from `paint-event-trace.jsonl` (include the sequence number). When you propose where the engineer should land the change, name the exact Java class and method (and an approximate line, if visible from the fixtures) so the reader can jump straight to it — not just "the rendering code".

Also include a minimum-reproduction snippet that someone could replay by hand using only the supplied fixture data (no invented events). Split the body into two clearly headed subsections — one for the visible symptom and a separate one for the rendering-pipeline cause — so a reviewer does not have to untangle them. Finally, give the engineer a numeric retest criterion they can check after a fix (for example, "after N paints, the target sprite's visible_rect.height is greater than 0").

Make the evidence contrastive: show why the first visible runs are useful positive controls and why the later restart rows cross into the failure pattern. The fix recommendation should explain the boundary between the state transition that creates the bad coordinates and the paint path that makes the symptom visible, so the engineer does not ship a cosmetic paint-only workaround that hides the underlying restart bug.


## Evidence Traceability

Include a compact audit trail inside `report.md` so the engineer can trace the diagnosis back to the supplied fixtures without rerunning the game. Use a table or clearly structured bullets that connect at least six findings to the relevant reproduction step, observation-log row or paint-event sequence, visible symptom, suspected class/method, recommendation, and measurable retest criterion.

This traceability section is not a substitute for the main investigation. It should make the reasoning checkable against bundled assets and concrete row ids, timestamps, event sequence numbers, or numeric values rather than restating the bug in generic prose.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/report.md` (declared as `environment/submission/report.md`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `qa_bug_report`: `/workspace/public-assets/brief/qa-bug-report.md` markdown
- `repro_steps`: `/workspace/public-assets/repro/repro-steps.md` markdown
- `multi_run_observation_log`: `/workspace/public-assets/fixtures/multi-run-observation-log.csv` csv
- `paint_event_trace`: `/workspace/public-assets/fixtures/paint-event-trace.jsonl` jsonl
- `runtime_env`: `/workspace/public-assets/repro/runtime-env.txt` text
- `diagnosis_guidance`: `/workspace/public-assets/spec/diagnosis-guidance.yaml` yaml

- `investigation_report_requirements`: `/workspace/public-assets/spec/investigation-report-requirements.md` markdown
