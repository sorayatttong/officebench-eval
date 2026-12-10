# Generated from public collective descriptors; committed for source review.
from __future__ import annotations

from nimbuspipe import _native


def submit_exchange(record: dict[str, object]) -> str:
    return _native.call_collective_binding("np_exchange_submit", {**record, "dispatch_id": 61})


def submit_gather(record: dict[str, object]) -> str:
    return _native.call_collective_binding("np_gather_submit", {**record, "dispatch_id": 62})
