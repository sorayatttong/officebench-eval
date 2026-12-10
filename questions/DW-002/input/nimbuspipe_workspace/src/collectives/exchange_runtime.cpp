#include <string>

namespace nimbuspipe::collectives {

struct ExchangeRequest { std::string group; };
struct ExchangeTicket { std::string text; };

ExchangeTicket exchange_async(ExchangeRequest request) {
  return ExchangeTicket{"exchange-ticket:" + request.group};
}

}  // namespace nimbuspipe::collectives
