"""Check the short histories that certify the four-block ceiling."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from history import A, D, E, M

alphabet = dict(A=A, D=D, E=E, M=M)


def require(test):
    if not test:
        raise ValueError("path or coverage check failed")


def verify(word, cuts, charges=None):
    if charges is None:
        charges = [1]*len(word)
    stack = [0]
    ends = [1]
    for c in word:
        shift = len(stack)-1
        stack.extend(x+shift for x in alphabet[c])
        ends.append(len(stack))
    stack.extend([ends[-1], 0])
    inserted = [0]*len(word)
    for k in cuts:
        z = [y for x in stack for y in ((x,) if x else (0, 0))]
        require(2 <= k < len(z))
        for x in (z[0], z[k]):
            for i, (a, b) in enumerate(zip(ends, ends[1:])):
                if a <= -x < b or a < x <= b:
                    inserted[i] += 1
        raw = [-x for x in reversed(z[:k])] + z[k:]
        stack = [x for i, x in enumerate(raw) if x or not i or raw[i-1]]
    require(list(map(abs, stack)) == [0, *range(1, ends[-1]+1), 0])
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        require(inserted[i] == 2*(b-a)+charges[i])
        require(charges[i] != 1 or stack[a] < 0 or stack[b] < 0)
    return "".join("+" if stack[x] > 0 else "-" for x in ends)


def cover(prefix, remaining):
    for x, w in alphabet.items():
        cost = len(w)-7
        if cost <= remaining:
            require(any(prefix+x in p for p in paths))
            cover(prefix+x, remaining-cost)


paths = Path(__file__).with_name("paths.txt").read_text().splitlines()
paths = dict(row.split(maxsplit=1) for row in paths)
for word, data in paths.items():
    verify(word, map(int, data.split()))
cover("", 6)
print("verified", len(paths), "short paths and factor coverage")
word, *cuts = Path(__file__).with_name("surplus.txt").read_text().split()
require(word == "AMA")
print("verified AMA prices 1 2 1 with signs", verify(word, map(int, cuts), [1, 2, 1]))
