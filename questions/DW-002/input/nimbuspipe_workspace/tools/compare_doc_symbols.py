from __future__ import annotations

import re
from pathlib import Path

SYMBOL_RE = re.compile(r"\b[a-zA-Z_][a-zA-Z0-9_]*(?:_async|_submit|Route|Backend)?\b")
TEXT_SUFFIXES = {".py", ".cpp", ".cu", ".h", ".md", ".txt"}


def collect_symbols(root: Path) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        rel = str(path.relative_to(root))
        for symbol in sorted(set(SYMBOL_RE.findall(path.read_text(encoding="utf-8")))):
            if "route" in symbol.lower() or "backend" in symbol.lower() or "binding" in symbol.lower():
                result.setdefault(symbol, []).append(rel)
    return result
