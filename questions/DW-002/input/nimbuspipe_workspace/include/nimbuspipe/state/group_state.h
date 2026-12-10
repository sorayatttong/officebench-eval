#pragma once

#include <string>

namespace nimbuspipe::runtime {

struct GroupSnapshot {
  std::string group;
  bool ready;
  int active_routes;
};

class GroupState {
 public:
  GroupSnapshot snapshot(const std::string& group) const;
};

}  // namespace nimbuspipe::runtime
