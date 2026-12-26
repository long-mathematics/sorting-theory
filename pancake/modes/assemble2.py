"""Expand mixed alternating scripts and audit their original endpoint charges."""
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "surplus"))
from assemble import insert, move, start
from verify import check, letters, replay, M


def alternating(words, choices, data, modes):
    """Start with Y in mode zero. Each successive X,Y pair shares a mode."""
    check(len(words) == 1 + 2*len(choices))
    u = start(words)
    cuts = []

    def cut(n, split=False):
        nonlocal u
        if split:
            check(u[n] == 0)
        k = n + u[:n].count(0) + int(split)
        cuts.append(k)
        u = move(u, k)

    def phase(s, width=1):
        # A token starts on top and occupies width compressed symbols.
        pos = 0
        for k in letters(s):
            if k == 1:
                check(pos == 0 and width > 1)
            cut(k + (width-1 if pos < k else 0))
            if pos < k:
                pos = k-1-pos

    def prepare(y, label, mode):
        script = modes[y][2] if mode else data[y][1]
        before, after = script.split("/")
        phase(before, u.index(label))
        if mode:
            check(u[0] == -label)
        else:
            cut(u.index(label))
        return after

    def finish(t, f, pending):
        if pending is None:
            check(f == 0)
            cut(t, True)
        else:
            phase(pending, t+1)
        cut(1+t+f, True)

    prev = prepare(words[0], 1, 0)
    pending = None
    f = previous = 0
    label = 1+len(words[0])
    for i, mode in zip(range(1, len(words), 2), choices):
        x, y = words[i:i+2]
        label += len(x)
        nxt = prepare(y, label, mode)
        before, after = modes[x][mode].split("/")
        phase(before)
        # In mode one the shared seam travels with X instead of Y.
        t = len(words[i-1])-previous + len(x)+mode
        cut(t)
        phase(prev)
        finish(t, f, pending)
        f += t
        previous, pending, prev = mode, after, nxt
        label += len(y)

    t = len(words[-1])-previous+1
    cut(len(u)-1)
    cut(t)
    phase(prev)
    finish(t, f, pending)
    return cuts


def reflect(words, cuts):
    def dual(w):
        n = len(w)
        return "".join(chr(64+n+2-x) for x in (n+1, *letters(w)[:0:-1]))

    # The outer cuts split the final outside run and insert no owned ports.
    k = sum(map(len, words))+4
    return [dual(w) for w in reversed(words)], [k, *cuts, k]


def test(data, modes):
    rng = Random(2718)
    xs = [[w for w, v in modes.items() if v[d] != "-"] for d in (0, 1)]
    ys = [[w for w, v in data.items() if v[1] != "-"],
          [w for w, v in modes.items() if v[2] != "-"]]
    paid = [w for w, v in data.items() if v[3] != "-"]
    special_x = [w for w in xs[0] if modes[w][0].endswith("/A")]
    special_y = [w for w in ys[1] if not modes[w][2].startswith("B/")]
    check(special_x and special_y)
    cases = 0

    def audit_both(words, route, prices, signs):
        nonlocal cases
        check(replay(words, route) == (prices, signs))
        check(replay(*reflect(words, route)) == (prices[::-1], signs[::-1]))
        cases += 2

    patterns = [p for n in range(6) for p in product((0, 1), repeat=n)]
    for n in (7, 10):
        patterns.extend(tuple(rng.randrange(2) for _ in range(n)) for _ in range(12))
    for choices in patterns:
        for special in (False, True):
            words = [rng.choice(ys[0])]
            for d in choices:
                x = rng.choice(special_x if special and not d else xs[d])
                y = rng.choice(special_y if special and d else ys[d])
                words.extend((x, y))
            cuts = alternating(words, choices, data, modes)
            m = len(words)
            sig = "-+"*((m+1)//2)
            audit_both(words, cuts, [1]*m, sig)
            j = rng.randrange(1, m+1, 2)
            big = words[:j]+[M if special else rng.choice(paid)]+words[j:]
            lifted = insert(big, j, data, cuts)
            audit_both(big, lifted, [1]*j+[2]+[1]*(m-j), sig[:j]+"+"+sig[j:])
    print("mixed histories replayed", cases)
