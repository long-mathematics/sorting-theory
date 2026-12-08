"""Coverage and negative controls for the linear certificates.

Run with python3 -I -S -B linear.py. No certificate files are modified.
The existing replay verifies all signs when imported. This test independently
counts parameter cells and checks the two implementations on boundary data.
"""

from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verify"))
import check
import replay


def roots():
    yield 11, 0, 0, None
    for h in range(5, 11):
        for k in range(1, h):
            yield h, k, h - k, None
    for h in range(2, 5):
        for k in range(1, h):
            for j in range(1, h):
                if k + j >= h:
                    for bucket in range(5) if (h, k, j) == (3, 2, 1) else (None,):
                        yield h, k, j, bucket


def box(case):
    h, k, j, _ = case
    unit = (Q(0), Q(1))
    if h == 11:
        return unit, unit, unit
    if h <= 4 and (k + j == h or (h, k, j) == (3, 2, 2)):
        a = Q(j, h) if k + j == h else Q(1, 2)
        return unit, unit, (a, a)
    return unit, unit, (Q(1, h), Q(h - 1, h))


def negative_controls():
    # Check one box outside the simplex, one touching it and one inside.
    for d, e, discard in [(3, 2, True), (2, 2, False), (1, 1, False)]:
        b = ((Q(d, 4), Q(1)), (Q(e, 4), Q(1)), (Q(0), Q(1)))
        for solve in (lambda: check.check((11, 0, 0, None), b, 0)[0],
                      lambda: replay.verify((11, 0, 0, None, 0), list(b), 0)):
            try:
                count = solve()
            except ValueError:
                if discard:
                    raise
            else:
                if not discard or count != 0:
                    raise ValueError("Wrong handling of a discarded parameter box")
    # At the initial box a zero vector cannot be a strict contradiction.
    c = (11, 0, 0, None)
    b = box(c)
    empty = [0] * 13
    for solve in (lambda: check.check(c, b, empty),
                  lambda: replay.verify(c + (0,), list(b), empty)):
        try:
            solve()
        except (ValueError, AssertionError):
            continue
        raise ValueError("All-zero linear proof accepted")


def main():
    cases = list(roots())
    assert cases == list(check.cases()) == [c[:4] for c in replay.tasks]
    leaves = Counter()
    for case, task, tree in zip(cases, replay.tasks, replay.data, strict=True):
        original = box(case)
        assert original == check.root(case) == tuple(replay.setup(*task))
        # A closed split shares an endpoint. The two children have half
        # the parent's relative volume even when alpha is fixed.
        stack = [(original, tree, 0)]
        volume = Q(0)
        while stack:
            cell, item, depth = stack.pop()
            if type(item) is int and item == 0:
                assert cell[0][0] + cell[1][0] > 1
                leaves["discard"] += 1
            elif len(item) == 2:
                widths = [hi - lo for lo, hi in cell]
                i = widths.index(max(widths))
                lo, hi = cell[i]
                mid = (lo + hi) / 2
                halves = tuple(cell[:i] + (part,) + cell[i + 1:]
                               for part in ((lo, mid), (mid, hi)))
                assert halves == tuple(check.bisect(cell))
                for part, child in zip(halves, item, strict=True):
                    stack.append((part, child, depth + 1))
                continue
            else:
                h = case[0]
                leaves["large" if h == 11 else "middle" if h >= 5 else "small"] += 1
            volume += Q(1, 2**depth)
        assert volume == 1
    negative_controls()
    print("Linear coverage", len(cases), "roots", dict(leaves))
    print("Both linear verifiers passed discard-boundary and zero-vector tests.")


if __name__ == "__main__":
    main()
