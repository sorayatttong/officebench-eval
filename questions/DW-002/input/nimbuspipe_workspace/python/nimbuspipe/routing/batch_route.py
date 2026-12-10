from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from nimbuspipe.routing.route_async import route_async


def route_batch(payloads: Iterable[Any], **kwargs) -> list[str]:
    """Submit each payload through the public route function."""
    tickets: list[str] = []
    for payload in payloads:
        tickets.append(route_async(payload, **kwargs))
    return tickets
