"""Verify the prefix-search lower bound for strict growth in row 19."""
from functools import cache
from itertools import accumulate
from math import comb
from pathlib import Path
import sys


@cache
def analytic_lower(i, j):
    """Leaf counting and the Li--Sun--Zhang tape-merge rectangle."""
    a, b = sorted((i, j))
    if a == 0:
        return 0
    return max((comb(a+b, a)-1).bit_length(), a+min(b, 38*a//25)-1)


def certified_gain(N, n0, J, extra):
    def lower(i, j):
        return max(analytic_lower(i,j), extra.get((i, min(j,118)), 0))

    d = lower(N,n0)
    after = [d] * (J + 1)
    for i in range(N - 1, 0, -1):
        row = [min(d, lower(i,j)) for j in range(J+1)]
        masses = list(accumulate((1 << (d-gain) for gain in after), initial=0))
        for j in reversed(range(J)):
            for end in range(j + 1, J + 1):
                mass = masses[end] - masses[j]
                # Floor of -log2(sum_{h=j}^{end-1} 2^(-after[h])).
                rank = d - (mass-1).bit_length()
                row[j] = max(row[j], min(row[end], rank) - 1)
                # rank decreases with end, so no remaining choice can improve row[j].
                if rank - 1 <= row[j]:
                    break
        after = list(accumulate(row, max))
    return after[0]


def first_cutoff(extra):
    low, high = 19, 200
    if certified_gain(20, high, 200, extra) < 1:
        raise ValueError("upper search endpoint did not certify strict growth")
    while high > low + 1:
        trial = (low + high)//2
        if certified_gain(20, trial, 200, extra) >= 1:
            high = trial
        else:
            low = trial
    return high


def main():
    print("Analytic input cutoff", first_cutoff({}))
    if len(sys.argv) == 1:
        return
    extra, roots = {}, {}
    for line in Path(sys.argv[1]).read_text().splitlines():
        if line.startswith("roots "):
            n, upper, exclusions, survivors = map(int,line.split()[1:])
            roots[n] = survivors
        else:
            i, j, value = map(int,line.split())
            extra[i,j] = value
    if len(extra) != 20*118 or set(roots) != set(range(19,119)):
        raise ValueError("incomplete rectangle transcript")
    cutoff = first_cutoff(extra)
    print("Certified rectangle cutoff", cutoff)
    remaining = {n:roots[n] for n in range(19,cutoff) if roots[n]}
    print("Remaining n and number of possible roots up to reversal", remaining)


if __name__ == "__main__":
    main()
