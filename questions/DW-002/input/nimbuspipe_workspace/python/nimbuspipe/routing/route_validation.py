from __future__ import annotations

from nimbuspipe.errors import RouteValidationError
from nimbuspipe.routing.route_request import RouteRequestRecord

_ALLOWED_MODES = {"auto", "fast", "host", "defer"}


def validate_route_request(record: RouteRequestRecord) -> None:
    if record.payload_bytes < 0:
        raise RouteValidationError("payload_bytes must be non-negative")
    if record.options["mode"] not in _ALLOWED_MODES:
        raise RouteValidationError(f"unsupported route mode: {record.options['mode']}")
    if not record.api_name:
        raise RouteValidationError("api_name is required")
