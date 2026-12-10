from __future__ import annotations

from typing import Any

from nimbuspipe._generated import collective_bindings


def gather_async(payload: Any, *, root: int = 0) -> str:
    record = {"op": "gather_async", "root": root, "payload_type": type(payload).__name__}
    return collective_bindings.submit_gather(record)
