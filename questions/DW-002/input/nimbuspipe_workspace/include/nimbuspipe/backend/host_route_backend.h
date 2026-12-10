#pragma once

#include "nimbuspipe/route_request.h"

namespace nimbuspipe::backend {

void submit_host_buffered_route(const runtime::NormalizedRoute& route);
void park_deferred_route(const runtime::NormalizedRoute& route);

}  // namespace nimbuspipe::backend
