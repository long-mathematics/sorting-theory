"""Exact small-order checks of the general delay bound and the quantile bound."""

from collections import Counter
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "audit"))
from cutoff import bits, orders


def counts(pred):
    @cache
    def extensions(mask):
        if not mask:
            return 1
        return sum(extensions(mask ^ x) for x in bits(mask) if not pred[x] & mask)
    return extensions


def check_delay(pred, ideals, stats):
    full = sum(pred)
    e = counts(pred)
    for pivot, below in pred.items():
        prefix = pivot - 1
        if prefix == below:
            continue
        slots = [(i, e(i) * e(full ^ i ^ pivot)) for i in ideals
                 if i & ~prefix == 0 and below & ~i == 0]
        hit = sum(count for _, count in slots)
        for base in ideals:
            if base & ~prefix:
                continue
            d = (below & ~base).bit_count()
            rest = prefix & ~(base | below)
            if not rest or any(base & ~pred[z] for z in bits(rest)):
                continue
            maxima = rest
            for z in bits(rest):
                maxima &= ~pred[z]
            for x in bits(maxima):
                before = sum(count for i, count in slots if i & x)
                # beta = |R| e(R-x)/e(R); compare G/H <= (d+1)/(beta+d+1).
                a = rest.bit_count() * e(rest ^ x)
                b = (d + 1) * e(rest)
                margin = b * hit - (a + b) * before
                assert margin >= 0, (pred, pivot, base, x)
                stats[d, 'cases'] += 1
                stats[d, 'equalities'] += (margin == 0)
    e.cache_clear()


def check_quantiles(pred, ideals, stats):
    full = sum(pred)
    e = counts(pred)
    total = e(full)
    width = max(sum(1 for x in bits(full ^ i) if pred[x] & ~i == 0) for i in ideals)
    power = width * width
    for x in pred:
        ranks = Counter()
        before = dict.fromkeys((y for y in pred if y != x), 0)
        for i in ideals:
            if i & x or pred[x] & ~i:
                continue
            weight = e(i) * e(full ^ i ^ x)
            ranks[i.bit_count() + 1] += weight
            for y in bits(i):
                before[y] += weight
        assert sum(ranks.values()) == total
        values = sorted({0, total, *before.values()})
        jump = max(hi - lo for lo, hi in zip(values, values[1:]))
        assert jump**power <= max(ranks.values()) * total**(power-1)
        stats['pivots'] += 1
    e.cache_clear()


def insertion_examples():
    # Check every ordered pair of cuts, including forced cuts at the ends.
    for slots in range(2, 78):
        def cost(first, second):
            return max(first + max(min(first, second), first - min(first, second)),
                       slots - first + max(max(0, second-first), slots - max(first, second)))
        optimum = min(cost(i, j) for i in range(slots+1) for j in range(slots+1))
        assert 7 * optimum >= 6 * slots
        if slots % 7 == 0:
            assert optimum == 6 * (slots // 7)
    print("Uniform insertion: all ordered cuts on 2 through 77 slots passed.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    stats, quantiles = Counter(), Counter()
    for pred, ideals in orders(7):
        check_delay(pred, ideals, stats)
    for n in range(2, 7):
        for pred, ideals in orders(n):
            check_quantiles(pred, ideals, quantiles)
    for d in sorted({d for d, _ in stats}):
        print("Delay", d, stats[d, 'cases'], stats[d, 'equalities'])
    print("Quantile pivots", quantiles['pivots'])
    insertion_examples()
