#include "nimbuspipe/stream_context.h"

namespace nimbuspipe::runtime {

StreamSnapshot StreamContext::snapshot_for(const std::string& stream_name, int priority) const {
  bool device_available = stream_name != "host-only";
  return StreamSnapshot{stream_name, priority, device_available};
}

}  // namespace nimbuspipe::runtime
