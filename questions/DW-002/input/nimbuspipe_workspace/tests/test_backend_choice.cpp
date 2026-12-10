#include "nimbuspipe/backend_choice.h"

int main() {
  using nimbuspipe::backend::BackendKind;
  BackendKind kind = BackendKind::DevicePacketRoute;
  return kind == BackendKind::DeferredRoute ? 1 : 0;
}
