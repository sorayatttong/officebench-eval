from __future__ import annotations

from nimbuspipe.routing.route_request import RouteRequestRecord

ROUTE_SCHEMA_VERSION = "route-request-v3"
REQUIRED_FIELDS = ("api_name", "payload_type", "payload_bytes", "options", "dispatch_id")

__all__ = ["REQUIRED_FIELDS", "ROUTE_SCHEMA_VERSION", "RouteRequestRecord"]
