#include "nimbuspipe/route_request.h"

#include <pybind11/pybind11.h>

namespace py = pybind11;
namespace rt = nimbuspipe::runtime;

rt::RouteRequest convert_route_record(const py::dict& record) {
  auto options = record["options"].cast<py::dict>();
  rt::RouteOptionsView option_view{
      options["group"].cast<std::string>(),
      options["mode"].cast<std::string>(),
      options["priority"].cast<int>(),
      options["stream_name"].cast<std::string>()};
  return rt::RouteRequest{
      record["api_name"].cast<std::string>(),
      record["payload_type"].cast<std::string>(),
      record["payload_bytes"].cast<std::int64_t>(),
      option_view,
      record["dispatch_id"].cast<int>()};
}
