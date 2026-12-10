#pragma once

#include <cstdint>
#include <string>

#include "nimbuspipe/state/group_state.h"

namespace nimbuspipe::runtime {

struct WindowSnapshot {
  GroupSnapshot group;
  std::int64_t payload_bytes;
  int small_route_count;
};

class WindowState {
 public:
  WindowSnapshot observe(const std::string& group, std::int64_t payload_bytes);

 private:
  GroupState group_state_;
};

}  // namespace nimbuspipe::runtime
