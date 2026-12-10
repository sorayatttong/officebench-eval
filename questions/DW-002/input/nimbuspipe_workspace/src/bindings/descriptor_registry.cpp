#include <pybind11/pybind11.h>

namespace py = pybind11;

void bind_descriptor_registry(py::module_& m) {
  m.def("binding_table_version", []() { return "route-descriptors-v3"; });
  m.def("registered_binding_families", []() { return py::make_tuple("routing", "collectives"); });
}
