#include "nimbuspipe/queue/ticket_store.h"

namespace nimbuspipe::runtime {

std::string TicketStore::reserve(const std::string& request_id) {
  int next = counter_.fetch_add(1);
  return request_id + ":" + std::to_string(next);
}

void TicketStore::mark_submitted(const std::string& ticket_id) {
  (void)ticket_id;
}

}  // namespace nimbuspipe::runtime
