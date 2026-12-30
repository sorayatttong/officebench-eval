# Web-Bench Task T39

Field inspections often have no network, so we need a checklist that works offline — users should be able to keep checking items and filling in notes while disconnected, and once the network is back, see pending-sync and synced statuses.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)
- `/workspace/www/manifest.webmanifest` (declared as `environment/www/manifest.webmanifest`)
- `/workspace/www/sw.js` (declared as `environment/www/sw.js`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `inspection_items`: `/workspace/public-assets/data/inspection-items.json` application/json
- `sync_requirements`: `/workspace/public-assets/spec/sync-requirements.json` application/json
- `offline_story`: `/workspace/public-assets/spec/offline-story.md` text/markdown
- `field_checklist_notes`: `/workspace/public-assets/spec/field-checklist-product-notes.md` text/markdown
