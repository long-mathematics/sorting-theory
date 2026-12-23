"""Check the obstruction on D, A+A, D via viable pairs on the finer alphabet."""
import sys
from pathlib import Path
from verify import replay, check
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from history import A, D, local, graph, project, edges
from special import reachable


def code(w):
    return "".join(chr(64+x) for x in w)


check(reachable(D, 1)[0] == {("+-", 1)})
check(reachable(A, 1)[0] == {("+-", 1), ("-+", 1), ("--", 1)})
paths = Path(__file__).resolve().parents[1]/"capacity"/"paths.txt"
for line in paths.read_text().splitlines():
    word, *cuts = line.split()
    if word in ("DAA", "AAD"):
        charges, signs = replay([code(A if c == "A" else D) for c in word], map(int, cuts))
        check(charges == [1, 1, 1])
        print(word, signs)

mid = local(A, [-1, -1])
s, t, f = graph([D, A], [1, -1, -1], [local(D, [1, -1]), mid])
u, v, g = graph([A, A], [-1, -1, 1], [mid, local(A, [-1, 1])])


def left(x):
    return project(x[0], len(D), len(D)+len(A)+1), x[1][1]


def right(x):
    return project(x[0], 0, len(A)+1), x[1][0]


check(left(s) == right(u))
ends = {left(x) for x in t} & {right(x) for x in v}
shared = edges(f, left) & edges(g, right)
reach = {left(s)}
while True:
    new = {y for x, y in shared if x in reach} - reach
    if not new:
        break
    reach.update(new)
check(not reach & ends)
print("DAA +--+ viable states, terminals, edges, reachable", len(f), len(g), len(ends), len(shared), len(reach))

_, t3, _ = graph([A, D], [-1, 1, -1], [local(A, [-1, 1]), local(D, [1, -1])])
last = {project(x[0], 0, len(A)+1) for x in t3}
matches = {x for x in v if right(x) in ends and project(x[0],len(A),2*len(A)+1) in last}
print("AA goals matching both adjacent pair terminal words", len(matches))
check((len(f), len(g), len(ends), len(shared), len(reach), len(matches)) == (575, 571, 2, 8, 4, 4))

cuts = [38, 5, 13, 15, 11, 39, 30, 3, 5, 3, 7, 5, 38, 40, 38, 3, 39,
        34, 38, 3, 36, 15, 17, 19, 21, 3, 17, 8, 11, 41, 28, 7, 5, 3,
        39, 6, 3, 8, 4, 40, 33, 37, 3, 35, 42]
P = A+tuple(x+len(A) for x in A)
check(replay([code(D), code(A), code(A), code(D)], cuts) == ([1, 1, 1, 2], "+-+-+"))
check(replay([code(D), code(P), code(D)], cuts) == ([1, 2, 2], "+--+"))
print("verified price five for D (A+A) D")
