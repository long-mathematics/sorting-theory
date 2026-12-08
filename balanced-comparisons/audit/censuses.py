"""Compare all five sets of surviving gold prefixes, not just their sizes."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without optimization")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "related" / "gold"))
import census
import replay

start = (0, 0, 1, 1, 7)
for kind, prefix, pivot, lower, limit in [
    ("Y", start[:3], 1, 0, 8),
    ("W", start, 2, 0, 8),
    ("W", start, 3, 1, 9),
    ("Z", start, 9, 7, 11),
    ("Z", start, 11, 7, 11),
]:
    first = census.census(prefix, pivot, lower, limit)
    second = replay.census(prefix, pivot, lower, limit)
    if first != second:
        raise ValueError((kind, pivot, first ^ second))
    print(kind, "pivot mask", pivot, "identical survivors", len(first), flush=True)
