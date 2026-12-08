"""Exact replay for the adaptive fork lemma. Standard library only.
Run python3 -I -S -B check.py next to both JSON files and census.py.
"""

from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
from functools import lru_cache
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import census as prefixes


class Vec(tuple):
    def __add__(self, other):
        if len(self) != len(other):
            raise ValueError("dimension mismatch")
        return Vec(a + b for a, b in zip(self, other))

    def __sub__(self, other):
        if len(self) != len(other):
            raise ValueError("dimension mismatch")
        return Vec(a - b for a, b in zip(self, other))

    def __mul__(self, t):
        return Vec(t * a for a in self)

    __rmul__ = __mul__


def quadratic(A, B):
    # coefficients x_i x_j in lexicographic order, i<=j
    return Vec(
        A[i] * B[j] + (A[j] * B[i] if i != j else 0)
        for i, j in combinations_with_replacement(range(len(A)), 2)
    )


def extra_roots():
    # The majority order starts with all root labels in the indicated order.
    for case in [
        ({"b": "", "x": "", "a": ""}, "bxa", "bxa"),
        ({"b": "", "a": "", "x": "b", "y": "b"}, "bxya", "xya"),
    ]:
        seq = case[1]
        level = [case]
        while len(level[0][1]) - len(level[0][2]) < len(seq) - 1:
            level = [
                sub
                for current in level
                for sub in advance(current)
                if sub[1].startswith(seq)
            ]
        yield from level


def roots():
    yield {"b": "", "a": "", "x": "b", "y": "b"}, "baxy", "axy"


def advance(case):
    p, order, C = case
    if len(C) not in (2, 3) or order[-len(C) :] != C:
        raise ValueError("unexpected frontier")
    g = C[0]
    L = order[: -len(C)]
    H = L + g
    retained = C[1:]
    unused = "".join(j for j in "wtzjklmnpqrs" if j not in p)
    if len(unused) < 3 - len(retained):
        raise ValueError("not enough labels")
    options = []
    for bits in product((0, 1), repeat=len(L)):
        A = "".join(j for j, b in zip(L, bits) if b) + g
        if all(set(p[j]) <= set(A) for j in A):
            options.append(A)
    for count in range(4 - len(retained)):
        new = unused[:count]
        for choices in product(options, repeat=count):
            Q = {**p, **dict(zip(new, choices))}
            # Test all ways of interleaving the two lists in their orders.
            for seq in permutations(retained + new):
                c = "".join(seq)
                if "".join(j for j in c if j in retained) != retained:
                    continue
                if "".join(j for j in c if j in new) != new:
                    continue
                yield Q, H + c, c


def system(case, hitting):
    pred, order, frontier = case
    pred = {i: frozenset(s) for i, s in pred.items()}
    exits = frozenset(frontier)
    choices = {}

    def visit(I):
        if I in choices:
            return
        choices[I] = [j for j in pred if j not in I and pred[j] <= I]
        for j in choices[I]:
            visit(I | {j})

    visit(frozenset())

    @lru_cache(None)
    def e(I):
        if not I:
            return 1
        return sum(e(I - {i}) for i in I if all(i not in pred[j] for j in I))

    # E_I counts extensions per fixed order of I whose next element is outside D.
    # If three marked choices are available after J, no exterior point
    # could have been available at any I contained in J.
    blocked = [J for J in choices if len(choices[J]) >= 3]
    active = [I for I in choices if I & exits and not any(I <= J for J in blocked)]
    n = len(active)
    basis = [Vec(int(i == j) for j in range(n)) for i in range(n)]
    zero = Vec([0] * n)
    E = dict(zip(active, basis))
    F = {}
    for I in sorted(choices, key=len, reverse=True):
        F[I] = sum((F[I | {j}] for j in choices[I]), E.get(I, zero))
    one = F[frozenset()]
    lin = []
    quad = []
    q = quadratic
    # Gold constraints. An edge st encodes the minority event t preceding s.
    pairs = [(s, t) for s, t in combinations(order, 2) if s not in pred[t]]

    @lru_cache(None)
    def avoid(I, edges):
        if not I:
            return 1
        return sum(
            avoid(I - {i}, edges)
            for i in I
            if all(i not in pred[j] for j in I)
            and all(i != t or s in I for s, t in edges)
        )

    @lru_cache(None)
    def hit(edges):
        return Vec(e(I) - avoid(I, edges) for I in active)

    for a in pairs:
        for b in pairs:
            if a == b:
                row = one - 2 * hit((a,))
            else:
                row = one - hit((a,)) - hit((a, b))
            lin.append(row)
            for edge in dict.fromkeys((a, b)):
                s, t = edge
                other = b if edge == a else a

                def mult(I):
                    if s in I or t in I or not pred[t] <= I | pred[s]:
                        return 0
                    return (e(I) if edge == a else 0) + avoid(I, (other,))

                mass = Vec(mult(I) for I in active)
                miss = [I for i, I in enumerate(active) if mass[i]]
                if miss:
                    H = frozenset.intersection(*miss) | pred[s]
                    quad.append(q(row, F[H]) - q(mass, F[H | {t}]))
    # Hitting applied to full majority prefixes.
    for k in range(1, len(order) - len(frontier) + 1) if hitting else ():
        w = order[k]
        S = frozenset(order[:k])
        for g in sorted(S - pred[w]):
            G = sum(
                (
                    e(I) * F[I | {w}]
                    for I in choices
                    if I <= S and g in I and pred[w] <= I
                ),
                zero,
            )
            lin.append(6 * G - one)
            lin.append(4 * G - hit(((w, g),)))
            lin.append(2 * G - hit(((g, w),)))
            for a, b in [(1, 2), (2, 3), (3, 4), (1, 1)]:
                lin.append(
                    b * b * G + a * a * one - (2 * a * b + a * a) * hit(((g, w),))
                )
            if len(choices[S]) <= 2:
                lin.append(3 * G - one)
                lin.append(2 * G - hit(((w, g),)))
                lin.append(G - hit(((g, w),)))
    for I, J in combinations(choices, 2):
        if I <= J or J <= I:
            continue
        quad.append(q(F[I & J], F[I | J]) - q(F[I], F[J]))
    # products used only against the nonnegative exit variables
    # Fishburn for marked choices or the aggregate of unmarked choices.
    for I in choices:
        for j, k in combinations(choices[I], 2):
            quad.append(q(F[I], F[I | {j, k}]) - q(F[I | {j}], F[I | {k}]))
        if I in E:
            for j in choices[I]:
                quad.append(q(F[I], E[I | {j}]) - q(F[I | {j}], E[I]))
    return basis, lin, quad, active.index(frozenset(pred))


def verify(case, part, hitting=True):
    basis, lin, quad, m = system(case, hitting)
    n = len(basis)
    rows = lin + basis
    indices = [
        (i, j)
        for i, j in combinations_with_replacement(range(len(rows)), 2)
        if i < len(lin) <= j
    ]
    total = Vec([0] * (n * (n + 1) // 2))
    for idx, wgt in part:
        if type(idx) != int or idx < 0 or type(wgt) != int or wgt < 0:
            raise ValueError("bad row reference or multiplier")
        if idx < len(quad):
            V = quad[idx]
        else:
            i, j = indices[idx - len(quad)]
            V = quadratic(rows[i], rows[j])
        total = total + wgt * V
    col = list(combinations_with_replacement(range(n), 2)).index((m, m))
    strict = any(
        w > 0 and k >= len(quad) and indices[k - len(quad)][1] == len(lin) + m
        for k, w in part
    )
    if max(total) > 0 or (total[col] >= 0 and not strict):
        raise ValueError(("failed polynomial certificate", case, total))


def census_exclusion(case):
    # The separately verified census for pivot y is assumed here.
    p, o, c = case
    if o[: -len(c)] == "baxw" and p["w"] == "ba" and "y" in c:
        return c[0] != "y"
    if o[: -len(c)] != "bax" or "y" not in c or c[0] == "y":
        return False
    return p[c[0]] not in ("a", "ba") or p[c[0]] == "ba" and c[1] != "y"


def w_exclusion(case):
    p, o, c = case
    if not (
        o.startswith("baxyt")
        and len(o) - len(c) >= 4
        and p.get("t") == "bax"
        and p.get("w") in ("a", "ba")
    ):
        return False
    # w is delayed after b,a,x,y,t. Every marked point preceding
    # w after t must be allowed by the pending-w census.
    early = o[5 : o.index("w")]
    if not early:
        return False
    if len(early) == 1:
        return p[early] not in ("by", "bay", "bxy")
    if len(early) == 2:
        z, j = early
        return not (p["w"] == "ba" and p[z] == "by" and set(p[j]) == set("by" + z))
    return True


def banned(case):
    p, o, c = case
    if (
        "z" not in c
        or p["z"] not in ("by", "bay")
        or p.get("w") != "bax"
        or p.get("t") != "bax"
        or not o.startswith("baxyw")
        or len(o) - len(c) < 5
    ):
        return False
    n = len(o) - len(c)
    m = o.index("z")
    for v in prefixes.delayed_z()[9 if p["z"] == "by" else 11]:
        h = len(v)
        if m > h:
            continue
        if m == n and h != m:
            continue
        for sub in combinations(range(n, h), m - n):
            ix = tuple(range(n)) + sub
            A = dict(zip(o[:m], ix))
            if any(v[A[u]] != sum(1 << A[k] for k in p[u]) for u in A):
                continue
            if any(
                not (v[j] & ((1 << h) - (1 << n))) for j in range(n, h) if j not in ix
            ):
                continue
            return False
    return True


def replay(weights):
    counts = [0, 0, 0, 0, 0]

    def node(case, tree):
        if tree == "Y":
            if not census_exclusion(case):
                raise ValueError("invalid y census use")
            counts[2] += 1
        elif tree == "W":
            if not w_exclusion(case):
                raise ValueError("invalid w census use")
            counts[3] += 1
        elif tree == "Z":
            if not banned(case):
                raise ValueError("invalid z census use")
            counts[4] += 1
        elif isinstance(tree, dict) and set(tree) == {"advance"}:
            counts[1] += 1
            level(list(advance(case)), tree["advance"])
        else:
            verify(case, tree)
            counts[0] += 1

    def level(cases, items):
        if len(cases) != len(items):
            raise ValueError("missing case")
        for case, tree in zip(cases, items):
            node(case, tree)

    level(list(roots()), weights)
    return counts


def main():
    prefixes.check()
    census = prefixes.delayed_z()
    print("Surviving z words", [len(census[i]) for i in (9, 11)])
    extra = json.loads(Path(__file__).with_name("gold_weights.json").read_text())
    cases = list(extra_roots())
    if len(cases) != len(extra):
        raise ValueError("Missing initial case")
    for case, proof in zip(cases, extra):
        verify(case, proof, False)
    print("Longer initial segments", len(extra), "certificates")
    data = json.loads(Path(__file__).with_name("fork_weights.json").read_text())
    counts = replay(data)
    print("PASS. Fork certificates, expansions, uses of y, w and z censuses", counts)


if __name__ == "__main__":
    main()
