"""Construct a joint history, then audit it in the uncontracted interval."""
from random import Random
from verify import audit, check, letters, replay, M
import sys


def start(words):
    u = [0]
    for w in words:
        a = len(u)-1
        u.extend(a+x for x in letters(w))
    return u+[len(u), 0]


def move(u, k):
    z = [a for x in u for a in ((x,) if x else (0, 0))]
    check(2 <= k < len(z))
    z[:k] = [-x for x in reversed(z[:k])]
    return [x for i, x in enumerate(z) if x or not i or z[i-1]]


def alternating(words, data):
    # The first and last roles are Y.
    check(len(words) % 2 == 1)
    u = start(words)
    cuts = []

    def cut(n, split=False):
        nonlocal u
        if split:
            check(u[n] == 0)
        k = n+u[:n].count(0)+int(split)
        cuts.append(k)
        u = move(u, k)

    def phase(s, length=1):
        # Token initially on top, representing 'length' compressed symbols.
        pos = 0
        for k in letters(s):
            cut(k+(length-1 if pos < k else 0))
            if pos < k:
                pos = k-1-pos

    def prepare(w, label):
        before, after = data[w][1].split("/")
        phase(before, u.index(label))
        cut(u.index(label))
        return after

    def finish(t, f, pending):
        if pending is None:
            check(f == 0)
            cut(t, True)
        else:
            phase(pending, t+1)
        cut(1+t+f, True)

    prev = prepare(words[0], 1)
    pending = None
    f = 0
    label = 1+len(words[0])
    for i in range(1, len(words), 2):
        x, y = words[i:i+2]
        label += len(x)
        nxt = prepare(y, label)
        before, after = data[x][0].split("/")
        phase(before)
        t = len(words[i-1])+len(x)
        cut(t)
        phase(prev)
        finish(t, f, pending)
        f += t
        pending, prev = after, nxt
        label += len(y)

    t = len(words[-1])+1
    cut(len(u)-1)
    cut(t)
    phase(prev)
    finish(t, f, pending)
    return cuts


def insert(words, index, data, cuts):
    # Lift a history through the sorted block at the prescribed positive label.
    w = words[index]
    u = start(words)
    a = 1+sum(map(len, words[:index]))
    out = []
    pos = 0
    for k in letters(data[w][3]):
        n = k+(a-1 if pos < k else 0)
        if pos < k:
            pos = k-1-pos
        out.append(n+u[:n].count(0))
        u = move(u, out[-1])
    small = start(words[:index]+words[index+1:])
    for k in cuts:
        z = [a0 for x in small for a0 in ((x,) if x else (0, 0))]
        out.append(k+(len(w) if a in map(abs, z[:k]) else 0))
        small = move(small, k)
    return out


def test(data):
    rng = Random(191)
    x_pool = [w for w, (x, _, _, _) in data.items() if x != "-"]
    y_pool = [w for w, (_, y, _, _) in data.items() if y != "-"]
    paid_pool = [w for w, (_, _, _, b) in data.items() if b != "-"]
    cases = 0
    for m in (1, 3, 5, 7, 9, 11, 15, 21):
        for i in range(40):
            words = [rng.choice(x_pool if j % 2 else y_pool) for j in range(m)]
            route = alternating(words, data)
            h, sig = replay(words, route)
            check(h == [1]*m and sig == "-+"*((m+1)//2))
            j = rng.randrange(1, m+1, 2)
            big = words[:j]+[M if i % 2 else rng.choice(paid_pool)]+words[j:]
            lifted = insert(big, j, data, route)
            h, signs = replay(big, lifted)
            check(h == [1]*j+[2]+[1]*(m-j) and signs == sig[:j]+"+"+sig[j:])
            cases += 2
    print("assembled histories replayed", cases)


if __name__ == "__main__":
    test(audit(sys.stdin))
