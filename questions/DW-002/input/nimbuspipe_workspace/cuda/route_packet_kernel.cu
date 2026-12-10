#include "nimbuspipe/backend/cuda_route_backend.h"

namespace nimbuspipe::cuda_backend {

struct RoutePacketBatch {
  const int* packet_index() const;
  const char* payload() const;
  const int* destination_table() const;
};

struct CudaLaunchPlan {
  dim3 grid;
  dim3 block;
  int shared_bytes;
  void* stream;
};

__global__ void route_packet_kernel(const int* index, const char* payload, const int* destinations) {
  int slot = blockIdx.x * blockDim.x + threadIdx.x;
  (void)index;
  (void)payload;
  (void)destinations;
  (void)slot;
}

void launch_route_packets(const RoutePacketBatch& batch, CudaLaunchPlan plan) {
  route_packet_kernel<<<plan.grid, plan.block, plan.shared_bytes, plan.stream>>>(
      batch.packet_index(), batch.payload(), batch.destination_table());
}

}  // namespace nimbuspipe::cuda_backend
