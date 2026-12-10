from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class StreamToken:
    name: str
    priority: int = 0

    def binding_view(self) -> dict[str, object]:
        return {"name": self.name, "priority": self.priority}


def current_stream() -> StreamToken:
    return StreamToken("default", priority=0)


def stream_for_group(group: str, *, priority: int = 0) -> StreamToken:
    clean = group.replace("/", "-") or "default"
    return StreamToken(f"group:{clean}", priority=priority)
