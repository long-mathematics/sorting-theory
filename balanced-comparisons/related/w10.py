"""Exact verification of W10 by enumeration of shuffles of a chain cover.
See https://github.com/wustep/maths/blob/main/problems/one-third-two-thirds/compute/verify_W10.py
"""

from itertools import combinations, permutations
from fractions import Fraction

covers = [
    (0, 2),
    (0, 3),
    (1, 4),
    (2, 4),
    (1, 5),
    (3, 5),
    (4, 6),
    (6, 7),
    (3, 8),
    (6, 8),
    (5, 9),
    (7, 9),
]
chains = ((0, 2, 4, 6, 7, 9), (3, 5), (1, 8))
ancestors = [set() for i in range(10)]
for x, y in covers:
    ancestors[y].update(ancestors[x] | {x})
assert sorted(sum(chains, ())) == list(range(10))
assert all(x in ancestors[y] for chain in chains for x, y in combinations(chain, 2))
assert all(x not in ancestors[y] for x, y in permutations((1, 2, 3), 2))


def shuffles(chains, prefix=()):
    if not any(chains):
        yield prefix
    for i, chain in enumerate(chains):
        if chain:
            yield from shuffles(
                chains[:i] + (chain[1:],) + chains[i + 1 :], prefix + (chain[0],)
            )


ranks = [
    {x: i for i, x in enumerate(order)}
    for order in shuffles(chains)
    if all(order.index(x) < order.index(y) for x, y in covers)
]
counts = {
    (x, y): sum(r[x] < r[y] for r in ranks) for x, y in combinations(range(10), 2)
}
minority = {pair: min(c, len(ranks) - c) for pair, c in counts.items()}
best = max(minority.values())
print(
    "Extensions", len(ranks), "best minority", best, "ratio", Fraction(best, len(ranks))
)
print("Best pairs", [pair for pair, v in minority.items() if v == best])
print(
    "Incomparable pair counts",
    [(pair, c) for pair, c in counts.items() if minority[pair]],
)
assert len(ranks) == 187 and best == 66 and 39 * best < 14 * len(ranks)
for a, b in permutations(counts, 2):
    table = [
        [
            sum((r[a[0]] < r[a[1]]) == i and (r[b[0]] < r[b[1]]) == j for r in ranks)
            for j in (0, 1)
        ]
        for i in (0, 1)
    ]
    if all(sum(row) + max(row) <= len(ranks) for row in table):
        print("Gold comparisons", a, b, "counts in reverse, forward order", table)
        break
else:
    raise AssertionError("No gold pair")
