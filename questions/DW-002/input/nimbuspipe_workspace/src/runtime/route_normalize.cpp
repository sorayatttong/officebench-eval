#include "nimbuspipe/route_request.h"

#include "nimbuspipe/queue/queue_policy.h"

namespace nimbuspipe::runtime {

NormalizedRoute normalize_route_request(RouteRequest&& request) {
  bool host = request.options.mode == "host";
  bool deferred = request.options.mode == "defer";
  NormalizedRoute route{std::move(request), request.payload_bytes, host, deferred};
  if (should_prefer_host(route)) route.force_host = true;
  if (should_defer_route(route)) route.deferred = true;
  return route;
}

const std::string& NormalizedRoute::group() const { return request.options.group; }
std::string NormalizedRoute::request_id() const { return request.request_id(); }
std::string RouteRequest::request_id() const { return api_name + ":" + options.group + ":" + std::to_string(dispatch_id); }

}  // namespace nimbuspipe::runtime
