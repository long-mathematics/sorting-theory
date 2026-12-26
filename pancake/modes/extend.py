"""Uncapped bound for defects 12 and 13. Uses the verified record dictionary."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from verify import M, check, letters, replay


def advance(q, v):
    _, x, y, z, t, delete, paid = v

    def scan(a, b, c, left, right):
        def take(s):
            return (left if s & 4 else 0) | (4 if s & right else 0)

        def omit(s):
            return s if delete else s & 4 if paid else 0

        return take(a), take(b) | omit(a), take(c) | omit(b)

    return scan(*q[:3], x, y)+scan(*q[3:], z, t)


def residual(types, budget):
    # A larger deletable block leaves defect at most eleven.
    options = [v for v in types if not v[5] or v[0] <= budget-12]

    @lru_cache(None)
    def needed(q, remaining):
        if remaining == 0:
            return not any(q)
        return any(needed(advance(q, v), remaining-v[0]) for v in options
                   if v[0] <= remaining)

    def walk(q, remaining, prefix):
        if remaining == 0:
            for words in product(*(types[v] for v in prefix)):
                yield words, "".join("D" if v[5] else "P" if v[6] else "N"
                                     for v in prefix)
            return
        for v in options:
            if v[0] > remaining:
                continue
            new = advance(q, v)
            if needed(new, remaining-v[0]):
                yield from walk(new, remaining-v[0], prefix+(v,))

    yield from walk((7, 0, 0, 7, 0, 0), budget, ())


def extend(types):
    singletons = set()
    mm = False
    for line in Path(__file__).with_name("short.txt").read_text().splitlines():
        *words, path = line.split()
        h, signs = replay(words, letters(path))
        if len(words) == 1:
            check(h == [1] and signs in ("+-", "-+"))
            singletons.add((words[0], signs))
        else:
            check(words == [M, M] and h == [1, 2] and signs[:2] == "--")
            mm = True
    totals = [0, 0]
    exceptional = paired = 0
    with open("twice", "w") as out:
        for j in range(2):
            seen = set()
            for words, kinds in residual(types, 12+j):
                check(words not in seen)
                seen.add(words)
                totals[j] += 1
                if len(words) == 3:
                    a, b, c = words
                    if a == c == M:
                        check(mm and kinds[1] == "D")
                        paired += 1
                    else:
                        check(kinds == "PPP")
                        check((a, "-+") in singletons or (c, "+-") in singletons)
                        exceptional += 1
                    continue
                check(len(words) in (4, 5))
                print(*(k+w for k, w in zip(kinds, words)), file=out)
    check(totals == [24, 226561] and exceptional == 184 and paired == 15)
    print("exceptions at defects 12 and 13", *totals, "triples", exceptional, paired)
