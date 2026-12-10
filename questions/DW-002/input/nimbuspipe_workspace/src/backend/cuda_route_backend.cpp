#include "nimbuspipe/backend/cuda_route_backend.h"

namespace nimbuspipe::cuda_backend {
struct RoutePacketBatch;
struct CudaLaunchPlan;
void launch_route_packets(const RoutePacketBatch& batch, CudaLaunchPlan plan);
void launch_small_group_route(const RoutePacketBatch& batch, CudaLaunchPlan plan);
}

namespace nimbuspipe::backend {

struct DeviceBatchBuilder {
  static cuda_backend::RoutePacketBatch from_route(const runtime::NormalizedRoute& route);
  static cuda_backend::CudaLaunchPlan plan_for(const runtime::StreamSnapshot& stream);
};

void submit_cuda_route(const runtime::NormalizedRoute& route, const runtime::StreamSnapshot& stream) {
  auto batch = DeviceBatchBuilder::from_route(route);
  auto plan = DeviceBatchBuilder::plan_for(stream);
  cuda_backend::launch_route_packets(batch, plan);
}

void submit_cuda_small_group_route(const runtime::NormalizedRoute& route, const runtime::StreamSnapshot& stream) {
  auto batch = DeviceBatchBuilder::from_route(route);
  auto plan = DeviceBatchBuilder::plan_for(stream);
  cuda_backend::launch_small_group_route(batch, plan);
}

}  // namespace nimbuspipe::backend
