from __future__ import annotations

from typing import Any

from nimbuspipe._generated import collective_bindings
from nimbuspipe.options import RouteOptions, coerce_route_options


def exchange_async(payload: Any, *, group: str | None = None, mode: str = "auto") -> str:
    options = coerce_route_options(RouteOptions(group=group, mode=mode))
    record = {"op": "exchange_async", "payload_type": type(payload).__name__, "options": options.to_binding_dict()}
    return collective_bindings.submit_exchange(record)
