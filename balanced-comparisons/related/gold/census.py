"""Necessary majority prefixes in a width-three counterexample to Gold.
A word of masks gives the strict predecessor sets in majority order.
Bit zero is the first point. The mathematical bounds are in README.md.
"""

from functools import lru_cache
from itertools import combinations


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def can_mix(points):
    """Can a convex combination be positive in every coordinate?"""
    if any(min(point) > 0 for point in points):
        return True
    if not points or len(points[0]) == 1:
        return False
    # When no individual point works, a segment crossing the positive
    # quadrant must connect the two different sides of that quadrant.
    # A segment suffices by taking the boundary along a positive ray.
    return any(x > 0 and t > 0 and x * t > y * z for x, y in points for z, t in points)


def survives(predecessors, pivot, ideals):
    """Test every maximal earlier incomparable against the same mixture."""
    full = (1 << len(predecessors)) - 1
    maximal = full & ~pivot
    for mask in predecessors:
        maximal &= ~mask
    maxima = list(members(maximal))
    if len(maxima) not in (1, 2):
        raise ValueError("Expected one or two maximal incomparable points")

    @lru_cache(None)
    def extensions(mask):
        if not mask:
            return 1
        return sum(
            extensions(mask ^ (1 << i))
            for i in members(mask)
            if not (mask & predecessors[i])
        )

    allowed = [mask for mask in ideals if mask & pivot == pivot]
    points = []
    for mask in allowed:
        if not mask & maximal:
            continue
        before = [0] * len(maxima)
        total = 0
        for prefix in allowed:
            if prefix & mask != prefix:
                continue
            weight = extensions(prefix) * extensions(mask ^ prefix)
            total += weight
            for index, x in enumerate(maxima):
                if prefix & (1 << x):
                    before[index] += weight
        points.append(tuple(3 * count - total for count in before))
    return can_mix(points)


def census(start, pivot, required, limit):
    """Enumerate extensions of a specified initial segment by one point."""
    ideals = (0,)
    for i, mask in enumerate(start):
        ideals += tuple(j | (1 << i) for j in ideals if j & mask == mask)

    def visit(pred, ideals):
        if survives(pred, pivot, ideals):
            yield pred
        n = len(pred)
        if n == limit:
            return
        for mask in ideals:
            if not mask or mask & required != required:
                continue
            # Two mutually incomparable old points incomparable with both
            # the new point and the pivot would form a four-antichain.
            rest = ((1 << n) - 1) & ~(mask | pivot)
            if any(not pred[j] & (1 << i) for i, j in combinations(members(rest), 2)):
                continue
            more = tuple(j | (1 << n) for j in ideals if j & mask == mask)
            yield from visit(pred + (mask,), ideals + more)

    return set(visit(start, ideals))


def check():
    first = (0, 0, 1)
    pending_y = census(first, 1, 0, 8)
    if pending_y != {first, first + (2,), first + (2, 10), first + (3,)}:
        raise ValueError("Unexpected y prefix")
    start = (0, 0, 1, 1, 7)
    for pivot in (2, 3):
        expected = {start, start + (9,), start + (11,), start + (13,)}
        if pivot == 3:
            expected.add(start + (9, 41))
        actual = census(start, pivot, 0 if pivot == 2 else 1, 8 if pivot == 2 else 9)
        if actual != expected:
            raise ValueError(("Unexpected w prefix", pivot, actual ^ expected))
    print("Passed the three prefix censuses with 4, 4 and 5 surviving words.")


@lru_cache(None)
def delayed_z():
    start = (0, 0, 1, 1, 7)
    return {d: sorted(census(start, d, 7, 11)) for d in (9, 11)}


if __name__ == "__main__":
    check()
    print("Surviving z words", [len(delayed_z()[d]) for d in (9, 11)])
