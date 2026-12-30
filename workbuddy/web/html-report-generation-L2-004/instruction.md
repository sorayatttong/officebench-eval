# Web-Bench Task T04

Based on the attachments, build a self-contained HTML itinerary report with a working print/export action. The page should be useful as a traveler handoff on desktop, mobile, and print/PDF.

Use the attached content brief and table schema as the source of truth. Include all itinerary entries in order, preserve the current row called out by the schema, and keep clear labels for date/time, location, activity, transportation, and notes. Add day-level grouping or summaries for Day 1 and Day 2, and surface high-priority traveler risks such as reservations, station timing, crowded venues, rain backup, luggage pickup, and return ticket details. Near the top of the report, include a compact current-leg or next-action summary that helps a traveler quickly answer where they are in the trip and what needs attention next.

The export action should be visible near the schedule, should trigger a real print/export path tied to the itinerary, and should not appear as an interactive control in print output. At around 390px width, the title, current leg, schedule details, and export action should remain readable and operable.

## Output

Create the required artifact inside `/workspace`:

- `/workspace/www/index.html`

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `itinerary_content_brief`: `/workspace/public-assets/spec/itinerary-content-brief.md`
- `table_schema`: `/workspace/public-assets/spec/table-schema.yaml`
- `export_semantics`: `/workspace/public-assets/spec/export-semantics.md`
- `mobile_reading_notes`: `/workspace/public-assets/spec/mobile-reading-notes.md`
- `html_dom_outline`: `/workspace/public-assets/source/html-dom-outline.md`
- `print_export_requirements`: `/workspace/public-assets/spec/print-export-requirements.md`
