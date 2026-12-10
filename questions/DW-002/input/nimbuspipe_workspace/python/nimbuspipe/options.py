from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Literal

from nimbuspipe.streams import StreamToken, current_stream

RouteMode = Literal["auto", "fast", "host", "defer"]


@dataclass(frozen=True)
class RouteOptions:
    group: str | None = None
    mode: RouteMode = "auto"
    priority: int | None = None
    stream: StreamToken | None = None

    def with_defaults(self) -> "RouteOptions":
        stream = self.stream if self.stream is not None else current_stream()
        priority = self.priority if self.priority is not None else stream.priority
        group = self.group if self.group is not None else "default"
        return replace(self, group=group, priority=priority, stream=stream)

    def to_binding_dict(self) -> dict[str, object]:
        normalized = self.with_defaults()
        assert normalized.stream is not None
        return {
            "group": normalized.group,
            "mode": normalized.mode,
            "priority": normalized.priority,
            "stream_name": normalized.stream.name,
        }


def coerce_route_options(options: RouteOptions | dict[str, object] | None) -> RouteOptions:
    if options is None:
        return RouteOptions().with_defaults()
    if isinstance(options, RouteOptions):
        return options.with_defaults()
    return RouteOptions(**options).with_defaults()
