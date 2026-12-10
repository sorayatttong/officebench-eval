#pragma once

#include <atomic>
#include <string>

namespace nimbuspipe::runtime {

class TicketStore {
 public:
  std::string reserve(const std::string& request_id);
  void mark_submitted(const std::string& ticket_id);

 private:
  std::atomic<int> counter_{2000};
};

}  // namespace nimbuspipe::runtime
