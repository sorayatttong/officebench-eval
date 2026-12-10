#include "nimbuspipe/queue/queue_policy.h"

namespace nimbuspipe::runtime {

bool should_defer_route(const NormalizedRoute& route) {
  return route.deferred || route.payload_bytes > 128 * 1024 * 1024;
}

bool should_prefer_host(const NormalizedRoute& route) {
  return route.force_host || route.request.options.stream_name == "host-only";
}

}  // namespace nimbuspipe::runtime
