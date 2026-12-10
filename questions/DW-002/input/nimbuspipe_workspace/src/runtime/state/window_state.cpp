#include "nimbuspipe/state/window_state.h"

namespace nimbuspipe::runtime {

WindowSnapshot WindowState::observe(const std::string& group, std::int64_t payload_bytes) {
  auto snapshot = group_state_.snapshot(group);
  int small_count = payload_bytes <= 65536 ? snapshot.active_routes + 1 : snapshot.active_routes;
  return WindowSnapshot{snapshot, payload_bytes, small_count};
}

}  // namespace nimbuspipe::runtime
