#pragma once

#include <string>

namespace nimbuspipe::backend {

enum class BackendKind {
  DevicePacketRoute,
  HostBufferedRoute,
  DeferredRoute,
};

struct BackendChoice {
  BackendKind kind;
  std::string reason;
};

}  // namespace nimbuspipe::backend
