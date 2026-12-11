"""Exact regression tests for the insertion-cut note. Python 3.11+, stdlib."""
from collections import Counter


def orders(n):
    """All transitive strict orders compatible with 0, ..., n-1."""
    if not n:
        yield ()
        return
    for pred in orders(n - 1):
        for mask in range(1 << (n - 1)):
            if all(not (mask >> i & 1) or not (p & ~mask)
                   for i, p in enumerate(pred)):
                yield pred + (mask,)


def extensions(pred, remaining):
    if not remaining:
        yield ()
    for x, p in enumerate(pred):
        if remaining >> x & 1 and not remaining & p:
            for tail in extensions(pred, remaining ^ (1 << x)):
                yield (x,) + tail


def profile(pred, v):
    qset = [x for x, p in enumerate(pred)
            if x != v and not (p >> v & 1 or pred[v] >> x & 1)]
    q = len(qset)
    down = {x: 1 + sum(pred[x] >> y & 1 for y in qset) for x in qset}
    up = {x: 1 + sum(pred[y] >> x & 1 for y in qset) for x in qset}
    bot, top = -1, len(pred)
    down[bot], down[top], up[top] = 0, q + 1, 0
    B = max(q + 1 - t - max(up[y] for y in up if down[y] > t)
            for t in range(q + 1))
    height = {}
    for x in qset:
        height[x] = 1 + max((height[y] for y in height if pred[x] >> y & 1),
                            default=0)
    old = q + 1 - max(height.values(), default=0)
    assert 1 <= B <= old
    return qset, down, up, B, old


def check(pred, totals):
    n = len(pred)
    full = (1 << n) - 1
    words = list(extensions(pred, full))
    N = len(words)
    totals['orders'] += 1
    for v in range(n):
        totals['pivots'] += 1
        Q, down, up, B, old = profile(pred, v)
        q, bot, top = len(Q), -1, n
        M = sum(1 for _ in extensions(pred, full ^ (1 << v)))
        assert (n - q) * N >= n * M
        # Record exactly which extensions put each label before the pivot.
        earlier = {x: 0 for x in Q}
        for i, word in enumerate(words):
            for x in word:
                if x == v:
                    break
                if x in earlier:
                    earlier[x] |= 1 << i
        earlier[bot], earlier[top] = (1 << N) - 1, 0
        for x in down:
            for y in up:
                if down[x] < down[y]:
                    K = q + 1 - down[x] - up[y]
                    assert (earlier[x] & ~earlier[y]).bit_count() <= K * M
        if 3 * old * (n - q) <= n:
            totals['chain'] += 1
        if 3 * B * (n - q) <= n:
            totals['cut'] += 1
            assert 3 * B * M <= N
        if 3 * B * M > N:
            continue
        totals['ratio'] += 1
        x = max((x for x in down if 2 * earlier[x].bit_count() >= N),
                key=down.get)
        y = max((y for y in up if down[y] > down[x]), key=up.get)
        assert x in Q and y in Q and x != y
        A, R = earlier[bot] ^ earlier[x], earlier[y]
        if A.bit_count() < R.bit_count():
            A, R = R, A
        assert N <= 3 * A.bit_count() <= 2 * N
        for first in (A, earlier[bot] ^ A):
            for second in (R, earlier[bot] ^ R):
                assert first.bit_count() + (first & second).bit_count() <= N


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled.')
    print('n orders pivots chain cut ratio')
    for n, expected in enumerate((1, 2, 7, 40, 357, 4824), 1):
        totals = Counter()
        for pred in orders(n):
            check(pred, totals)
        assert totals['orders'] == expected
        print(n, *(totals[k] for k in ('orders', 'pivots', 'chain', 'cut', 'ratio')))
