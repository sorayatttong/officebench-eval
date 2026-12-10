from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RouteStep:
    source_rank: int
    target_rank: int
    bytes_hint: int


@dataclass(frozen=True)
class RoutePlan:
    steps: tuple[RouteStep, ...]
    ordered: bool = True

    @classmethod
    def ring(cls, size: int, *, bytes_hint: int = 0) -> "RoutePlan":
        return cls(tuple(RouteStep(i, (i + 1) % size, bytes_hint) for i in range(size)))

    def payload_bytes_hint(self) -> int:
        return sum(step.bytes_hint for step in self.steps)
