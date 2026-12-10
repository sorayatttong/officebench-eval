#include "nimbuspipe/generated/binding_dispatch_ids.h"

#include <string_view>

namespace nimbuspipe::bindings {

bool collective_dispatch_is_registered(std::string_view name, int dispatch_id) {
  if (name == "np_exchange_submit") return dispatch_id == kExchangeSubmitDispatch;
  if (name == "np_gather_submit") return dispatch_id == kGatherSubmitDispatch;
  return false;
}

}  // namespace nimbuspipe::bindings
