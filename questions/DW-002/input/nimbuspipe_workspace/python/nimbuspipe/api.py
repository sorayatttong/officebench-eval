"""Public entry points re-exported by the NimbusPipe package."""

from nimbuspipe.aliases import resolve_public_symbol
from nimbuspipe.routing.batch_route import route_batch
from nimbuspipe.routing.route_async import route_async

# The short name is kept for callers that imported it before the package split.
route = route_async

__all__ = ["resolve_public_symbol", "route", "route_async", "route_batch"]
