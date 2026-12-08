"""Check the width-three equality reduction with both existing proof engines."""

import json
from itertools import permutations, product
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent / "verify"
sys.path.insert(0, str(VERIFY))

import adaptive_check


def initial_cases():
    """The frontier must contain both types of exclusive successors."""
    for frontier in ("uv", "uvq"):
        for parents in product(("ba", "bx", "bax"), repeat=len(frontier)):
            if "ba" in parents and "bx" in parents:
                pred = {"b": "", "a": "", "x": "b"}
                pred.update(zip(frontier, parents))
                yield pred, "bax" + frontier, frontier


def replay_cases():
    """Start with an exclusive pair and optionally insert one more point."""
    patterns = set(permutations((0, 1)))
    for extra in range(3):
        patterns.update(permutations((0, 1, extra)))
    for pattern in sorted(patterns, key=lambda p: (len(p), p)):
        frontier = "uvq"[:len(pattern)]
        pred = {"b": "", "a": "", "x": "b"}
        for label, index in zip(frontier, pattern):
            pred[label] = ("ba", "bx", "bax")[index]
        yield pred, "bax" + frontier, frontier


def check_level(cases, trees, counts):
    for case, tree in zip(cases, trees, strict=True):
        if tree == "G":
            if not adaptive_check.greatest(case):
                raise ValueError("Invalid greatest-element application")
            counts[2] += 1
        elif isinstance(tree, dict):
            if set(tree) != {"advance"}:
                raise ValueError("Unknown case operation")
            counts[1] += 1
            check_level(adaptive_check.advance(case), tree["advance"], counts)
        else:
            adaptive_check.verify(case, tree)
            counts[0] += 1


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for the second replay")
    for script in ("check.py", "replay.py", "adaptive_check.py"):
        subprocess.run([sys.executable, "-I", "-S", "-B", str(VERIFY / script)],
                       cwd=VERIFY, check=True)

    # The original replay checks its own fork tree at import time.
    print("Original fork replay", flush=True)
    import adaptive_replay

    cases = list(initial_cases())
    independent = list(replay_cases())
    if len(cases) != 14 or cases != independent:
        raise ValueError("Root enumerations disagree")
    trees = json.loads((HERE / "weights.json").read_text())
    counts = [0, 0, 0]
    check_level(cases, trees, counts)
    adaptive_replay.nums[:] = [0, 0, 0]
    adaptive_replay.walk(independent, trees)
    if counts != adaptive_replay.nums or counts != [81, 11, 2]:
        raise ValueError((counts, adaptive_replay.nums))
    print("Equality branch passed both checks for 14 roots, "
          "81 quadratic certificates, 11 advances and 2 greatest-element cases.")


if __name__ == "__main__":
    main()
