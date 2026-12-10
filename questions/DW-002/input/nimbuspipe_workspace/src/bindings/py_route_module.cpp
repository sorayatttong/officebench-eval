#include <pybind11/pybind11.h>

#include "nimbuspipe/generated/binding_route_table.h"

namespace py = pybind11;
namespace nb = nimbuspipe::bindings;

void bind_route_module(py::module_& m) {
  m.def("call_route_binding", [](std::string name, py::dict record) {
    auto route = convert_route_record(record);
    auto result = nb::call_route_binding(name, std::move(route));
    if (!result.found) {
      throw py::key_error("unknown route binding: " + name);
    }
    return result.ticket.text();
  });
}
