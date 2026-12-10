#pragma once

#include <string>

namespace nimbuspipe::runtime {

class RouteTicket {
 public:
  RouteTicket(std::string id, std::string group);
  const std::string& id() const;
  const std::string& group() const;
  std::string text() const;

 private:
  std::string id_;
  std::string group_;
};

}  // namespace nimbuspipe::runtime
