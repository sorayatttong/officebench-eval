from __future__ import annotations

from nimbuspipe._generated.binding_index import BINDINGS


def rows_by_family() -> dict[str, list[dict[str, object]]]:
    grouped: dict[str, list[dict[str, object]]] = {}
    for row in BINDINGS:
        grouped.setdefault(str(row["family"]), []).append(row)
    return grouped
