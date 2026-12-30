# Web-Bench Task T26

Please build a 3D snow-mountain overlook scene using static HTML/CSS/JavaScript. When the page opens you should see the snow-mountain scene and be able to drag with the mouse to look around, with clear lighting and spatial depth. You can use native Canvas/WebGL or local scripts shipped with the deliverable, but don't rely on external CDNs or network downloads.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Delivery Constraints

- The deliverable must open directly under a static file server; don't rely on a Node.js backend, npm build steps, external CDNs, or network downloads for dependencies.
- If you need to split out CSS, JavaScript, or data-processing files, put them inside the inspected directory and reference them from the entry HTML using relative paths.

## Public Assets

- `scene-brief`: `/workspace/public-assets/brief/mountain-overlook-scene-brief.md` markdown
- `dependency-task-chain`: `/workspace/public-assets/brief/dependency-task-chain.md` markdown
- `camera-lighting-constraints`: `/workspace/public-assets/spec/camera-and-lighting-constraints.yaml` yaml
- `scene-module-cues`: `/workspace/public-assets/data/scene-module-cues.json` json
- `scene-graph`: `/workspace/public-assets/data/scene-graph.json` json
- `scene-build-notes`: `/workspace/public-assets/spec/scene-build-notes.md` text/markdown
