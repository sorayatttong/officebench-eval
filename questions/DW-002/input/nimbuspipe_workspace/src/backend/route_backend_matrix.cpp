#include "nimbuspipe/backend_choice.h"

namespace nimbuspipe::backend {

const char* backend_kind_name(BackendKind kind) {
  switch (kind) {
    case BackendKind::DevicePacketRoute: return "device-packet-route";
    case BackendKind::HostBufferedRoute: return "host-buffered-route";
    case BackendKind::DeferredRoute: return "deferred-route";
  }
  return "unknown-route-backend";
}

}  // namespace nimbuspipe::backend
