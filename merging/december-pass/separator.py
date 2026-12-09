"""Upper bounds from identifying where a merge crosses one monotone cut."""
from itertools import combinations
from math import comb


def append_weight(end, weight):
    """Place an aligned binary block of the specified size after prior leaves."""
    return ((end + weight - 1) // weight + 1) * weight


def steps(m, n, i, j):
    """Dual vertices are indexed by i from left and j from top, starting at zero."""
    s = n - j
    if i <= m and (i, j) != (m, 0):
        # Go right across the (s+1)st B, after i letters A.
        edge = ((i, s), 'B') if 1 <= j <= n else None
        yield (i + 1, j), edge
    if j <= n and (i, j) != (0, n):
        # Go down across the ith A, after s letters B.
        edge = ((i - 1, s), 'A') if 1 <= i <= m else None
        yield (i, j + 1), edge


def weight(m, n, edge, bounds):
    (a, b), letter = edge
    left = bounds[a, b]
    right = bounds[m - a - int(letter == 'A'), n - b - int(letter == 'B')]
    return 1 << (left + right)


def separator_bound(m, n, bounds):
    ends = {(0, 0): 0}
    for i in range(m + 2):
        for j in range(n + 2):
            if (i, j) not in ends:
                continue
            for dest, edge in steps(m, n, i, j):
                end = ends[i, j]
                if edge is not None:
                    end = append_weight(end, weight(m, n, edge, bounds))
                ends[dest] = min(ends.get(dest, end), end)
    return (ends[m + 1, n + 1] - 1).bit_length()


def merge_words(m, n):
    for positions in combinations(range(m + n), m):
        chosen = set(positions)
        a = b = 0
        a_positions, b_positions, edges = [], [], set()
        for t in range(m + n):
            if t in chosen:
                edges.add(((a, b), 'A'))
                a_positions.append(t)
                a += 1
            else:
                edges.add(((a, b), 'B'))
                b_positions.append(t)
                b += 1
        yield a_positions, b_positions, edges


def check_all_cuts(m, n, bounds):
    words = list(merge_words(m, n))
    best = None
    cuts = 0

    def visit(v, edges, separators):
        nonlocal cuts, best
        if v == (m + 1, n + 1):
            cuts += 1
            assert len(edges) == 1 + len(separators)
            for a_pos, b_pos, trail in words:
                matching = [z for z, edge in enumerate(edges) if edge in trail]
                assert len(matching) == 1
                for t, (a, b) in enumerate(separators):
                    assert (a_pos[a] < b_pos[b]) == (matching[0] > t)
            end = 0
            for edge in edges:
                end = append_weight(end, weight(m, n, edge, bounds))
            best = end if best is None else min(best, end)
            return
        for dest, edge in steps(m, n, *v):
            i, j = v
            inside = 1 <= i <= m and 1 <= j <= n
            divider = [(i - 1, n - j)] if inside else []
            visit(dest, edges + ([edge] if edge else []), separators + divider)

    visit((0, 0), [], [])
    assert cuts == comb(m + n + 2, m + 1) - 2
    assert (best - 1).bit_length() == separator_bound(m, n, bounds)
    return cuts, cuts * len(words)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    bounds = {(m, 0): 0 for m in range(20)}
    bounds.update({(0, n): 0 for n in range(45)})
    cuts = tests = 0
    for m in range(1, 20):
        for n in range(1, 45):
            bound = separator_bound(m, n, bounds)
            bounds[m, n] = min(m + n - 1, bound)
            assert 1 << bounds[m, n] >= comb(m + n, m)
            if m <= 4 and n <= 4:
                a, b = check_all_cuts(m, n, bounds)
                cuts += a
                tests += b
    print("Complete cuts on rectangles through 4 by 4:", cuts)
    print("Cut and merge-word pairs:", tests)
    for m, n in ((2, 5), (7, 12), (19, 44)):
        print("Upper bound from tape and cuts:", m, n, bounds[m, n])


if __name__ == '__main__':
    main()
