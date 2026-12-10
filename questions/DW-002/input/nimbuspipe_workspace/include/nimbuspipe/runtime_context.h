#pragma once

#include "nimbuspipe/stream_context.h"

namespace nimbuspipe::runtime {

class RouteQueue;

class RuntimeContext {
 public:
  StreamContext& stream_context();
  RouteQueue& route_queue();
};

}  // namespace nimbuspipe::runtime
