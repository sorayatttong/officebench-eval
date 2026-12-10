from nimbuspipe.aliases import resolve_public_symbol
from nimbuspipe.routing.route_request import RouteRequestRecord
from nimbuspipe.options import RouteOptions


def test_public_symbol_points_to_routing_module():
    assert resolve_public_symbol("route_async").endswith("route_async:route_async")


def test_request_record_has_api_name():
    record = RouteRequestRecord.from_payload(api_name="route_async", payload=[1, 2], options=RouteOptions())
    assert record.api_name == "route_async"
