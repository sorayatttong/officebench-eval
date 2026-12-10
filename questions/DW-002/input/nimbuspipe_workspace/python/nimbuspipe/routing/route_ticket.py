from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RouteTicket:
    ticket_id: str
    group: str
    queued: bool = True

    def status_key(self) -> str:
        return f"{self.group}:{self.ticket_id}"
