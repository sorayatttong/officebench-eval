# Web-Bench Task T36

I want to build a mobile store booking page where users can pick a service, pick a time slot, fill in their contact info, and confirm submission. Use the bundled service catalog and slot inventory as the source data rather than placeholder services. Full slots shouldn't be selectable, and users need to be able to review their info before submitting. Treat this like a small production booking flow, not a static form: if users go back from review and change service or slot, the review and final payload must update; confirming twice should not create duplicate bookings; and the page should make the selected slot visibly reserved/unavailable after a successful confirmation.


## Booking State Expectations

Make the booking state observable in the page itself. A reviewer should be able to select a service and slot, trigger validation errors, reach review, edit the service and slot, confirm, and then see the submitted booking summary without relying on hidden logs. The final submitted state should include service id, slot id, customer name, phone, duration, price, and a stable booking id.

The flow should be robust to edge cases: the sold-out 13:30 slot stays blocked, review edits recompute price and payload, duplicate confirm does not create a second booking, a confirmed slot becomes unavailable for the current session, and starting a fresh booking clears contact fields while preserving that reserved slot.

On mobile, keep the bottom action area usable without hiding the last form field, validation message, review row, or confirmation summary. If you use a sticky footer, include enough bottom spacing or safe-area handling that the user can still scroll every important row above it.


## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `service_catalog`: `/workspace/public-assets/data/service-catalog.json` application/json
- `slot_inventory`: `/workspace/public-assets/data/slot-inventory.json` application/json
- `mobile_wireframe`: `/workspace/public-assets/design/mobile-wireframe.md` text/markdown
- `validation_rules`: `/workspace/public-assets/spec/validation-rules.md` text/markdown
