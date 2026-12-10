namespace nimbuspipe::cuda_backend {

__global__ void route_reduce_kernel(int* counters, int count) {
  int idx = threadIdx.x;
  if (idx < count) {
    counters[idx] += 1;
  }
}

}  // namespace nimbuspipe::cuda_backend
