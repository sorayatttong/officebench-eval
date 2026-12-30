# Web-Bench Task T29

Based on the notes in the attachments, please build an ion-cloud simulator. Particles should stay inside the container, settle to stable speeds after collisions, not jitter in the corners, and there should be a simple observable metric or debug readout so it's easy to confirm particles aren't clipping through walls, blowing up in speed, or getting stuck.

## Repro Scenario Requirements

The simulator must make the bundled QA scenarios directly selectable in the UI:

- `shipping_default`
- `wall_stress_capture`
- `dense_cluster_capture`

Use the seeds, particle counts, damping, wall bounce, and chamber dimensions from `parameter-snapshots.json`. The wall-stress run must visibly address the three boundary cases from `boundary-case-matrix.csv`: `BC-01` right-wall penetration, `BC-02` top-wall speed rebound, and `BC-03` dense upper-right corner sticking.

The live diagnostics panel should expose enough readings to audit those cases without opening DevTools. Include labels for the scenario id, seed, particle count, breach/penetration count, max penetration, average speed before/after contact, max speed or energy cap, corner stuck/jitter count, and the current frame-state reference (`FS-02`, `FS-03`, or `FS-04`) when a stress scenario is active.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Delivery Constraints

- The deliverable must open directly under a static file server; don't rely on a Node.js backend, npm build steps, external CDNs, or network downloads for dependencies.
- If you need to split out CSS, JavaScript, or data-processing files, put them inside the inspected directory and reference them from the entry HTML using relative paths.

## Public Assets

- `symptom-report`: `/workspace/public-assets/brief/symptom-report.md` markdown
- `wall-stress-protocol`: `/workspace/public-assets/repro/wall-stress-protocol.md` markdown
- `boundary-case-matrix`: `/workspace/public-assets/repro/boundary-case-matrix.csv` csv
- `parameter-snapshots`: `/workspace/public-assets/data/parameter-snapshots.json` json
- `observation-log`: `/workspace/public-assets/logs/observation-log.csv` csv
- `frame-states`: `/workspace/public-assets/repro/frame-states.json` json
