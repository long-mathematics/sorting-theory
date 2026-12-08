"""Independent finite tests of (4) and the waiting argument in (5).

Run with python3 -I -S -B cutoff.py. No certificate or verifier is imported.
Every order is naturally labelled, so the labels give a linear extension.
No majority, width or failure-of-Gold hypothesis is imposed. In (4) we test
only the first, non-strict inequality. In (5) the *actual missing mass*
replaces the slack in the failure-of-Gold inequality, which need not hold.

Point sets use bit masks, with each point represented by one bit. The waiting
test also uses a separate bit mask for a set of complete linear extensions.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import permutations, product


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


def orders(size, pred=None, ideals=(0,)):
    """Generate all naturally labelled orders, with their complete ideal lists."""
    if pred is None:
        pred = {}
    if len(pred) == size:
        yield pred, ideals
        return
    x = 1 << len(pred)
    for D in ideals:
        # Choose the entire strict lower set of the new maximal point x.
        extra = tuple(I | x for I in ideals if D & ~I == 0)
        yield from orders(size, pred | {x: D}, ideals + extra)


def cutoff(pred, ideals, stats):
    """Count extensions by first letter on arbitrary induced suborders."""
    full = sum(pred)

    @cache
    def e(mask):
        if not mask:
            return 1
        return sum(e(mask ^ x) for x in bits(mask) if not pred[x] & mask)

    for w, D in pred.items():
        S = w - 1  # all labels strictly earlier than the pivot
        if S == D:
            continue
        # Classify by the set I before w, insisting that I is contained in S.
        slots = [
            (I, e(I) * e(full ^ I ^ w)) for I in ideals if I & ~S == 0 and D & ~I == 0
        ]
        H = sum(count for _, count in slots)
        for B in ideals:
            J = D & ~B
            R = S & ~(D | B)
            if B & ~S or J.bit_count() > 1 or not R:
                continue
            if any(B & ~pred[r] for r in bits(R)):
                continue
            maxima = R
            for r in bits(R):
                maxima &= ~pred[r]
            for x in bits(maxima):
                G = sum(count for I, count in slots if I & x)
                # beta = |R| e(R-x)/e(R). Clear all denominators.
                a = R.bit_count() * e(R ^ x)
                b = (J.bit_count() + 1) * e(R)
                gap = b * H - (a + b) * G
                if gap < 0:
                    raise ValueError(("cutoff", pred, w, B, x, G, H, a, b))
                stats["cases"] += 1
                stats["B outside D"] += bool(B & ~D)
                stats["equality"] += gap == 0
    e.cache_clear()


def extension_data(pred):
    """Enumerate full orders, indexing comparisons and all prefix sets."""
    first = defaultdict(int)
    actual = defaultdict(int)
    prefixes = Counter()
    total = 0

    def visit(I, word):
        nonlocal total
        if len(word) != len(pred):
            for x, D in pred.items():
                if not I & x and not D & ~I:
                    visit(I | x, word + (x,))
            return
        flag = 1 << total
        total += 1
        seen = 0
        for x in word:
            prefixes[seen] += 1
            first[seen, x] |= flag
            for t in bits(seen):
                actual[x, t] |= flag  # event (x,t) means t precedes x
            seen |= x

    visit(0, ())
    return first, actual, prefixes, total


def waiting(pred, ideals, stats):
    """Test both contributions of (5) directly on complete extensions."""
    first, actual, prefixes, total = extension_data(pred)
    full = sum(pred)
    for M in ideals:
        if M == full or M.bit_count() < 2:
            continue
        edges = [
            (s, t)
            for s, t in permutations(bits(M), 2)
            if not (pred[s] & t or pred[t] & s)
        ]
        if not edges:
            continue

        # Group full extensions by the marked set I seen before the first
        # exterior letter. The groups partition the actual extension space.
        exits = defaultdict(int)
        for (I, x), group in first.items():
            if not I & ~M and not x & M:
                exits[I] |= group
        if sum(group.bit_count() for group in exits.values()) != total:
            raise ValueError(("incomplete exit partition", pred, M))
        stats["marked ideals"] += 1
        witnessed = {}
        eligible = {}
        for edge in edges:
            s, t = edge
            witnessed[edge] = actual[edge] & sum(
                group for I, group in exits.items() if I & t
            )
            eligible[edge] = [
                (I, group)
                for I, group in exits.items()
                if not I & (s | t) and not pred[t] & ~(I | pred[s])
            ]

        for A, B in product(edges, repeat=2):
            missing_A = actual[A] & ~witnessed[A]
            missing_union = (actual[A] | actual[B]) & ~(witnessed[A] | witnessed[B])
            for Z in (A,) if A == B else (A, B):
                other = B if Z == A else A
                s, t = Z
                common = M
                single = union = 0
                for I, group in eligible[Z]:
                    # Count m_I E_I directly. Each complete word contributes
                    # once for A if Z=A and once for an unwitnessed union.
                    unobserved = group & ~witnessed[other]
                    if Z == A:
                        single |= group
                    if Z == A or unobserved:
                        common &= I
                    union |= unobserved
                if not (single or union):
                    continue
                # Intersect only sets with positive contribution. Omitting
                # zero-probability exits can enlarge J0, strengthening the
                # bound by monotonicity of the first probability of t.
                J0 = pred[s] | common
                den = prefixes[J0]
                num = first[J0, t].bit_count()
                if not 0 < num <= den or J0 & (s | t):
                    raise ValueError(("invalid conditioning set", pred, M, A, B, Z))
                # Each claimed success must be missing from the witnessed
                # term. Test the probability bound separately for each term,
                # then test their sum against the two actual missing counts.
                for group, missing in ((single, missing_A), (union, missing_union)):
                    success = group & actual[Z]
                    if (
                        success & ~missing
                        or success.bit_count() * den < group.bit_count() * num
                    ):
                        raise ValueError(("waiting", pred, M, A, B, Z, J0))
                lhs = (missing_A.bit_count() + missing_union.bit_count()) * den
                rhs = (single.bit_count() + union.bit_count()) * num
                if lhs < rhs:
                    raise ValueError(("missing mass", pred, M, A, B, Z, J0))
                stats["cases"] += 1
                stats["equal comparisons"] += A == B
                stats["multiple exterior points"] += (full ^ M).bit_count() > 1
                stats["waiting for predecessors"] += bool(pred[s] & ~common)
                stats["witnessed other"] += bool(single & witnessed[other])


def main():
    for name, test, sizes in (
        ("Waiting", waiting, range(3, 7)),
        ("Cutoff", cutoff, (7,)),
    ):
        stats = Counter()
        for n in sizes:
            for pred, ideals in orders(n):
                stats["orders"] += 1
                test(pred, ideals, stats)
        print(name, list(sizes), dict(stats), flush=True)


if __name__ == "__main__":
    main()
