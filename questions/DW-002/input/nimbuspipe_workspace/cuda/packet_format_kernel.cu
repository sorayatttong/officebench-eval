namespace nimbuspipe::cuda_backend {

__global__ void packet_format_kernel(char* payload, int bytes) {
  int idx = blockIdx.x * blockDim.x + threadIdx.x;
  if (idx < bytes) {
    payload[idx] = payload[idx];
  }
}

}  // namespace nimbuspipe::cuda_backend
