#include "nimbuspipe/backend/backend_selector.h"

#include "nimbuspipe/queue/queue_policy.h"

namespace nimbuspipe::backend {

namespace {
struct RouteFacts {
  bool wants_device;
  bool group_ready;
  bool small_window;
  bool host_requested;
  bool deferred;
};

RouteFacts collect_route_facts(
    const runtime::NormalizedRoute& route,
    const runtime::StreamSnapshot& stream,
    const runtime::WindowSnapshot& window) {
  return RouteFacts{
      stream.device_available && route.request.options.mode != "host",
      window.group.ready,
      window.small_route_count <= 4,
      route.force_host,
      route.deferred};
}
}  // namespace

BackendChoice choose_route_backend(
    const runtime::NormalizedRoute& route,
    const runtime::StreamContext& stream_context,
    const runtime::WindowSnapshot& window) {
  auto stream = stream_context.snapshot_for(route.request.options.stream_name, route.request.options.priority);
  auto facts = collect_route_facts(route, stream, window);
  if (facts.deferred || !facts.group_ready) {
    return BackendChoice{BackendKind::DeferredRoute, "group not ready or route deferred"};
  }
  if (!facts.host_requested && facts.wants_device && facts.small_window) {
    return BackendChoice{BackendKind::DevicePacketRoute, "device packet route for current window"};
  }
  return BackendChoice{BackendKind::HostBufferedRoute, "host buffered route fallback"};
}

}  // namespace nimbuspipe::backend
