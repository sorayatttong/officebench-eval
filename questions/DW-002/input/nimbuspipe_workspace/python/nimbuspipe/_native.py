"""Stub for the native extension module in source distributions.

Source packages include generated binding tables so readers can inspect the
bridge without building the extension. Importing this stub is not a way to
observe runtime behavior.
"""


def call_route_binding(name: str, record: dict[str, object]) -> str:
    raise RuntimeError(f"native route binding {name!r} is unavailable in source form")


def call_collective_binding(name: str, record: dict[str, object]) -> str:
    raise RuntimeError(f"native collective binding {name!r} is unavailable in source form")


def binding_table_version() -> str:
    return "checked-in-source-table"
