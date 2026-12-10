#pragma once

#include <queue>

#include "nimbuspipe/backend_choice.h"
#include "nimbuspipe/queue/ticket_store.h"
#include "nimbuspipe/route_request.h"
#include "nimbuspipe/route_ticket.h"
#include "nimbuspipe/state/window_state.h"
#include "nimbuspipe/stream_context.h"

namespace nimbuspipe::runtime {

struct RouteWorkItem {
  std::string ticket_id;
  NormalizedRoute route;
  backend::BackendChoice choice;
};

class RouteQueue {
 public:
  RouteQueue(StreamContext& stream_context);
  RouteTicket submit(NormalizedRoute route);
  bool drain_once();

 private:
  StreamContext& stream_context_;
  WindowState window_state_;
  TicketStore ticket_store_;
  std::queue<RouteWorkItem> pending_;
};

}  // namespace nimbuspipe::runtime
