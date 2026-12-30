# Web-Bench Task T52

The mobile booking flow is about to be refactored, and the QA team needs
a Playwright regression pack that preserves the behavior described in the
attached bug ledger, page requirements, and payload requirements.

Build the suite under `/workspace/submission/tests`. It should be runnable
Playwright code, not a prose plan. The tests should target the booking
page as a browser user would: load the page on a phone-sized viewport,
choose the concrete service and slot ids from the attached data, type the
customer details, open the confirmation step, and intercept the booking API
at the network boundary so the emitted payload can be asserted.

The pack must cover the release-blocking regressions in the QA ledger:
blank required fields, sold-out slot selection, invalid appointment dates,
double confirmation of the same slot, editing after the confirmation step,
and restoring a partially completed booking after the user leaves and
returns. These scenarios should share maintainable helper code where it
makes the tests clearer, but the helpers still need to be exercised by the
specs.

The QA lead also asked for a compact review traceability artifact next to the specs. It should map each regression back to the source asset, fixture id, route or viewport control, action, assertion target, and any network or clock control used by the test. The artifact can use any maintainable JSON or Markdown shape; it is for review traceability only and does not replace executable tests.

Avoid brittle shortcuts. Do not use live services, real accounts, SMS, or
external internet. Do not satisfy scenarios by comments, helper-only unit
tests, direct app state mutation, or localStorage seeding that bypasses the
visible booking UI. Time-sensitive assertions should be deterministic.

## Output

Create the required artifact inside `/workspace`:

- `/workspace/submission/tests`

Do not place the final answer only in chat; write the runnable artifact
files.

## Public Assets

- `bug_replay`: `/workspace/public-assets/replay/mobile-booking-bugs.jsonl`
- `test_requirements`: `/workspace/public-assets/spec/test-requirements.md`
- `payload_requirements`: `/workspace/public-assets/spec/payload-requirements.json`
- `page_requirements`: `/workspace/public-assets/spec/page-requirements.json`
- `product_notes`: `/workspace/public-assets/spec/product-notes.md`
