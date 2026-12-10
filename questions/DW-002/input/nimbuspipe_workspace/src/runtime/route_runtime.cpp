#include "nimbuspipe/route_api.h"

#include "nimbuspipe/runtime_bridge.h"
#include "nimbuspipe/queue/route_queue.h"

namespace nimbuspipe::runtime {

NormalizedRoute normalize_route_request(RouteRequest&& request);

RouteTicket np_route_submit(RouteRequest&& request) {
  auto normalized = normalize_route_request(std::move(request));
  auto& bridge = RuntimeBridge::current();
  return bridge.route_queue().submit(std::move(normalized));
}

RouteTicket np_route_submit_with_context(RouteRequest&& request, RuntimeContext* context) {
  auto normalized = normalize_route_request(std::move(request));
  return context->route_queue().submit(std::move(normalized));
}

RouteTicket np_route_status(RouteRequest&& request) {
  return RouteTicket("status:" + request.request_id(), request.options.group);
}

}  // namespace nimbuspipe::runtime
