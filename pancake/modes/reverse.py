"""Reverse state propagation and a direct parity check of the forward output."""
from collections import defaultdict,Counter
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/"surplus"))
if not __debug__:
    raise RuntimeError("assertions required")
from verify import replay
def reflect(w):
    return 'A'+''.join(chr(130+len(w)-ord(x)) for x in w[:0:-1])
rows={w:(y0,h1!='-',h2!='-') for w,x0,y0,h1,h2 in map(str.split,open('rows'))}
extra=set()
for w,*path in map(str.split,open(here.parent/'surplus'/'one.txt')):
    if replay([w],map(int,path))==([1],"++"):extra.add(w)
for w,path in map(str.split,open(here/'deletions.txt')):
    if path!='-':
        assert replay([w],[ord(x)-64 for x in path])==([1],"++");extra.add(w)
for w,(_,d,_) in rows.items():
    if d:extra.add(w)
M={}
for w,x0,x1,y1 in map(str.split,open("modes")):
    y0=rows[w][0]
    M[w]=tuple(tuple(i for i,v in enumerate(pair) if v!='-') for pair in ((x0,x1),(y0,y1)))
assert set(rows)==set(M)
def desc(w):
    r=reflect(w)
    kind='D' if w in extra or r in extra else 'P' if rows[w][2] or r in rows and rows[r][2] else 'N'
    return len(w)-6,kind,M[w],M.get(r,((),()))[::-1]
types={w:desc(w) for w in M}
print(len(types),len(set(types.values())),flush=True)
# Right-to-left NFA, update all possible (phase, used) tuples by predecessor.
initial=frozenset((symbol,0) for symbol in (0,1,2))
def prev(L,kind,mode):
    x,y=mode
    answers=set()
    for j,used in L:
        if j==2:
            answers.update((a,used)for a in y)
        elif j in x:answers.add((2,used))
        if not used and (kind=='D' or (kind=='P' and j==2)):
            answers.add((j,1))
    return frozenset(answers)
from functools import lru_cache
prev=lru_cache(None)(prev)
levels=[Counter() for _ in range(12)]
levels[0][(initial,initial,12)]=1
candidates=Counter(types.values())
by_d=sorted(candidates.items())
fail=[0]*12
for d,layer in enumerate(levels):
    for (a,b,remain),freq in layer.items():
        if d>5 and not a and not b and remain>5: fail[d]+=freq
        for (k,kind,normal,mirror),weight in by_d:
            if d+k>11:break
            cut=min(12,remain+k,d if kind=='D' else 12)
            dest=prev(a,kind,normal),prev(b,kind,mirror),cut
            levels[d+k][dest]+=weight*freq
    print(d,len(layer),fail[d],flush=True)
print('overall',sum(fail))
# Separate raw-word test with no automaton.
@lru_cache(None)
def good(items):
    for turn in [0,1]:
        # turn 0 starts with X, turn 1 with Y.
        if turn and not items[0][1]:continue
        for i in range(turn,len(items),2):
            if not items[i][0] or i+1<len(items) and not set(items[i][0]).intersection(items[i+1][1]):break
        else:return True
    return False
@lru_cache(None)
def test(t):
    d=sum(v[0]for v in t)
    if d<=5:return False
    for j in (2,3):
        a=tuple(s[j] for s in t)
        if good(a):return False
        for i,v in enumerate(t):
            u=a[:i]+a[i+1:]
            if v[1]=='D':
                if d-v[0]<=5 or good(u):return False
            if v[1]=='P':
                # Positive seam means block to the right uses X.
                start=i%2
                if start and not u[0][1]:continue
                if all(u[b][0] and (b+1==len(u) or set(u[b][0]).intersection(u[b+1][1])) for b in range(start,len(u),2)):return False
    return True
seen=set()
for line in open("requests"):
    t=line.split()
    raw=tuple(w[1:]for w in t)
    assert raw not in seen
    seen.add(raw)
    detail=tuple(types[w] for w in raw)
    assert all(a[0]==b[1]for a,b in zip(t,detail))
    assert test(detail), (raw,detail)
    fail[sum(v[0]for v in detail)]-=1
print(len(seen),fail)
assert not any(fail)

# Independent count for defects 12 and 13. Each entry is the fewest
# omissions for an incoming state, truncated at three. Work from right to left.
@lru_cache(None)
def minimum(q, item):
    _, kind, direct, reflected = item

    def before(cost, masks):
        positive, zero, one = cost
        x, y = masks
        p = [3, positive+1 if kind != "N" else 3]
        p.extend(cost[i+1] for i in x)
        z = min(3, positive if 0 in y else 3, zero+1 if kind == "D" else 3)
        o = min(3, positive if 1 in y else 3, one+1 if kind == "D" else 3)
        return min(p), z, o

    return before(q[:3], direct) + before(q[3:], reflected)


for target, expected in ((12, 24), (13, 226561)):
    counts = [Counter() for _ in range(target+1)]
    counts[0][(0,)*6] = 1
    for i in range(target):
        for item, multiplicity in by_d:
            size, kind = item[:2]
            if i+size > target or (kind == "D" and size > target-12):
                continue
            for q, count in counts[i].items():
                counts[i+size][minimum(q, item)] += multiplicity*count
    failed = counts[target][(3,)*6]
    assert failed == expected
    print("reverse check", target, sum(counts[target].values()), failed)
