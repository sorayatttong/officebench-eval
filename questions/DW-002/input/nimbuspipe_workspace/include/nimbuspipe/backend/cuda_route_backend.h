#pragma once

#include "nimbuspipe/route_request.h"
#include "nimbuspipe/route_ticket.h"
#include "nimbuspipe/stream_context.h"

namespace nimbuspipe::backend {

void submit_cuda_route(const runtime::NormalizedRoute& route, const runtime::StreamSnapshot& stream);
void submit_cuda_small_group_route(const runtime::NormalizedRoute& route, const runtime::StreamSnapshot& stream);

}  // namespace nimbuspipe::backend
