"""Audit both adaptive trees with Python 3.11+ and the standard library.

Run python3 -I -S -B /path/to/audit/coverage.py from any directory.
The frontier enumeration below uses no checker code. For the coefficient
tests we reuse the checkers' row constructors, so this supplements the
separate replays. All negative tests modify data in memory only.
"""

from collections import Counter
import importlib.util
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WIDTH = BASE / "verify"
GOLD = BASE / "related" / "gold"
FORK = (1, (0, 0, 1, 1))  # fixed b, then a, x, y
LONG = ((0, (0, 0, 0)), (1, (0, 1, 1, 0)))  # bxa and bxya


def load_checker(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    return checker


def canonical(case):
    """Replace labels by their positions in the marked majority order."""
    pred, order, front = case
    if not front or not order.endswith(front) or len(order) != len(pred):
        raise ValueError("Invalid frontier or order", case)
    index = {letter: i for i, letter in enumerate(order)}
    if index.keys() != pred.keys():
        raise ValueError("Inconsistent labels", case)
    fixed = len(order) - len(front)
    masks = []
    for i, letter in enumerate(order):
        parents = set(pred[letter])
        if len(parents) != len(pred[letter]) or any(
            index[j] >= min(i, fixed) or not set(pred[j]) <= parents for j in parents
        ):
            raise ValueError("Invalid strict predecessor set", case)
        masks.append(sum(1 << index[j] for j in parents))
    return fixed, tuple(masks)


def children(state):
    """Fill each next frontier slot with a retained point or a new ideal."""
    fixed, masks = state
    if len(masks) - fixed not in (2, 3):
        raise ValueError("Cannot advance this state", state)
    cut = fixed + 1
    ideals = [0]
    for i, required in enumerate(masks[:cut]):
        ideals += [m | (1 << i) for m in ideals if not required & ~m]
    # A new point must require the point just moved to the fixed prefix.
    options = [None] + [m for m in ideals if m & (1 << fixed)]
    for size in range(1, 4):
        for slots in product(options, repeat=size):
            if slots.count(None) != len(masks) - cut:
                continue
            retained = iter(masks[cut:])
            tail = tuple(next(retained) if m is None else m for m in slots)
            yield cut, masks[:cut] + tail


def compare(actual, expected, context):
    observed = Counter(map(canonical, actual))
    wanted = Counter(expected)
    if observed != wanted or any(n != 1 for n in wanted.values()):
        raise ValueError("Missing, extra or duplicate states", context, wanted, observed)


def long_starts(start):
    # In the prescribed starts, no newly introduced point may precede
    # the final original minimum. Retained masks never use a new pivot bit.
    _, prefix = start
    for first in children(start):
        if first[1][: len(prefix)] == prefix:
            for second in children(first):
                if second[1][: len(prefix)] == prefix:
                    yield second


def classify(checker, case, proof, *, gold, hitting=True):
    """Collect all coefficients, distinguishing the two Gold witnesses."""
    if gold:
        basis, linear, quad, full = checker.system(case, hitting)
    else:
        basis, linear, quad, full = checker.system(case)
    n = len(basis)
    # Gold uses only R_i E_j products. The width proof also uses R_i R_j.
    if not gold:
        rows = linear + basis
        pairs = [
            (i, j) for i in range(len(linear)) for j in range(i, len(rows))
        ]
    columns = list(combinations_with_replacement(range(n), 2))
    total = [0] * len(columns)
    strict = False
    for index, weight in proof:
        if type(index) is not int or type(weight) is not int or min(index, weight) < 0:
            raise ValueError("Invalid row or weight", case)
        if index < len(quad):
            row = quad[index]
        else:
            if gold:
                i, j = divmod(index - len(quad), n)
                left, right = linear[i], basis[j]
                if weight and j == full:
                    strict = True
            else:
                i, j = pairs[index - len(quad)]
                left, right = rows[i], rows[j]
            row = [
                left[a] * right[b] + (left[b] * right[a] if a != b else 0)
                for a, b in columns
            ]
        for i, (old, coefficient) in enumerate(zip(total, row, strict=True)):
            total[i] = old + weight * coefficient
    negative = total[columns.index((full, full))] < 0
    if max(total) > 0 or not (strict or negative):
        raise ValueError("Invalid coefficient signs or missing strictness", case)
    if strict:
        return "both" if negative else "strict product only"
    return "negative diagonal only"


def rejection_tests(checker, root, tree):
    """Check the actual failure reason, not just whether an exception arose."""
    if not tree["advance"]:
        raise ValueError("Expected children at fork root")
    shortened = {"advance": tree["advance"][:-1]}
    for mutation, reason in [
        ([], "failed polynomial certificate"),
        (shortened, "missing case"),
    ]:
        try:
            checker.replay([mutation])
        except ValueError as exc:
            detail = exc.args[0]
            if reason == "missing case" and detail == reason:
                continue
            if isinstance(detail, tuple) and detail[:2] == (reason, root) and not any(detail[2]):
                continue
            raise
        raise ValueError("Checker accepted mutation", reason)


def audit_fork(checker, path, *, gold):
    (root,) = checker.roots()
    (tree,) = json.loads(path.read_text(encoding="utf-8"))
    if canonical(root) != FORK:
        raise ValueError("Unexpected initial state", root)
    rejection_tests(checker, root, tree)
    stats, witnesses = Counter(), Counter()

    def walk(case, node):
        state = canonical(case)
        if isinstance(node, dict) and set(node) == {"advance"}:
            stats["advance"] += 1
            actual = list(checker.advance(case))
            compare(actual, children(state), state)
            for child, subtree in zip(actual, node["advance"], strict=True):
                walk(child, subtree)
        elif isinstance(node, list):
            stats["polynomial"] += 1
            witnesses[classify(checker, case, node, gold=gold)] += 1
        elif node in (("Y", "W", "Z") if gold else ("G",)):
            # The primary checkers and replays justify these special leaves.
            stats[node] += 1
        else:
            raise ValueError("Unexpected tree node", node)

    walk(root, tree)
    label = "Gold fork" if gold else "Width-three fork"
    print(label, dict(stats), dict(witnesses), flush=True)
    print(label, "rejected empty proof and missing child", flush=True)


def audit_long_starts(checker):
    cases = list(checker.extra_roots())
    expected = [list(long_starts(start)) for start in LONG]
    compare(cases, expected[0] + expected[1], "Gold longer starts")
    data = json.loads((GOLD / "gold_weights.json").read_text(encoding="utf-8"))
    witnesses = Counter(
        classify(checker, case, proof, gold=True, hitting=False)
        for case, proof in zip(cases, data, strict=True)
    )
    print("Gold longer starts", [len(group) for group in expected], dict(witnesses))


def main():
    width = load_checker(WIDTH / "adaptive_check.py")
    gold = load_checker(GOLD / "check.py")
    audit_fork(width, WIDTH / "adaptive_weights.json", gold=False)
    audit_fork(gold, GOLD / "fork_weights.json", gold=True)
    audit_long_starts(gold)
    print("PASS")


if __name__ == "__main__":
    main()
