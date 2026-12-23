"""Read all local scripts and special histories without trusting the search."""
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
M, C = "AFKDIBGLEJCH", "AICFLDGJBHKE"


def check(ok):
    if not ok:
        raise ValueError("certificate failure")


def letters(s):
    return tuple(ord(c)-64 for c in s)


def rev(u):
    return tuple(-x for x in reversed(u))


def local(word, x, y, closed1, closed2):
    w = letters(word)
    b = len(w)+1
    check(sorted(w) == list(range(1, b)) and w[0] == 1)
    check(all(abs(i-j) > 1 for i, j in zip(w, w[1:]+(b,))))

    def phase(u, script, kind):
        total = 0
        for i, k in enumerate(letters(script)):
            check(2 <= k < len(u))
            t, last, next_letter = u[0], u[k-1], u[k]
            # P is represented by 50. Its first symbol is zero.
            check(t != -50 and last != 50 and abs(next_letter) != 50)
            if kind == "Y1":
                check(abs(last) != 50)
            if kind == "X2":
                check((i == 0 and t == -b) or (i > 0 and abs(t) != b))
                check(abs(next_letter) != b)
            for port in (t, next_letter):
                if port not in (50, -b, 1):
                    total += 1
                else:
                    check(port != 1)
            u = rev(u[:k])+u[k:]
        return u, total

    if x != "-":
        l, r = x.split("/")
        v, n = phase(rev(w), l, "X1")
        check(v[-1] == -1 and r)
        u, m = phase((-b,)+v, r, "X2")
        check(u[0] == b and u[-1] == -1)
        check(tuple(map(abs, u)) == tuple(range(b, 0, -1)))
        check(n+m == 2*len(w)-1)
    if y != "-":
        l, r = y.split("/")
        u, n = phase((50,)+w+(b,), l, "Y1")
        p = u.index(50)
        check(p > 0 and abs(u[0]) == 2 and u[p+1] == 1)
        v, m = phase(rev(u[:p])+u[p+1:], r, "Y2")
        check(v[0] == -1 and v[-1] == b)
        check(tuple(map(abs, v)) == tuple(range(1, b+1)))
        check(n+m == 2*len(w)-1)
    for h, s in enumerate((closed1, closed2), 1):
        if s == "-":
            continue
        u, n = phase((50,)+w+(b,), s, "closed")
        check(u[:2] == (50, 1) and u[-1] == b)
        check(tuple(map(abs, u[1:])) == tuple(range(1, b+1)))
        check(n == 2*len(w)+h)


def replay(words, cuts):
    u, borders = [0], [1]
    for word in words:
        u.extend(x+borders[-1]-1 for x in letters(word))
        borders.append(len(u))
    u.extend((len(u), 0))
    h = [-2*len(w) for w in words]
    for k in cuts:
        z = [a for x in u for a in ((x,) if x else (0, 0))]
        check(2 <= k < len(z))
        for x in (z[0], z[k]):
            for i, (a, b) in enumerate(zip(borders, borders[1:])):
                h[i] += int(a <= -x < b or a < x <= b)
        raw = [-x for x in z[k-1::-1]]+z[k:]
        u = [x for i, x in enumerate(raw) if x or not i or raw[i-1]]
    check(list(map(abs, u)) == [0, *range(1, borders[-1]+1), 0])
    return h, "".join("+" if u[j] > 0 else "-" for j in borders)


def audit(stream):
    data = {}
    counts = Counter()
    for row in stream:
        word, x, y, a, b = row.split()
        check(word not in data)
        local(word, x, y, a, b)
        data[word] = (x, y, a, b)
        n = len(word)
        counts[n, "all"] += 1
        if x != "-" and y != "-":
            counts[n, "both"] += 1
            check(n == 11 or b != "-")
        elif n in (10, 11) and (x != "-" or y != "-"):
            check(b != "-")
            counts[n, "one"] += 1
    check(set(w for w in data if len(w) == 12) == {C, M})
    check(data[M][3] != "-" and data[C][2] != "-")
    for n in range(7, 12):
        print(n, *(counts[n, k] for k in ("all", "both", "one")))
    print("ordinary alphabet", sum(counts[n, k] for n in range(7, 12)
                                   for k in ("both", "one")))
    delete = {w for w in data if data[w][2] != "-"}
    opposite = set()
    for line in (HERE/"one.txt").read_text().splitlines():
        w, *cuts = line.split()
        check(w in data)
        h, sig = replay([w], map(int, cuts))
        check(h == [1])
        if sig == "++":
            delete.add(w)
        else:
            check(sig == ("-+" if data[w][0] != "-" else "+-"))
            opposite.add(w)
    print("single histories", len((HERE/"one.txt").read_text().splitlines()))
    seen = set()
    for line in (HERE/"two.txt").read_text().splitlines():
        a, b, j, cuts = line.split()
        check(a in data and b in data)
        h, sig = replay([a, b], letters(cuts))
        j = int(j)
        check(all(q != 1 or sig[i:i+2] != "++" for i, q in enumerate(h)))
        if j == 4:
            check(sum(h) == 3 and min(h) == 1)
        else:
            check(h == [1, 1] and (j == 3 or sig[j] == "+"))
        seen.add((a, b, j))
    print("joint histories", len(seen))
    seven = [w for w in data if len(w) == 7]
    check(len(seven) == 15)
    for r in seven:
        check((M, r, 3) in seen and (r, M, 3) in seen)
    for w, (x, y, _, _) in data.items():
        if len(w) not in (10, 11) or (x == "-") == (y == "-") or w in delete:
            continue
        if len(w) == 11:
            pair = (w, M, 4) if x != "-" else (M, w, 4)
            check(w in opposite or pair in seen)
        else:
            for r in seven:
                if x != "-":
                    check(all((r, w, k) in seen for k in (0, 2)) and (w, r, 1) in seen)
                else:
                    check(all((w, r, k) in seen for k in (0, 2)) and (r, w, 1) in seen)
    return data


if __name__ == "__main__":
    audit(sys.stdin)
