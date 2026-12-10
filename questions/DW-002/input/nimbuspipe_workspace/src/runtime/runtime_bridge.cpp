#include "nimbuspipe/runtime_bridge.h"

#include "nimbuspipe/queue/route_queue.h"

namespace nimbuspipe::runtime {

RuntimeBridge& RuntimeBridge::current() {
  static RuntimeBridge bridge;
  return bridge;
}

RuntimeContext& RuntimeBridge::context() { return context_; }

RouteQueue& RuntimeBridge::route_queue() { return context_.route_queue(); }

}  // namespace nimbuspipe::runtime
