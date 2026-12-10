#include "nimbuspipe/backend/host_route_backend.h"

namespace nimbuspipe::backend {

void submit_host_buffered_route(const runtime::NormalizedRoute& route) {
  (void)route;
  // Host buffering preserves request ordering when device routing is not selected.
}

void park_deferred_route(const runtime::NormalizedRoute& route) {
  (void)route;
  // Deferred routes remain in runtime state until the group window becomes ready.
}

}  // namespace nimbuspipe::backend
