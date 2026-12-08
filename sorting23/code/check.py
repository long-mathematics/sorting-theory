"""Audit all 2,046 proper first batches after the ten-pair opening.
Uses only the Python standard library. Run the supplied shell script to
regenerate the computational evidence, or invoke this file for a quick audit.
"""
from collections import Counter
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path
import json
import sys

E = Path(__file__).resolve().parent.parent / 'evidence'
S = tuple(range(3, 12)) + (12,) * 3
CAP = 2**43
assert __debug__, 'Assertions are essential for this check.'

def volume(s):
    return prod(x+i for i,x in enumerate(s))

def rounded(s):
    return 1 << (volume(s)-1).bit_length()

@cache
def distribution(s, chosen):
    """Multiplicity of each deadline vector after finishing chosen items."""
    if not chosen:
        return Counter([s])
    x = chosen[0]
    i = s.index(x)
    rest = s[:i] + s[i+1:]
    out = Counter()
    for gap in range(x):
        def adjust(seq):
            return tuple(y+(gap < y) for y in seq)
        out.update(distribution(adjust(rest), adjust(chosen[1:])))
    return out

witnesses = {tuple(q):list(map(tuple,lst)) for q,lst in json.loads((E/'witnesses.json').read_text())}
extra = {(4,):'41 pairs 10 1 12 10', (3,4):'39 pairs 10 3'}
# The two largest residuals also have separate logs from primary.cpp.
todo = sorted(set(t for q,lst in witnesses.items() if q not in extra for t in lst))
lines = ''.join(' '.join(map(str,(len(t),)+t))+'\n' for t in todo)
if len(sys.argv)>1 and sys.argv[1]=='--inputs':
    print(lines,end='')
    sys.exit()
assert lines == (E/'small.in').read_text()
rows = (E/'small.out').read_text().splitlines()
assert len(rows)==len(todo)
checked=set()
for t,row in zip(todo,rows):
    flag,e,r,states = row.split()
    assert flag=='REFUTED' and int(e)==volume(t) and 2**int(r)==rounded(t)
    checked.add(t)
for q,filename in extra.items():
    t, = witnesses[q]
    if q==(4,):
        assert t==(4,6,7,8,9,10,11,12,13,13,13)
    else:
        assert t==(7,8,9,10,11,12,13,14,14,14)
    logname = "ins12" if q==(4,) else "r10 3 39"
    log = (E/logname).read_text()
    assert "e="+str(volume(t))+" " in log and log.strip().endswith("NO")
    text = (E/filename).read_text()
    assert 'REFUTED' in text and f'orders {volume(t)}, comparisons left {int(filename[:2])},' in text
    assert rounded(t)==2**int(filename[:2])
    checked.add(t)
assert volume(S)==6957151150950
counts=Counter()
survive=Counter()
used=set()
for size in range(1,12):
    for q in sorted(set(combinations(S,size))):
        d=distribution(S,q)
        assert sum(volume(t)*m for t,m in d.items())==volume(S)
        baseline=sum(rounded(t)*m for t,m in d.items())
        if baseline>CAP:
            counts['counting']+=1
            continue
        survive[size]+=1
        if size==11:
            left=list(S)
            for x in q:left.remove(x)
            j=left[0]-1
            assert j in (4,5)
            text=(E/f'weight{j}.log').read_text()
            assert f'orders {baseline}, comparisons left 43,' in text
            assert f'omitted b_{j}, REFUTED' in text
            counts['weighted']+=1
            continue
        used.add(q)
        w=witnesses[q]
        assert len(w)==len(set(w)) and all(t in checked and t in d for t in w)
        assert baseline+sum(rounded(t)*d[t] for t in w)>CAP
        counts['residual']+=1
assert used==set(witnesses)
assert counts==dict(counting=1964,residual=80,weighted=2)
print('After the first count, by batch size:',dict(survive))
print('Excluded:',dict(counts),'total',sum(counts.values()))
