# Backend choice

Backend selection uses route options, stream information, and a small window of
observed group state. Device packet routing is preferred for ready groups with
small windows when the stream can use the device path. Host buffering and
deferred routes remain valid outcomes for other facts.

Examples may force one branch for demonstration. The selector source is the
place to check branch conditions for the current tree.
