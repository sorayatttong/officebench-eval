namespace nimbuspipe::cuda_backend {

__global__ void route_observer_kernel(int* observations, int count) {
  int idx = blockIdx.x * blockDim.x + threadIdx.x;
  if (idx < count) {
    observations[idx] = count - idx;
  }
}

}  // namespace nimbuspipe::cuda_backend
