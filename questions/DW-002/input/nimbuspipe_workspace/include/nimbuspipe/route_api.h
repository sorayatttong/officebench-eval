#pragma once

#include "nimbuspipe/route_request.h"
#include "nimbuspipe/route_ticket.h"
#include "nimbuspipe/runtime_context.h"

namespace nimbuspipe::runtime {

RouteTicket np_route_submit(RouteRequest&& request);
RouteTicket np_route_submit_with_context(RouteRequest&& request, RuntimeContext* context);
RouteTicket np_route_status(RouteRequest&& request);

}  // namespace nimbuspipe::runtime
