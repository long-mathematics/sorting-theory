"""Recover perturbation margins from the published width-three proof trees."""
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from itertools import combinations_with_replacement

BASE = Path(__file__).resolve().parents[2]


def module(name, path):
    spec = spec_from_file_location(name, path)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read(path):
    return json.loads((BASE / path).read_text())


def linear_margins(engine, case, box, tree):
    if len(tree) == 2:
        for child_box, child in zip(engine.bisect(box), tree, strict=True):
            yield from linear_margins(engine, case, child_box, child)
        return
    rows = list(engine.rows(case, box))
    assert len(rows) == len(tree) and all(type(w) is int and w >= 0 for w in tree)
    nonzero = [(w, row) for w, row in zip(tree, rows, strict=True) if w]
    coefficients = [sum(w * row[j] for w, row in nonzero) for j in range(9)]
    assert sum(tree) > 0 and max(coefficients) < 0
    yield -max(coefficients) / sum(tree)


def polynomial_sizes(engine, cases, trees):
    for case, tree in zip(cases, trees, strict=True):
        if tree == 'G':
            assert engine.greatest(case)
            yield len(case[0]), None
        elif isinstance(tree, dict):
            assert set(tree) == {'advance'}
            yield from polynomial_sizes(engine, engine.advance(case), tree['advance'])
        else:
            basis, linear, quadratic, full = engine.system(case)
            pairs = list(combinations_with_replacement(range(len(basis)), 2))
            diagonal_index = pairs.index((full, full))
            factors = linear + basis
            product_indices = [(i, j) for i, j in
                               combinations_with_replacement(range(len(factors)), 2)
                               if i < len(linear)]
            coefficients = [0] * len(pairs)
            for index, weight in tree:
                assert type(index) is int and index >= 0
                assert type(weight) is int and weight >= 0
                if index < len(quadratic):
                    row = quadratic[index]
                else:
                    i, j = product_indices[index - len(quadratic)]
                    row = engine.quadratic(factors[i], factors[j])
                for k, entry in enumerate(row):
                    coefficients[k] += weight * entry
            assert max(coefficients) <= 0 and coefficients[diagonal_index] < 0
            weight_sum = sum(w for _, w in tree)
            yield len(case[0]), Fraction(-coefficients[diagonal_index], weight_sum)



def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    linear = module('linear', BASE / 'verify/check.py')
    fork = module('fork', BASE / 'verify/adaptive_check.py')
    equality = module('equality', BASE / 'equality/check.py')
    margins = [m for case, tree in zip(linear.cases(), read('verify/weights.json'), strict=True)
               for m in linear_margins(linear, case, linear.root(case), tree)]
    print(f'Linear leaves {len(margins)}, minimum normalized margin {min(margins)}')
    assert len(margins) == 6309
    assert min(margins) == Fraction(1,7200072)
    all_sizes = []
    for label, roots, path in [('ordinary', fork.roots(), 'verify/adaptive_weights.json'),
                               ('equality', equality.initial_cases(), 'equality/weights.json')]:
        sizes = list(polynomial_sizes(fork, roots, read(path)))
        all_sizes.extend(sizes)
        ratios = [r for _, r in sizes if r is not None]
        print(label, 'quadratic leaves', len(ratios), 'greatest leaves', len(sizes)-len(ratios),
              'max marked size', max(k for k, _ in sizes), 'min diagonal margin', min(ratios))
    assert max(k for k, _ in all_sizes) == 10
    assert min(r for _, r in all_sizes if r is not None) > Fraction(1,6)
    print('Max marked size', max(k for k, _ in all_sizes), 'min diagonal margin',
          min(r for _, r in all_sizes if r is not None))



if __name__ == '__main__':
    main()
