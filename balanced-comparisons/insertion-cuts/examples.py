"""Exact checks on four orders satisfying the residual hypotheses."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from check import profile, orders, extensions


def build(k, fat):
    # a=0, then k blocks (the first may be shorter), then v and b.
    pred = [0]
    previous = 0
    for j in range(k):
        lower = (1 << len(pred)) - 1
        for length in ((1, 3, 4) if j or fat else (1, 3)):
            chain = lower
            for i in range(length):
                p = chain
                if i == 0 and length == (4 if j else 1):
                    p ^= 1 << previous
                pred.append(p)
                chain |= 1 << (len(pred) - 1)
            if length == 3:
                last = len(pred) - 1
        previous = last
    v = len(pred)
    pred.append(1)
    pred.append(((1 << len(pred)) - 1) ^ (1 << previous))
    return pred, v


def bits(mask):
    while mask:
        x = mask & -mask
        yield x.bit_length() - 1
        mask ^= x


def structure(pred):
    n = len(pred)
    greater = [sum(1 << y for y, p in enumerate(pred) if p >> x & 1)
               for x in range(n)]
    full = (1 << n) - 1
    inc = [full ^ (1 << x) ^ pred[x] ^ greater[x] for x in range(n)]
    for y, p in enumerate(pred):
        assert p < 1 << y
        assert all(pred[x] & ~p == 0 for x in bits(p))
    # Refine invariant vertex colors until discrete.
    color = [0] * n
    while True:
        classes = {}
        finer = []
        for x in range(n):
            key = (color[x], tuple(sorted(color[i] for i in bits(pred[x]))),
                   tuple(sorted(color[i] for i in bits(greater[x]))))
            finer.append(classes.setdefault(key, len(classes)))
        if finer == color:
            break
        color = finer
    assert len(set(color)) == n
    # Smallest autonomous set containing each incomparable pair.
    pairs = 0
    for x in range(n):
        for y in bits(inc[x] & ~((1 << (x + 1)) - 1)):
            m = 1 << x
            pending = 1 << y
            while pending:
                i = (pending & -pending).bit_length() - 1
                m |= 1 << i
                pending |= (pred[x] ^ pred[i]) | (greater[x] ^ greater[i])
                pending &= ~m
            assert m == full
            pairs += 1
    print('distinct colors', len(set(color)), 'full closures', pairs)
    return inc


def count(pred, inc, pivot):
    n = len(pred)
    full = (1 << n) - 1
    ways = Counter({0: 1})
    frontier = [0]
    choices = {}
    for S in frontier:
        available = sum(1 << x for x in bits(full ^ S) if not pred[x] & ~S)
        choices[S] = available
        for x in bits(available):
            T = S | (1 << x)
            if T not in ways:
                frontier.append(T)
            ways[T] += ways[S]
    suffix = {full: 1}
    for S in reversed(frontier[:-1]):
        suffix[S] = sum(suffix[S | (1 << x)] for x in bits(choices[S]))
    assert suffix[0] == ways[full]
    # Frequency of each set preceding the pivot.
    earlier = {S: ways[S] * suffix[S | (1 << pivot)] for S in frontier
               if choices[S] >> pivot & 1}
    assert sum(earlier.values()) == ways[full]
    swaps = Counter()
    # At the first swapped position, both x and y must be available.
    # Intervening elements must all be incomparable with x.
    active = defaultdict(Counter)
    for S in frontier:
        for x in bits(choices[S]):
            for y in bits(choices[S] & ~((1 << (x + 1)) - 1)):
                active[S | (1 << x)][x, y] += ways[S]
        for (x, y), count in active.pop(S, {}).items():
            assert choices[S] >> y & 1
            swaps[x, y] += count * suffix[S | (1 << y)]
            for z in bits(choices[S] & inc[x] & ~(1 << y)):
                active[S | (1 << z)][x, y] += count
    assert not active
    return len(frontier), ways[full], earlier, {p: 2 * c for p, c in swaps.items()}


def cross_check():
    # Compare the swap DP with literal transpositions on every small order.
    total = 0
    for n in range(1, 6):
        for pred in orders(n):
            full = (1 << n) - 1
            inc = [sum(1 << y for y in range(n)
                       if x != y and not (pred[x] >> y & 1 or pred[y] >> x & 1))
                   for x in range(n)]
            words = set(extensions(pred, full))
            _, N, earlier, swaps = count(pred, inc, 0)
            assert N == len(words)
            assert Counter(sum(1 << i for i in w[:w.index(0)]) for w in words) == earlier
            for i in range(n):
                for j in range(i):
                    def flip(x):
                        return j if x == i else i if x == j else x
                    valid = sum(tuple(map(flip, w)) in words for w in words)
                    assert valid == swaps.get((j, i), 0)
            total += 1
    print('orders checked against direct swaps', total)


def deleted_count(pred, x):
    @cache
    def ways(S):
        if not S:
            return 1
        return sum(ways(S ^ (1 << i)) for i in bits(S) if not pred[i] & S)

    return ways(((1 << len(pred)) - 1) ^ (1 << x))


def test(k, fat):
    pred, v = build(k, fat)
    n = len(pred)
    print('n', n, 'pivot', v)
    inc = structure(pred)
    degrees = [inc[x].bit_count() for x in range(n) if not pred[x]]
    assert (max(degrees) >= 7) == fat
    print('minimal degrees', degrees)
    # Pivot and one point in each of the last three chains.
    antichain = [v, v - 8, v - 7, v - 4]
    assert all(inc[x] >> y & 1 for x in antichain for y in antichain if x != y)
    for x in range(n):
        Q, _, _, B, old = profile(pred, x)
        assert 3 * old * (n - len(Q)) > n
    Q, down, up, B, old = profile(pred, v)
    assert len(Q) == n - 3 and B == 9
    print('B', B, 'old', old, 'threshold', 9 * B)
    ideals, N, earlier, swaps = count(pred, inc, v)
    print('ideals', ideals, 'extensions', N)
    pair = max(swaps, key=swaps.get)
    assert 3 * swaps[pair] < 2 * N
    print('max swap', pair, Fraction(swaps[pair], N))
    if k == 3:
        # The smaller examples fail even the count test, for every pivot.
        ratios = [Fraction(3 * profile(pred, i)[3] * deleted_count(pred, i), N)
                  for i in range(n)]
        assert min(ratios) > 1
        print('minimum 3BM/N', min(ratios))
    else:
        assert 9 * B <= n
    before = {i: sum(t for S, t in earlier.items() if S >> i & 1) for i in Q}
    x = max((i for i in Q if 2 * before[i] >= N), key=down.get)
    y = max((i for i in Q if down[i] > down[x]), key=up.get)
    reverse = N - before[x] < before[y]
    cells = Counter()
    for S, t in earlier.items():
        answers = (not (S >> x & 1), bool(S >> y & 1))
        cells[answers[::-1] if reverse else answers] += t
    assert 3 * cells[False, False] <= N
    first = {a: cells[a, True] + cells[a, False] for a in (True, False)}
    assert 3 * min(first.values()) >= N
    worst = max(first[a] + cells[a, b] for a in first for b in first)
    assert worst <= N
    print('compare pivot with', (y, x) if reverse else (x, y),
          'worst sum / N', Fraction(worst, N))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled.')
    cross_check()
    for fat in (False, True):
        test(11, fat)
        test(3, fat)
