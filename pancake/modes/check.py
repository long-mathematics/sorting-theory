"""Check the local scripts and produce all exceptions to composition."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
from assemble2 import test
from potential import audit_potential
from extend import extend
from verify import audit, C, check, rev, letters, replay

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "surplus"
P = 50


def reflect(w):
    return "A"+"".join(chr(130+len(w)-ord(c)) for c in w[:0:-1])


def roles(w, extra):
    s = len(w)
    b = s+1
    base = letters(w)
    for role, script in zip(("X0", "X1", "Y1"), extra, strict=True):
        if script == "-":
            continue
        left, right = map(letters, script.split("/"))
        check(len(left)+len(right) == s+(role == "X1"))
        u = {"X0": rev(base), "X1": rev(base+(b,)), "Y1": (P,)+base+(b,)}[role]
        inserted = 0
        for phase, cuts in enumerate((left, right)):
            if phase:
                if role == "Y1":
                    check(u[:2] == (-1, -P) and u[-1] == b)
                    u = u[2:]
                else:
                    check(u[-1] == -1 and right and u[0] not in (1, -b))
                    u = ((-b if role == "X0" else P),)+u
            for i, k in enumerate(cuts):
                if k == 1:
                    check(role == "X0" and phase == 1 and len(cuts) == 1)
                else:
                    check(2 <= k < len(u))
                t, x, y = u[0], u[k-1], u[k]
                if role == "Y1":
                    check(abs(x) != P and abs(y) != P)
                    check((abs(t) == P) == (not phase and not i))
                if role.startswith("X") and phase:
                    token = b if role == "X0" else P
                    check(abs(y) != token and (abs(t) == token) == (i == 0))
                for port in (t, y):
                    check(port not in (1, -P))
                    inserted += port not in (P, -b)
                u = rev(u[:k])+u[k:]
        check(inserted == 2*s-1+(role == "X1"))
        if role == "Y1":
            check(tuple(map(abs, u)) == tuple(range(2, b+1)) and u[-1] == b)
        else:
            if role == "X1":
                check(u[0] == -P)
                u = u[1:]
            check(u[0] == b and u[-1] == -1)
            check(tuple(map(abs, u)) == tuple(range(b, 0, -1)))


def classify(data, modes):
    check(data.keys() == modes.keys())
    delete = {w for w in data if data[w][2] != "-"}
    for line in (OLD/"one.txt").read_text().splitlines():
        w, *cuts = line.split()
        if replay([w], map(int, cuts)) == ([1], "++"):
            delete.add(w)
    for line in (HERE/"deletions.txt").read_text().splitlines():
        w, path = line.split()
        check(w in data and replay([w], letters(path)) == ([1], "++"))
        delete.add(w)
    closed = {w for w in data if data[w][3] != "-"}
    masks = {}
    for w, row in modes.items():
        roles(w, row)
        a, b, c = row
        masks[w] = ((a != "-")+2*(b != "-"), (data[w][1] != "-")+2*(c != "-"))
    check(masks["ACGEBFD"] == (3, 3))
    hist = Counter()
    types = defaultdict(list)
    for w, (x, y) in masks.items():
        r = reflect(w)
        check(len(w) == 12 or r in data)
        check(reflect(r) == w)
        d = w in delete or r in delete
        p = w in closed or r in closed
        t, z = masks.get(r, (0, 0))
        types[len(w)-6, x, y, z, t, d, p].append(w)
        for bit in (1, 2):
            if w != C:
                if not (x & y) or (len(w) == 8 and not (x & y & bit)):
                    continue
                if x == y != 3 and not d:
                    continue
                check(x == 3 or w in closed)
                check(len(w) != 7 or x == y == 3)
            else:
                check(d)
            hist[bit, len(w)] += 1
    for bit in (1, 2):
        print("uncapped alphabet", bit-1, *(hist[bit, n] for n in range(7, 13)))
        check(sum(hist[bit, n] for n in range(7, 13)) == 72741)
    print("distinct records", len(types))
    return types


def move(q, x, y):
    # Bit 4 is positive. Bits 1 and 2 represent the two negative modes.
    return (x if q & 4 else 0) | (4 if q & y else 0)


@lru_cache(None)
def step(q, v):
    a, b, c, d, biggest = q
    n, x, y, z, t, delete, paid = v

    def skip(mask):
        return mask if delete else (mask & 4 if paid else 0)

    return (move(a, x, y), move(b, x, y) | skip(a),
            move(c, z, t), move(d, z, t) | skip(c),
            max(biggest, n if delete else 0))


def enumerate_cases(types):
    initial = (7, 0, 7, 0, 0)
    layers = [{initial}]+[set() for _ in range(11)]
    for i, states in enumerate(layers):
        for v in types:
            if i+v[0] <= 11:
                layers[i+v[0]].update(step(q, v) for q in states)
    failures = {(i, q) for i, layer in enumerate(layers) for q in layer
                if not any(q[:4]) and i > 5+q[4]}
    needed = set(failures)
    edges = defaultdict(list)
    for i in reversed(range(11)):
        for q in layers[i]:
            for v in types:
                j = i+v[0]
                if j > 11:
                    continue
                after = (j, step(q, v))
                if after in needed:
                    needed.add((i, q))
                    edges[i, q].append((v, after))

    def visit(state, prefix):
        if state in failures:
            labels = ["D" if v[5] else "P" if v[6] else "N" for v in prefix]
            for words in product(*(types[v] for v in prefix)):
                yield state[0], words, " ".join(k+w for k, w in zip(labels, words))
        for v, after in edges[state]:
            yield from visit(after, prefix+(v,))

    yield from visit((0, initial), ())


def run():
    with open("rows") as stream:
        data = audit(stream)
    with open("modes") as stream:
        modes = {w: (a, b, c) for w, a, b, c in map(str.split, stream)}
    types = classify(data, modes)
    audit_potential(types)
    test(data, modes)
    direct = set()
    for line in (HERE/"paths.txt").read_text().splitlines():
        *words, path = line.split()
        h, signs = replay(words, letters(path))
        check(sum(h) <= len(h)+1)
        check(all(v == 2 or (v == 1 and signs[i:i+2] != "++") for i, v in enumerate(h)))
        direct.add(tuple(words))
    print("direct witnesses", len(direct))
    counts = Counter()
    with open("requests", "w") as all_cases, open("todo", "w") as shorter:
        for defect, words, line in enumerate_cases(types):
            counts[defect] += 1
            print(line, file=all_cases)
            if words in direct:
                direct.remove(words)
            else:
                print(line, file=shorter)
    check(not direct and counts == {8: 2, 9: 118, 10: 4639, 11: 186498})
    print("exceptions at defects 8 through 11", *(counts[i] for i in range(8, 12)))
    extend(types)


if __name__ == "__main__":
    run()
