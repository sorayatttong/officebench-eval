#pragma once

#include <string_view>

#include "nimbuspipe/route_request.h"
#include "nimbuspipe/route_ticket.h"

namespace nimbuspipe::bindings {

struct BindingResult {
  bool found;
  runtime::RouteTicket ticket;
  static BindingResult not_found(std::string_view name);
};

BindingResult call_route_binding(std::string_view name, runtime::RouteRequest record);

}  // namespace nimbuspipe::bindings
