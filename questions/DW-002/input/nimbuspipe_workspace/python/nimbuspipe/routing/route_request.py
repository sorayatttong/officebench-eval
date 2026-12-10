from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any

from nimbuspipe.options import RouteOptions


def _payload_size(payload: Any) -> int:
    if hasattr(payload, "nbytes"):
        return int(payload.nbytes)
    if hasattr(payload, "__len__"):
        return int(len(payload))
    return 1


@dataclass(frozen=True)
class RouteRequestRecord:
    api_name: str
    payload_type: str
    payload_bytes: int
    options: dict[str, object]
    dispatch_id: int | None = None

    @classmethod
    def from_payload(cls, *, api_name: str, payload: Any, options: RouteOptions) -> "RouteRequestRecord":
        return cls(
            api_name=api_name,
            payload_type=type(payload).__name__,
            payload_bytes=_payload_size(payload),
            options=options.to_binding_dict(),
        )

    def with_dispatch_id(self, dispatch_id: int) -> "RouteRequestRecord":
        return replace(self, dispatch_id=dispatch_id)

    def to_native_dict(self) -> dict[str, object]:
        return {
            "api_name": self.api_name,
            "payload_type": self.payload_type,
            "payload_bytes": self.payload_bytes,
            "options": self.options,
            "dispatch_id": self.dispatch_id,
        }
