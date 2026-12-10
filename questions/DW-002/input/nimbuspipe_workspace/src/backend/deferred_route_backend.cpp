#include "nimbuspipe/backend/host_route_backend.h"

namespace nimbuspipe::backend {

bool deferred_route_can_resume(const runtime::NormalizedRoute& route) {
  return !route.deferred && route.request.options.group != "offline";
}

}  // namespace nimbuspipe::backend
