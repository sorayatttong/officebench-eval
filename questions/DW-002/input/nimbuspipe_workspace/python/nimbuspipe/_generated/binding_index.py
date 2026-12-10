from __future__ import annotations

BINDINGS = [
    {"public": "route_async", "binding": "np_route_submit", "dispatch_id": 41, "family": "routing"},
    {"public": "route_status", "binding": "np_route_status", "dispatch_id": 43, "family": "routing"},
    {"public": "exchange_async", "binding": "np_exchange_submit", "dispatch_id": 61, "family": "collectives"},
    {"public": "gather_async", "binding": "np_gather_submit", "dispatch_id": 62, "family": "collectives"},
]


def rows_for_family(family: str) -> list[dict[str, object]]:
    return [row for row in BINDINGS if row["family"] == family]
