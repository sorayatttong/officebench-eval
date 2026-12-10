#include "nimbuspipe/queue/route_queue.h"

#include "nimbuspipe/backend/backend_selector.h"
#include "nimbuspipe/backend/cuda_route_backend.h"
#include "nimbuspipe/backend/host_route_backend.h"

namespace nimbuspipe::runtime {

RouteQueue::RouteQueue(StreamContext& stream_context) : stream_context_(stream_context) {}

RouteTicket RouteQueue::submit(NormalizedRoute route) {
  auto ticket_id = ticket_store_.reserve(route.request_id());
  auto window = window_state_.observe(route.group(), route.payload_bytes);
  auto choice = backend::choose_route_backend(route, stream_context_, window);
  pending_.push(RouteWorkItem{ticket_id, std::move(route), choice});
  ticket_store_.mark_submitted(ticket_id);
  return RouteTicket(ticket_id, window.group.group);
}

bool RouteQueue::drain_once() {
  if (pending_.empty()) return false;
  auto item = std::move(pending_.front());
  pending_.pop();
  auto stream = stream_context_.snapshot_for(item.route.request.options.stream_name, item.route.request.options.priority);
  if (item.choice.kind == backend::BackendKind::DevicePacketRoute) {
    backend::submit_cuda_route(item.route, stream);
  } else if (item.choice.kind == backend::BackendKind::HostBufferedRoute) {
    backend::submit_host_buffered_route(item.route);
  } else {
    backend::park_deferred_route(item.route);
  }
  return true;
}

}  // namespace nimbuspipe::runtime
