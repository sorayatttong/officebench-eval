namespace nimbuspipe::cuda_backend {

__global__ void route_window_kernel(int* windows, int window_count) {
  int idx = blockIdx.x * blockDim.x + threadIdx.x;
  if (idx < window_count) {
    windows[idx] = idx;
  }
}

}  // namespace nimbuspipe::cuda_backend
