#pragma once

#include "nimbuspipe/runtime_context.h"

namespace nimbuspipe::runtime {

class RuntimeBridge {
 public:
  static RuntimeBridge& current();
  RuntimeContext& context();
  RouteQueue& route_queue();

 private:
  RuntimeContext context_;
};

}  // namespace nimbuspipe::runtime
