from __future__ import annotations

from nimbuspipe.collectives.exchange import exchange_async


def exchange(payload, *, group=None):
    """Short compatibility spelling for exchange_async."""
    return exchange_async(payload, group=group)
