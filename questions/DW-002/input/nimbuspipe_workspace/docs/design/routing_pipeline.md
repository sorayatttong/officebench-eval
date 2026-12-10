# Routing pipeline notes

Routing requests pass through conceptual stages: API argument handling, binding
conversion, runtime submission, queue state observation, backend choice, and
implementation-specific work. Older diagrams placed backend choice near route
plan creation; newer source files keep that decision close to queue state.

When a document and the current source phrase a stage differently, use the source
for the exact call site and use the document only for terminology.
