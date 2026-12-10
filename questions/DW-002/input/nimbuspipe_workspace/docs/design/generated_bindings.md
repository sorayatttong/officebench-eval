# Generated binding artifacts

Binding artifacts are generated before release and checked into source packages.
Python files under `_generated/` describe public-to-native names. C++ files under
`src/bindings/` connect those names and dispatch IDs to runtime entry points.

Readers should not need to run the generator to inspect the binding handoff.
