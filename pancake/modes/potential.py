"""Check the uncapped proof's orientation average on all 25 state pairs."""
from collections import Counter

# States are empty, waiting with modes {0}, {1}, {0,1}, and conflict.
H = ((0, 3, 3, 2, 1),
     (3, 4, 3, 2, 2),
     (3, 4, 4, 2, 4),
     (2, 2, 2, 1, 2),
     (1, 4, 2, 2, 0))


def step(a, x, y):
    if a == 0:
        return x
    return 0 if a == 4 or a & y else 4


def audit_potential(types):
    totals = Counter()
    classes = 0
    for (defect, x, y, z, t, delete, paid), words in types.items():
        if not (x & y and z & t):
            continue
        if not delete and ((x == y != 3) or (z == t != 3)):
            continue
        if not paid and (x != 3 or z != 3):
            continue
        totals[defect+6] += len(words)
        classes += 1
        for a in range(5):
            for b in range(5):
                i, j = step(a, x, y), step(b, z, t)
                cost = 3*((i == 4)+(j == 4))
                if H[i][j]-H[a][b] > defect-cost:
                    raise ValueError((a, b, words[0]))
    if totals != {7: 15, 8: 43, 9: 716, 10: 5278, 11: 64711}:
        raise ValueError(totals)
    print("two orientations plus C", sum(totals.values())+1, "inequalities", 25*classes)
