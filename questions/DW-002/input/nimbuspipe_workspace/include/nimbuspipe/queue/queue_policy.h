#pragma once

#include "nimbuspipe/route_request.h"

namespace nimbuspipe::runtime {

bool should_defer_route(const NormalizedRoute& route);
bool should_prefer_host(const NormalizedRoute& route);

}  // namespace nimbuspipe::runtime
