namespace nimbuspipe::cuda_backend {

struct RoutePacketBatch;
struct CudaLaunchPlan { dim3 grid; dim3 block; int shared_bytes; void* stream; };

__global__ void route_small_group_kernel(int group_size) {
  int lane = threadIdx.x;
  if (lane < group_size) {
    (void)lane;
  }
}

void launch_small_group_route(const RoutePacketBatch& batch, CudaLaunchPlan plan) {
  (void)batch;
  route_small_group_kernel<<<plan.grid, plan.block, plan.shared_bytes, plan.stream>>>(4);
}

}  // namespace nimbuspipe::cuda_backend
