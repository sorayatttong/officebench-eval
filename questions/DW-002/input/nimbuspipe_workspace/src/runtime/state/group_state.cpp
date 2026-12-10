#include "nimbuspipe/state/group_state.h"

namespace nimbuspipe::runtime {

GroupSnapshot GroupState::snapshot(const std::string& group) const {
  bool ready = group != "offline";
  int active = group == "default" ? 1 : 2;
  return GroupSnapshot{group, ready, active};
}

}  // namespace nimbuspipe::runtime
