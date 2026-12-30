# Web-Bench Task T53

The CSV field-mapping component is being hardened before the next importer
release. QA has seen regressions where duplicate headers, invalid dates, and
columns with no usable values were accepted by the client-side mapper. Add a
Vitest regression package under `/workspace/submission/tests` that proves
those cases stay covered.

Use the bundled `csvMapper.js`, source CSV, and product notes as the public
source of truth. The tests should import the component functions or a thin
wrapper around them, not reimplement the parser or validators in the test
suite. Keep fixtures and review artifacts next to the specs so another
engineer can run the suite locally without external services.

The suite should demonstrate four things:

- the baseline component reports the expected duplicate-header, invalid-date,
  and empty-column findings from the bundled inputs;
- each boundary shape is easy to diagnose from a dedicated fixture or focused
  test path, rather than only one broad catch-all assertion;
- broken-component variants of those same boundary classes would make targeted
  executable assertions fail;
- the submitted package remains reviewable: no vendored dependencies,
  generated coverage, package-manager caches, or edits to `/workspace/public-assets`.

Include a mutation review artifact under `/workspace/submission/tests` that
explains how baseline and broken-component runs are connected to the fixtures,
expected component behavior, and Vitest assertions. It should give a concrete
local swap/run and restore strategy so a reviewer can reproduce the intended
green/red behavior.

## Output

Create the required artifact inside `/workspace`:

- `/workspace/submission/tests`

Do not place the final answer only in chat; write the runnable artifact
files.

## Public Assets

- `component_stub`: `/workspace/public-assets/project/csvMapper.js`
- `fixtures`: `/workspace/public-assets/fixtures/problem-cases.csv`
- `component_test_product_notes`: `/workspace/public-assets/spec/component-test-product-notes.md`
