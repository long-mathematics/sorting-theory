"""Exhaustive finite checks of the antichain boundary argument."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def labels(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


def orders(n):
    if n == 0:
        yield ()
        return
    for old in orders(n - 1):
        for ideal in range(1 << (n - 1)):
            if all(old[x] & ~ideal == 0 for x in labels(ideal)):
                yield old + (ideal,)


def extensions(pred, vertices):
    if not vertices:
        yield ()
        return
    for x in labels(vertices):
        if not pred[x] & vertices:
            for rest in extensions(pred, vertices ^ (1 << x)):
                yield (x,) + rest


def check(pred, counts):
    n = len(pred)
    full = (1 << n) - 1
    incomparable = []
    for x in range(n):
        comparable = (1 << x) | pred[x]
        comparable |= sum(1 << y for y in range(n) if pred[y] & (1 << x))
        incomparable.append(full ^ comparable)
    windows = []
    for antichain in range(1, 1 << n):
        if antichain.bit_count() < 3:
            continue
        if all(not pred[x] & antichain and (incomparable[x] & ~antichain).bit_count() <= 1
               for x in labels(antichain)):
            windows.append(antichain)
    if not windows:
        return
    words = list(extensions(pred, full))
    total = len(words)
    everything = (1 << total) - 1
    before = {(x,y): 0 for x in range(n) for y in range(n) if x != y}
    for index, word in enumerate(words):
        for x,y in combinations(word, 2):
            before[x,y] |= 1 << index

    def gold(a,b,c,d):
        for left in (before[a,b], before[b,a]):
            for right in (before[c,d], before[d,c]):
                assert left.bit_count() + (left & right).bit_count() <= total

    for window in windows:
        inside = tuple(labels(window))
        outside = tuple(labels(full ^ window))
        k = len(inside)
        counts['antichains'] += 1
        best = max(min(before[x,y].bit_count(), before[y,x].bit_count())
                   for x,y in combinations(inside, 2))
        bound = Fraction(1,2) - Fraction(k, 2*(k*k+k-1)*((k+1)//2-1))
        assert Fraction(best, total) >= bound
        twins = [tuple(labels(incomparable[z] & window)) for z in outside
                 if (incomparable[z] & window).bit_count() >= 2]
        if twins:
            for group in twins:
                for a,b in combinations(group,2):
                    assert 2*before[a,b].bit_count() == total
                    gold(a,b,a,b)
            counts['twin cases'] += 1
            continue
        lower = sum(1 << z for z in outside if any(pred[x] & (1 << z) for x in inside))
        upper = full ^ (window | lower)
        counts['boundary cases'] += 1
        by_boundary = 0
        for low_word in extensions(pred, lower):
            for up_word in extensions(pred, upper):
                lflag = bool(low_word and incomparable[low_word[-1]] & window)
                uflag = bool(up_word and incomparable[up_word[0]] & window)
                counts['word pairs with both swaps available'] += int(lflag and uflag)
                by_boundary += factorial(k)+(lflag+uflag)*factorial(k-1)+(lflag*uflag)*factorial(k-2)
        assert by_boundary == total
        for opposite, reverse in ((upper, False), (lower, True)):
            # Reverse the entire order for an upper-type pair.
            for a,b,c in permutations(inside,3):
                if (incomparable[a] | incomparable[b]) & opposite:
                    continue
                pa = before[b,a] if reverse else before[a,b]
                pb = before[c,b] if reverse else before[b,c]
                if 2*pa.bit_count() < total:
                    continue
                for ans in (pa,everything ^ pa):
                    assert ans.bit_count() + max((ans & pb).bit_count(), (ans & ~pb).bit_count()) <= total
                counts['triple strategies'] += 1


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    counts = Counter()
    for n in range(3,7):
        for pred in orders(n):
            counts['orders'] += 1
            check(pred, counts)
    for name, value in counts.items():
        print(name, value)


if __name__ == '__main__':
    main()
