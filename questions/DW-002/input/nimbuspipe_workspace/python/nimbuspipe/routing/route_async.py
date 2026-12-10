from __future__ import annotations

from typing import Any

from nimbuspipe._generated import routing_bindings
from nimbuspipe.options import RouteOptions, coerce_route_options
from nimbuspipe.routing.route_request import RouteRequestRecord
from nimbuspipe.routing.route_validation import validate_route_request


def route_async(
    payload: Any,
    *,
    group: str | None = None,
    mode: str = "auto",
    priority: int | None = None,
    stream=None,
) -> str:
    """Submit a routing request and return a ticket string without blocking."""
    options = coerce_route_options(RouteOptions(group=group, mode=mode, priority=priority, stream=stream))
    request = RouteRequestRecord.from_payload(api_name="route_async", payload=payload, options=options)
    validate_route_request(request)
    return routing_bindings.submit_route_request(request)
