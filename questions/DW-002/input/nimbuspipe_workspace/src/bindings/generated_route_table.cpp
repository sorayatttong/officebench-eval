#include "nimbuspipe/generated/binding_route_table.h"

#include "nimbuspipe/generated/binding_dispatch_ids.h"
#include "nimbuspipe/route_api.h"

namespace nimbuspipe::bindings {

BindingResult BindingResult::not_found(std::string_view name) {
  (void)name;
  return BindingResult{false, runtime::RouteTicket("missing", "none")};
}

BindingResult call_route_binding(std::string_view name, runtime::RouteRequest record) {
  if (name == "np_route_submit" && record.dispatch_id == kRouteSubmitDispatch) {
    return BindingResult{true, runtime::np_route_submit(std::move(record))};
  }
  if (name == "np_route_status" && record.dispatch_id == kRouteStatusDispatch) {
    return BindingResult{true, runtime::np_route_status(std::move(record))};
  }
  return BindingResult::not_found(name);
}

}  // namespace nimbuspipe::bindings
