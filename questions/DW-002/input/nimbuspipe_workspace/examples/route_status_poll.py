from nimbuspipe._generated.routing_bindings import route_status
from nimbuspipe.routing.route_request import RouteRequestRecord


def describe_status(record: RouteRequestRecord):
    return route_status(record)
