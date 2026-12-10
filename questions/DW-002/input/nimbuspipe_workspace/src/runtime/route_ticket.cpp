#include "nimbuspipe/route_ticket.h"

namespace nimbuspipe::runtime {

RouteTicket::RouteTicket(std::string id, std::string group) : id_(std::move(id)), group_(std::move(group)) {}
const std::string& RouteTicket::id() const { return id_; }
const std::string& RouteTicket::group() const { return group_; }
std::string RouteTicket::text() const { return "route-ticket:" + group_ + ":" + id_; }

}  // namespace nimbuspipe::runtime
