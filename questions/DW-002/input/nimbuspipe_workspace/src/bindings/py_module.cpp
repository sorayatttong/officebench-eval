#include <pybind11/pybind11.h>

namespace py = pybind11;

void bind_route_module(py::module_& m);
void bind_collective_module(py::module_& m);
void bind_descriptor_registry(py::module_& m);

PYBIND11_MODULE(_native, m) {
  m.doc() = "NimbusPipe native binding surface";
  bind_route_module(m);
  bind_collective_module(m);
  bind_descriptor_registry(m);
}
