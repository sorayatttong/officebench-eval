#include <pybind11/pybind11.h>

namespace py = pybind11;

void bind_collective_module(py::module_& m) {
  m.def("call_collective_binding", [](std::string name, py::dict record) {
    (void)record;
    if (name == "np_exchange_submit") return std::string("exchange-ticket-from-binding");
    if (name == "np_gather_submit") return std::string("gather-ticket-from-binding");
    throw py::key_error("unknown collective binding: " + name);
  });
}
