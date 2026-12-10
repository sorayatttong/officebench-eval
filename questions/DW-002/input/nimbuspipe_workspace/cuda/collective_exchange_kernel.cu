namespace nimbuspipe::cuda_backend {

__global__ void collective_exchange_kernel(int* slots, int slot_count) {
  int idx = blockIdx.x * blockDim.x + threadIdx.x;
  if (idx < slot_count) {
    slots[idx] = idx % 8;
  }
}

}  // namespace nimbuspipe::cuda_backend
