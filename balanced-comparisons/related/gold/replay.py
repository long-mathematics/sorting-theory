"""Independent gold-certificate replay by exhaustive marked prefix orders.

Run python3 -I -S replay.py. Only the two weight files are shared
with the main verification. All arithmetic is integral.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
HERE = Path(__file__).resolve().parent


def census(start, pivot, required, limit):
    """Generate earlier ideals and count legal words by deleting last letters.

    Each table entry is (maximal letters, count without pivot, count with
    pivot). A zero third count indicates that some predecessor is missing.
    Updating at a new letter only creates ideals containing that letter.
    """

    def bits(n):
        while n:
            yield n & -n
            n &= n - 1

    def extend(table, bit, mask):
        more = table.copy()
        for old, (tops, _, _) in table.items():
            if mask & ~old:
                continue
            new = old | bit
            end = (tops & ~mask) | bit
            count = sum(more[new ^ i][1] for i in bits(end))
            total = 0
            if not pivot & ~new:
                total = count + sum(more[new ^ i][2] for i in bits(end & ~pivot))
            more[new] = end, count, total
        return more

    def possible(table, full):
        # Count words of I+pivot that also impose g < pivot, for each
        # relevant maximum g. All subideals precede I in insertion order.
        targets = list(bits(table[full][0] & ~pivot))
        assert len(targets) in (1, 2)
        good = []
        for g in targets:
            before = {}
            for I, (tops, count, total) in table.items():
                if total and I & g:
                    before[I] = count + sum(
                        before[I ^ i] for i in bits(tops & ~(pivot | g))
                    )
            good.append(before)
        if len(good) == 1:
            return any(3 * count > table[I][2] for I, count in good[0].items())

        # A nonnegative separating normal (lambda, 1-lambda) exists iff
        # all constraints lambda*x + (1-lambda)*y <= 0 can hold at once.
        lo, hi = (0, 1), (1, 1)
        for I, (_, _, total) in table.items():
            if not total:
                continue
            x = 3 * good[0].get(I, 0) - total
            y = 3 * good[1].get(I, 0) - total
            if x == y and y > 0:
                return True
            if x > y and -y * hi[1] < hi[0] * (x - y):
                hi = (-y, x - y)
            if x < y and y * lo[1] > lo[0] * (y - x):
                lo = (y, y - x)
            if lo[0] * hi[1] > hi[0] * lo[1]:
                return True
        return False

    def visit(word, table):
        bit = 1 << len(word)
        if possible(table, bit - 1):
            yield word
        if len(word) == limit:
            return
        for mask in table:
            if not mask or required & ~mask:
                continue
            # The old elements incomparable to both the pivot and the new
            # letter must form a chain. Check successive letters only.
            last = 0
            for j in bits((bit - 1) & ~(mask | pivot)):
                if last and not word[j.bit_length() - 1] & last:
                    break
                last = j
            else:
                yield from visit(word + (mask,), extend(table, bit, mask))

    table = {0: (0, 1, 0)}
    for i, mask in enumerate(start):
        table = extend(table, 1 << i, mask)
    return set(visit(start, table))


def merge(first, second):
    """Interleave two labelled lists, keeping each list in order."""
    if not first or not second:
        yield first + second
        return
    for tail in merge(first[1:], second):
        yield first[0] + tail
    for tail in merge(first, second[1:]):
        yield second[0] + tail


def children(case):
    pred, order, front = case
    assert len(front) in (2, 3) and order.endswith(front)
    old = order[: -len(front)]
    step, rest = front[0], front[1:]
    unused = "".join(j for j in "wtzjklmnpqrs" if j not in pred)
    assert len(unused) >= 3 - len(rest)
    possible = []
    for mask in range(1 << len(old)):
        before = (
            "".join(j for i, j in enumerate(old) if mask & (1 << (len(old) - 1 - i)))
            + step
        )
        if all(set(pred[j]) <= set(before) for j in before):
            possible.append(before)
    for count in range(4 - len(rest)):
        new = unused[:count]
        for choices in product(possible, repeat=count):
            updated = pred | dict(zip(new, choices))
            for tail in merge(rest, new):
                yield updated, old + step + tail, tail


def extra_roots():
    # In both long starts two points must enter the fixed initial segment.
    for case in [
        ({"b": "", "x": "", "a": ""}, "bxa", "bxa"),
        ({"b": "", "a": "", "x": "b", "y": "b"}, "bxya", "xya"),
    ]:
        for first in children(case):
            if first[1].startswith(case[1]):
                for second in children(first):
                    if second[1].startswith(case[1]):
                        yield second


@lru_cache(None)
def candidates(kind, mask):
    if kind == "Y":
        assert mask == 1
        return census((0, 0, 1), mask, 0, 8)
    start = (0, 0, 1, 1, 7)
    if kind == "W":
        assert mask in (2, 3)
        return census(start, mask, 0 if mask == 2 else 1, 8 if mask == 2 else 9)
    assert kind == "Z" and mask in (9, 11)
    return census(start, mask, 7, 11)


def fits(case, pivot, word):
    """Match a full earlier ideal to an observed initial segment and marks."""
    pred, order, front = case
    before = order[: order.index(pivot)]
    fixed = min(len(before), len(order) - len(front))
    # This includes a pivot already in the fixed segment and the case
    # where the pivot is the first remaining point in majority order.
    if fixed == len(before) and len(word) != fixed:
        return False
    if len(word) < len(before):
        return False
    for placement in combinations(range(fixed, len(word)), len(before) - fixed):
        pos = dict(zip(before, tuple(range(fixed)) + placement))
        if any(word[pos[j]] != sum(1 << pos[k] for k in pred[j]) for j in before):
            continue
        # Every unmarked point is above a member of the frontier. Such
        # a predecessor must itself be placed in this earlier ideal.
        marked_front = sum(1 << i for i in placement)
        if all(
            i in placement or word[i] & marked_front for i in range(fixed, len(word))
        ):
            return True
    return False


def exclusion(case, kind):
    pred, order, front = case
    pivot = kind.lower()
    assert pivot in pred and order.endswith(front)
    start = {"Y": "bax", "W": "baxyt", "Z": "baxyw"}[kind]
    assert order.startswith(start) and order.index(pivot) >= len(start)
    assert len(order) - len(front) >= len(start) - 1
    # If the last required letter is first on the frontier its position
    # is still known exactly. Check the predecessor masks of the root.
    masks = tuple(sum(1 << start.index(k) for k in pred[j]) for j in start)
    assert masks == ((0, 0, 1) if kind == "Y" else (0, 0, 1, 1, 7))
    if kind == "Z":
        assert pred.get("t") == "bax" and order.index("t") > order.index("w")
    mask = sum(1 << start.index(k) for k in pred[pivot])
    for candidate in candidates(kind, mask):
        if fits(case, pivot, candidate):
            raise ValueError(("Census permits this leaf", kind, case, candidate))


def verify(case, certificate, extra=False):
    raw, order, front = case
    pred = {j: frozenset(v) for j, v in raw.items()}
    full = frozenset(order)
    assert full == pred.keys() and len(full) == len(order) and order.endswith(front)
    words = defaultdict(list)
    available = {}

    def visit(w):
        I = frozenset(w)
        words[I].append(w)
        available[I] = [j for j in pred if j not in I and pred[j] <= I]
        for j in available[I]:
            visit(w + j)

    visit("")
    active = [
        I
        for I in words
        if I.intersection(front) and all(len(available[J]) < 3 for J in words if I <= J)
    ]
    n = len(active)
    E = {I: tuple(int(i == j) for j in range(n)) for i, I in enumerate(active)}
    # Fix the first listed order of I. Count every longer possible exit
    # word which has that order as an initial segment.
    F = {
        I: tuple(sum(w.startswith(words[I][0]) for w in words[J]) for J in active)
        for I in words
    }
    one = F[frozenset()]

    @lru_cache(None)
    def avoid(I, edge):
        s, t = edge
        return {
            w for w in words[I] if t not in w or (s in w and w.index(s) < w.index(t))
        }

    @lru_cache(None)
    def hit(edge):
        return tuple(len(words[I]) - len(avoid(I, edge)) for I in active)

    def add(*terms):
        return tuple(sum(r * v[j] for r, v in terms) for j in range(n))

    quad, lin = [], []
    pairs = [(s, t) for s, t in combinations(order, 2) if s not in pred[t]]
    for a, b in product(pairs, repeat=2):
        union = tuple(len(words[I]) - len(avoid(I, a) & avoid(I, b)) for I in active)
        row = add((1, one), (-1, hit(a)), (-1, union))
        lin.append(row)
        for edge in [a] if a == b else [a, b]:
            s, t = edge
            other = b if edge == a else a
            mass = tuple(
                0
                if s in I or t in I or pred[t] - pred[s] - I
                else (len(words[I]) if edge == a else 0) + len(avoid(I, other))
                for I in active
            )
            if any(mass):
                H = pred[s] | {
                    j
                    for j in full
                    if all(j in I or not u for I, u in zip(active, mass))
                }
                quad.append((row, F[H], mass, F[H | {t}]))

    if not extra:
        for k in range(1, len(order) - len(front) + 1):
            S, w = frozenset(order[:k]), order[k]
            for g in sorted(S - pred[w]):
                # Count G by inspecting actual words up to the pivot.
                G = tuple(
                    sum(
                        1
                        for v in words[I]
                        if w in v and g in v[: v.index(w)] and set(v[: v.index(w)]) <= S
                    )
                    for I in active
                )
                s, p = hit((w, g)), hit((g, w))
                lin.extend(
                    [add((6, G), (-1, one)), add((4, G), (-1, s)), add((2, G), (-1, p))]
                )
                for a, b in ((1, 2), (2, 3), (3, 4), (1, 1)):
                    lin.append(add((b * b, G), (a * a, one), (-2 * a * b - a * a, p)))
                if len(available[S]) < 3:
                    lin.extend(
                        [
                            add((3, G), (-1, one)),
                            add((2, G), (-1, s)),
                            add((1, G), (-1, p)),
                        ]
                    )

    for I, J in combinations(words, 2):
        if I - J and J - I:
            quad.append((F[I & J], F[I | J], F[I], F[J]))
    for I in words:
        for j, k in combinations(available[I], 2):
            quad.append((F[I], F[I | {j, k}], F[I | {j}], F[I | {k}]))
        if I in E:
            for j in available[I]:
                quad.append((F[I], E[I | {j}], F[I | {j}], E[I]))

    # Store the full ordered coefficient matrix. Cross terms are combined
    # only at the final test, independently of the main checker's encoding.
    matrix = [[0] * n for _ in range(n)]
    strict = False
    for idx, weight in certificate:
        assert type(idx) is int and type(weight) is int and min(idx, weight) >= 0
        if idx < len(quad):
            x, y, z, u = quad[idx]
            parts = [(x, y, weight), (z, u, -weight)]
        else:
            a, b = divmod(idx - len(quad), n)
            parts = [(lin[a], E[active[b]], weight)]
            if active[b] == full and weight > 0:
                strict = True
        for x, y, factor in parts:
            for i, t in enumerate(x):
                if t:
                    for j, r in enumerate(y):
                        matrix[i][j] += factor * t * r
    assert all(
        matrix[i][j] + matrix[j][i] <= 0
        for i, j in combinations_with_replacement(range(n), 2)
    )
    d = active.index(full)
    assert strict or matrix[d][d] < 0


def walk(case, tree, counts):
    if isinstance(tree, list):
        verify(case, tree)
        counts["quadratic"] += 1
    elif isinstance(tree, str):
        exclusion(case, tree)
        counts[tree] += 1
    else:
        assert set(tree) == {"advance"}
        counts["advance"] += 1
        for child, subtree in zip(children(case), tree["advance"], strict=True):
            walk(child, subtree, counts)


def main():
    extras = json.loads((HERE / "gold_weights.json").read_text())
    for case, proof in zip(extra_roots(), extras, strict=True):
        verify(case, proof, extra=True)
    print("Independent long-start checks:", len(extras), flush=True)
    (tree,) = json.loads((HERE / "fork_weights.json").read_text())
    counts = Counter()
    walk(({"b": "", "a": "", "x": "b", "y": "b"}, "baxy", "axy"), tree, counts)
    print("Independent fork replay:", dict(counts))


if __name__ == "__main__":
    main()
