"""Check extension counts and balance for naturally labelled degree-two orders."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from pathlib import Path
from runpy import run_path

helpers = run_path(str(Path(__file__).with_name("antichain_check.py")))
orders, extensions = helpers["orders"], helpers["extensions"]
fib = [0, 1]
for _ in range(7):
    fib.append(sum(fib[-2:]))


def check(pred):
    n = len(pred)
    neighbors = [set() for _ in pred]
    for x,y in combinations(range(n), 2):
        if not pred[y] & (1 << x):
            neighbors[x].add(y)
            neighbors[y].add(x)
    if any(len(s) > 2 for s in neighbors):
        return None

    words = list(extensions(pred, (1 << n) - 1))
    ranks = [dict(zip(word, range(n))) for word in words]

    def pair_value(x,y):
        count = sum(rank[x] < rank[y] for rank in ranks)
        return Fraction(min(count, len(words)-count), len(words))

    questions = [sum(1 << j for j,rank in enumerate(ranks) if rank[x] < rank[y])
                 for x,y in combinations(range(n),2)]
    all_words = (1 << len(words))-1

    @cache
    def sort_depth(remaining):
        if remaining.bit_count() == 1:
            return 0
        splits = {remaining & q for q in questions} - {0, remaining}
        return 1 + min(max(sort_depth(part),sort_depth(remaining ^ part)) for part in splits)

    total, depth, balance, unseen = 1, 0, Fraction(0), set(range(n))
    while unseen:
        block = set()
        stack = [next(iter(unseen))]
        while stack:
            x = stack.pop()
            if x not in block:
                block.add(x)
                stack.extend(neighbors[x] - block)
        unseen -= block
        k = len(block)
        if k == 1:
            continue
        ends = [x for x in block if len(neighbors[x]) == 1]
        if not ends:
            assert k in (3,4)
            total *= 6
            depth += 3
            balance = Fraction(1,2)
            continue
        assert len(ends) == 2
        path = [ends[0]]
        while len(path) < k:
            x, = neighbors[path[-1]] - set(path)
            path.append(x)
        for i,(x,y) in enumerate(zip(path, path[1:]), 1):
            assert pair_value(x,y) == Fraction(fib[i]*fib[k-i],fib[k+1])
        if k == n:
            def second(first, query):
                return first.bit_count() + max((first & query).bit_count(),
                                              (first & ~query).bit_count())

            adaptive = min(max(min(second(first,q) for q in questions)
                               for first in (a,all_words ^ a) if first)
                           for a in questions)
            q1 = (path[0],path[1])
            q2 = q1 if n == 2 else (path[1],path[2])
            a,b = [sum(1 << j for j,rank in enumerate(ranks) if rank[x] < rank[y])
                   for x,y in (q1,q2)]
            fixed = max(second(first,b) for first in (a,all_words ^ a) if first)
            assert adaptive == fixed == len(words)
        total *= fib[k+1]
        depth += k-1
        balance = max(balance, Fraction(fib[k-1],fib[k+1]))

    assert sort_depth(all_words) == depth
    assert len(words) == total
    assert balance == max((pair_value(x,y) for x,y in combinations(range(n),2)), default=0)
    return balance


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for n in range(1,8):
        counts = Counter(value for pred in orders(n) if (value := check(pred)) is not None)
        print(n, sum(counts.values()), " ".join(f"{r}={counts[r]}" for r in sorted(counts)))
