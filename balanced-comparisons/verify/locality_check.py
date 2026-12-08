"""Local antichain tests for the adaptive fork tree. Standard library only.
Run with adaptive_check.py and adaptive_weights.json in this directory.
"""
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from adaptive_check import roots,advance,replay

def check(case,tree):
    p,order,C=case
    def local(T):
        if not any(set(p[j])<=set('bax') for j in T):
            raise ValueError(('no local point',case,T))
    if tree=='G':
        local(C[1:])
    elif isinstance(tree,dict):
        local(C[1:])
        for child,data in zip(advance(case),tree['advance']):
            check(child,data)
    else:
        for T in combinations(order,3):
            if all(i not in p[j] for i,j in combinations(T,2)):
                local(T)

data=json.loads(Path(__file__).with_name('adaptive_weights.json').read_text())
print('Adaptive replay',replay(data))
for case,tree in zip(roots(),data):check(case,tree)
print('PASS. All required sets contain a point with predecessors in {b,a,x}.')
