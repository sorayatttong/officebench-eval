#pragma once

#include <string>

namespace nimbuspipe::runtime {

struct StreamSnapshot {
  std::string name;
  int priority;
  bool device_available;
};

class StreamContext {
 public:
  StreamSnapshot snapshot_for(const std::string& stream_name, int priority) const;
};

}  // namespace nimbuspipe::runtime
