#pragma once

#include <cstdint>
#include <string>

namespace nimbuspipe::runtime {

struct RouteOptionsView {
  std::string group;
  std::string mode;
  int priority;
  std::string stream_name;
};

struct RouteRequest {
  std::string api_name;
  std::string payload_type;
  std::int64_t payload_bytes;
  RouteOptionsView options;
  int dispatch_id;
  std::string request_id() const;
};

struct NormalizedRoute {
  RouteRequest request;
  std::int64_t payload_bytes;
  bool force_host;
  bool deferred;
  const std::string& group() const;
  std::string request_id() const;
};

}  // namespace nimbuspipe::runtime
