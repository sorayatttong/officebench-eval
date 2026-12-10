#include "nimbuspipe/route_request.h"

namespace nimbuspipe::runtime {

bool route_request_is_user_visible(const RouteRequest& request) {
  return request.api_name == "route_async" || request.api_name == "route";
}

}  // namespace nimbuspipe::runtime
