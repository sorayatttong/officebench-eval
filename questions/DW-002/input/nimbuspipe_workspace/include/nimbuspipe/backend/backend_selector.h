#pragma once

#include "nimbuspipe/backend_choice.h"
#include "nimbuspipe/route_request.h"
#include "nimbuspipe/state/window_state.h"
#include "nimbuspipe/stream_context.h"

namespace nimbuspipe::backend {

BackendChoice choose_route_backend(
    const runtime::NormalizedRoute& route,
    const runtime::StreamContext& stream_context,
    const runtime::WindowSnapshot& window);

}  // namespace nimbuspipe::backend
