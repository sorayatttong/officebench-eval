# Runtime bridge

The runtime bridge keeps Python binding code small and routes submitted work into
runtime services. In this layout, binding code resolves a dispatch symbol and the
runtime source handles queue ownership and state observations.

The bridge is intentionally narrower than the backend implementation. It should
not be described as launching every route by itself.
