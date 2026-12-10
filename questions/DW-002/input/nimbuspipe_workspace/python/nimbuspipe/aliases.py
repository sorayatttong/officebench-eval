from __future__ import annotations

_PUBLIC_SYMBOLS = {
    "route": "nimbuspipe.routing.route_async:route_async",
    "route_async": "nimbuspipe.routing.route_async:route_async",
    "route_batch": "nimbuspipe.routing.batch_route:route_batch",
    "exchange_async": "nimbuspipe.collectives.exchange:exchange_async",
    "gather_async": "nimbuspipe.collectives.gather:gather_async",
}


def resolve_public_symbol(name: str) -> str:
    try:
        return _PUBLIC_SYMBOLS[name]
    except KeyError as exc:
        raise KeyError(f"unknown NimbusPipe public symbol: {name}") from exc


def list_public_symbols() -> tuple[str, ...]:
    return tuple(sorted(_PUBLIC_SYMBOLS))
