"""Exhaust the deletion bound on naturally labelled orders through size seven."""

from functools import lru_cache
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")


def orders(n, pred=(), ideals=(0,)):
    if len(pred) == n:
        yield pred
        return
    bit = 1 << len(pred)
    for down in ideals:
        more = tuple(i | bit for i in ideals if i & down == down)
        yield from orders(n, pred + (down,), ideals + more)


def degree(pred):
    n = len(pred)
    return max(
        n - 1 - p.bit_count() - sum((r >> i) & 1 for r in pred)
        for i, p in enumerate(pred)
    )


def check(pred):
    n = len(pred)
    full = (1 << n) - 1
    old = degree(pred)

    @lru_cache(None)
    def count(mask):
        if not mask:
            return 1
        return sum(
            count(mask ^ (1 << i))
            for i in range(n)
            if (mask >> i) & 1 and not mask & pred[i]
        )

    total = count(full)
    # Count both outcomes of every comparison by conditioning on the prefix.
    ways = [0] * (full + 1)
    ways[0] = 1
    mass = [[0] * n for _ in range(n)]
    for mask in range(full):
        if not ways[mask]:
            continue
        for a, p in enumerate(pred):
            if mask >> a & 1 or p & ~mask:
                continue
            after = mask | 1 << a
            ways[after] += ways[mask]
            mult = ways[mask] * count(full ^ after)
            for b in range(n):
                if not after >> b & 1:
                    mass[a][b] += mult
    assert ways[full] == total
    trials = 0
    for i, j in combinations(range(n), 2):
        assert mass[i][j] + mass[j][i] == total
        if pred[j] >> i & 1:
            continue
        for a, b in ((i, j), (j, i)):
            extra = pred[a] | 1 << a
            new = tuple(
                p | extra if x == b or p >> b & 1 else p for x, p in enumerate(pred)
            )
            d = degree(new)
            q = mass[a][b]
            assert 0 < q < total
            assert old * q <= 2 * d * q + (d + 1) * (total - q)
            trials += 1
    return trials


if __name__ == "__main__":
    for n in range(2, 8):
        cases = trials = 0
        for poset in orders(n):
            trials += check(poset)
            cases += 1
        assert trials <= cases * 2 * comb(n, 2)
        print(n, cases, "natural orders,", trials, "oriented tests", flush=True)
