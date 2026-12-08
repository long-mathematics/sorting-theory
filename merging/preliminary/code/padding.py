"""Brute force over actual interleavings for the restricted padding example."""
from itertools import combinations
from functools import lru_cache
from math import comb

def depth(words):
    # A word encodes all ranks of A, i.e. positions of its letters.
    m=len(words[0])
    n=length-m
    masks=[sum(1<<j for j,w in enumerate(words) if w[i]-i<k)
           for i in range(m) for k in range(1,n+1)]
    @lru_cache(None)
    def d(S):
        if S.bit_count()<=1:return 0
        return 1+min(max(d(S&mask),d(S&~mask)) for mask in masks if S&mask and S&~mask)
    return d((1<<len(words))-1)

length=6
orig=list(combinations(range(length),2))
assert depth(orig)==5
print('Old depth',depth(orig))
length=8
both=[]
for tail in ['AB','BA']:
    W=set()
    for a in orig:
        prefix=''.join('A' if i in a else 'B' for i in range(6))
        for w in (prefix+tail,prefix[:-1]+tail[0]+prefix[-1]+tail[1]):
            W.add(tuple(i for i,x in enumerate(w) if x=='A'))
    print(tail,'branch size',len(W),'depth',depth(list(W)))
    assert depth(list(W))==5
    both.extend(W)
assert len(set(both))==3*comb(6,2) and depth(both)==6
print('Restricted depth',depth(both))
print('Unrestricted depth',depth(list(combinations(range(8),3))))
