# Generated from public binding descriptors; committed for source review.
from __future__ import annotations

from nimbuspipe import _native
from nimbuspipe._generated.route_schema import RouteRequestRecord

_BINDING_NAME = "np_route_submit"
_DISPATCH_ID = 41


def submit_route_request(record: RouteRequestRecord) -> str:
    if record.dispatch_id is None:
        record = record.with_dispatch_id(_DISPATCH_ID)
    return _native.call_route_binding(_BINDING_NAME, record.to_native_dict())


def route_status(record: RouteRequestRecord) -> str:
    status_record = record.with_dispatch_id(43)
    return _native.call_route_binding("np_route_status", status_record.to_native_dict())
