"""Enumerate the 22-key states relevant to postponing the last key until late.

An order on natural labels is encoded by its tuple of strict predecessor
bitmasks. All sorting tests use explicit lists of compatible permutations.
Requires Python 3.11 or later and its standard library.
"""
from collections import Counter
from functools import cache
from itertools import combinations

OLD_SIZE = 22
SLOTS = OLD_SIZE + 1
MAX_EXTENSIONS = (1 << 9) // SLOTS


@cache
def extensions(order):
    if not order:
        return ((),)
    last = len(order) - 1
    return tuple(word[:i] + (last,) + word[i:]
                 for word in extensions(order[:-1]) for i in range(last + 1)
                 if all(not (order[-1] & (1 << x)) for x in word[i:]))


def ordinal_sum(left, right):
    offset = len(left)
    prefix = (1 << offset) - 1
    return left + tuple(prefix | (mask << offset) for mask in right)


def chain(size):
    return tuple((1 << i) - 1 for i in range(size))


@cache
def canonical(order):
    """Use the least predecessor word over every topological relabelling."""
    return min(tuple(sum(1 << i for i, y in enumerate(word[:j])
                         if order[x] & (1 << y)) for j, x in enumerate(word))
               for word in extensions(order))


@cache
def ordinal_sums(size, limit):
    if size == 0:
        return ((),)
    sums = set()
    for first_size in range(1, min(size, limit) + 1):
        for first in connected_orders(first_size):
            count = len(extensions(first))
            if count <= limit:
                for rest in ordinal_sums(size - first_size, limit // count):
                    sums.add(ordinal_sum(first, rest))
    return tuple(sorted(sums))


@cache
def connected_orders(size):
    if size == 1:
        return ((0,),)
    results = set()
    for first_size in range(1, size):
        tail_size = size - 1 - first_size
        limit = MAX_EXTENSIONS // (tail_size + 1)
        if first_size > limit:
            continue
        for first in connected_orders(first_size):
            words = extensions(first)
            if len(words) > limit:
                continue
            proper_ideals = {sum(1 << x for x in word[:i])
                            for word in words for i in range(first_size)}
            for tail in ordinal_sums(tail_size, limit // len(words)):
                parent = ordinal_sum(first, tail)
                for predecessors in proper_ideals:
                    child = parent + (predecessors,)
                    if len(extensions(child)) <= MAX_EXTENSIONS:
                        results.add(canonical(child))
    return tuple(sorted(results))


def sortable(questions, count, depth):
    """Each bit represents a total order, each question its yes outcomes."""
    full = (1 << count) - 1
    distinct = set(questions) - {0, full}

    @cache
    def solve(remaining, budget):
        n = remaining.bit_count()
        if n <= 1:
            return True
        if n > (1 << budget):
            return False
        splits = set()
        for question in distinct:
            left = remaining & question
            right = remaining ^ left
            heavier = max(left.bit_count(), right.bit_count())
            if left and right and heavier <= (1 << (budget - 1)):
                splits.add((heavier, min(left, right), max(left, right)))
        return any(solve(left, budget - 1) and solve(right, budget - 1)
                   for _, left, right in sorted(splits))

    return solve(full, depth)


def positions(order):
    return [dict(zip(word, range(len(word)))) for word in extensions(order)]


def incomparable_pairs(order):
    return [(x, y) for x, y in combinations(range(len(order)), 2)
            if not (order[y] & (1 << x))]


@cache
def sorting_depth(order):
    ranks = positions(order)
    questions = [sum(1 << i for i, rank in enumerate(ranks) if rank[x] < rank[y])
                 for x, y in incomparable_pairs(order)]
    return next(r for r in range(len(ranks))
                if sortable(questions, len(ranks), r))


def with_new_key(order, budget):
    ranks = positions(order)
    # Outcome (i,g) inserts the new key in gap g of old extension i.
    # Its bit index is SLOTS*i + g, with g=0 before all old elements.
    chunk = (1 << SLOTS) - 1
    questions = [sum(chunk << (SLOTS * i) for i, rank in enumerate(ranks)
                     if rank[x] < rank[y]) for x, y in incomparable_pairs(order)]
    for x in range(OLD_SIZE):
        questions.append(sum(((1 << (rank[x] + 1)) - 1) << (SLOTS * i)
                             for i, rank in enumerate(ranks)))
    return sortable(questions, len(ranks) * SLOTS, budget)


def cores(limit):
    # The sum of deficits |C|-1 is at least 7 for at most 15 summands.
    # Three nontrivial components would give at least 2*2*6 extensions.
    for n in range(8, min(OLD_SIZE, limit) + 1):
        for first in connected_orders(n):
            if len(extensions(first)) <= limit:
                yield (first,)
    for n in range(2, limit // 2 + 1):
        for m in range(max(2, 9 - n), limit // n + 1):
            for first in connected_orders(n):
                for second in connected_orders(m):
                    if len(extensions(first)) * len(extensions(second)) <= limit:
                        yield (first, second)


def placements(components):
    singletons = OLD_SIZE - sum(map(len, components))
    for prefix in range(singletons + 1):
        start = ordinal_sum(chain(prefix), components[0])
        if len(components) == 1:
            yield (prefix, singletons - prefix), ordinal_sum(start, chain(singletons - prefix))
        else:
            for middle in range(singletons - prefix + 1):
                suffix = singletons - prefix - middle
                center = ordinal_sum(chain(middle), components[1])
                yield (prefix, middle, suffix), ordinal_sum(ordinal_sum(start, center), chain(suffix))


def check(budget):
    counts = Counter()
    witnesses = []
    for components in cores((1 << budget) // SLOTS):
        counts['cores'] += 1
        if sum(sorting_depth(c) for c in components) <= budget - 5:
            continue
        counts['costly cores'] += 1
        for gaps, order in placements(components):
            counts['placements'] += 1
            if with_new_key(order, budget):
                witnesses.append((gaps, components, len(extensions(order))))
    print(f"Remaining comparisons {budget}, counts {dict(counts)}, survivors {len(witnesses)}")
    for w in witnesses:
        print("singleton gaps, predecessor words, extensions", w)
    return witnesses


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions by running without -O.")
    assert not check(8)
    survivors = check(9)
    first = (0, 0, 1, 3, 11, 27, 59, 123, 251, 507)
    dual = (0, 0, 1, 5, 13, 29, 61, 125, 253, 255)
    assert set(survivors) == {((6, 6), (first,), 17), ((6, 6), (dual,), 17)}
    reverse = tuple(sum(1 << (9 - j) for j in range(i + 1, 10) if first[j] & (1 << i))
                    for i in reversed(range(10)))
    assert canonical(reverse) == dual
