"""Reproduce the sorted-block bounds from the sorting table and seven residuals.

Run with Python 3.11+, g++ supporting C++20 and 128-bit unsigned integers.
The verifier compiles into a temporary directory and reads no stored results.
"""
from collections import Counter
from math import factorial, prod
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


N = 23
BUDGET = 75
# S(k) through k=22. Table 7 of Stober and Weiss.
SORT = (0, 0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 30, 34, 38, 42,
        46, 50, 54, 58, 62, 66, 71)
ROOTS = ((6,), (9,), (21,), (3, 5), (4, 5), (10, 10), (5, 5, 10))


def profiles(total, minimum=1):
    if total == 0:
        yield ()
    for k in range(minimum, total + 1):
        for tail in profiles(total - k, k):
            yield (k,) + tail


def volume(profile):
    return factorial(N) // prod(factorial(k) for k in profile)


def residual_budget(profile):
    return BUDGET - sum(SORT[k] for k in profile)


def check_roots():
    cpp = Path(__file__).resolve().parents[1] / "code" / "verify.cpp"
    with TemporaryDirectory() as temp:
        binary = Path(temp) / "verify"
        subprocess.run(["g++", "-O3", "-std=c++20", str(cpp), "-o", str(binary)],
                       check=True)
        for root in ROOTS:
            budget = residual_budget(root)
            result = subprocess.run([str(binary), str(budget), *map(str, root)],
                                    check=True, capture_output=True, text=True)
            match = re.fullmatch(
                r"orders (\d+), comparisons left (\d+), admissible representatives (\d+)\n"
                r"REFUTED  states (\d+)  queries (\d+)  hits (\d+)\n",
                result.stdout)
            if not match or (int(match[1]), int(match[2])) != (volume(root), budget):
                raise ValueError(f"Residual certificate failed for {root}: {result.stdout}")
            print(f"chains {root}, depth {budget}, extensions {volume(root)}, REFUTED",
                  flush=True)


def count():
    outcomes = Counter()
    small = Counter()
    survivors = []
    for p in profiles(N):
        if p == (N,):
            continue
        if volume(p) > (1 << residual_budget(p)):
            reason = "count"
        elif any(Counter(root) <= Counter(p) for root in ROOTS):
            reason = "residual"
        else:
            reason = "undecided"
            survivors.append(p)
        outcomes[reason] += 1
        small[len(p), reason] += 1
    assert outcomes == {"count": 1146, "residual": 39, "undecided": 69}
    assert min(map(len,survivors)) == 6
    print("blocks  count  residual  undecided")
    for k in range(2, 7):
        print(k, *(small[k, reason] for reason in ("count", "residual", "undecided")))
    print("All proper profiles:", dict(sorted(outcomes.items())))
    for p in survivors:
        if len(p) == 6:
            print("Six-block survivor:", p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions by running without -O.")
    check_roots()
    count()
