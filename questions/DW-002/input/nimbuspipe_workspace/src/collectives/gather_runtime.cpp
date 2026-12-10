#include <string>

namespace nimbuspipe::collectives {

struct GatherRequest { int root; };
struct GatherTicket { std::string text; };

GatherTicket gather_async(GatherRequest request) {
  return GatherTicket{"gather-ticket:" + std::to_string(request.root)};
}

}  // namespace nimbuspipe::collectives
