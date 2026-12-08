"""Independent checks on actual extension words. No optimization packages required.
These examples are sanity checks. The proof uses check.py, not this sampling."""
from itertools import combinations
from collections import Counter
from random import Random
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import rows, cases
rng=Random(948731)
def orders(P):
    def build(prefix,R):
        if not R:
            yield prefix
        for x in R:
            if not (P[x]&R):
                yield from build(prefix+(x,),R-{x})
    return list(build((),set(P)))

def test(P,S,T,x,y,u,v):
    a=-1
    h=len(S)
    full=orders(P)
    N=len(full)
    c=Counter()
    for word in full:
        p=word.index
        m=max(p(x),p(y))
        c['xy']+=p(x)<p(y)
        c['ax']+=p(a)<p(x)
        c['ay']+=p(a)<p(y)
        c['ua']+=u is not None and p(u)<p(a)
        c['va']+=v is not None and p(v)<p(a)
        if set(word[:h])==S:
            c['r']+=1
            c['z']+=word[h]==a
            c['ru']+=word[h]==u
            c['rv']+=word[h]==v
        elif u is not None and p(u)<min(m,p(a)):
            c['U']+=1
            c['L']+=p(a)<m
        elif v is not None and p(v)<min(m,p(a)):
            c['V']+=1
            c['M']+=p(a)<m
        else:
            assert p(a)<m and not T.intersection(word[:p(a)])
            c['B']+=1
            c['C']+=p(x)<p(a)
            c['G']+=p(y)<p(a)
    assert c['r']+c['U']+c['V']+c['B']==N
    assert c['B']-c['C']+c['M']==c['ax'] and c['B']-c['G']+c['L']==c['ay']
    O=orders({i:P[i] for i in S})
    t=F(sum(w[-1]==y for w in O),len(O))
    d,e=F(c['ru'],c['r']),F(c['rv'],c['r'])
    k,j=len(P[x])+1,len(P[y])+1
    i=None
    if (h,k,j)==(3,2,1):
        i=(32*c['z'])//N
    case=(h,k,j,i)
    vector=[c[q] for q in 'rBzUVLMCG']
    val=[sum(s*w for s,w in zip(row,vector)) for row in rows(case,((d,d),(e,e),(t,t)))]
    # Allow observed probabilities in place of the counterexample upper bounds.
    for ix,key in [(5,'ua'),(6,'va'),(7,'ax'),(8,'ay'),(12,'xy')]+([(19,'xy')] if h<=4 else []):
        val[ix]+=c[key]-F(N,3)
    assert min(val)>=0,(P,S,case,val)
    return N

def main():
    tests=words=0
    kinds=Counter()
    for _ in range(1800):
        n=rng.randrange(2,8)
        Q=set(range(n))
        P={}
        last=[set(),set()]
        for i in range(n):
            arm=rng.randrange(2)
            s=last[arm].copy()
            if last[1-arm] and rng.random()<.45:
                b=rng.choice(sorted(last[1-arm]))
                s |= P[b]|{b}
            P[i]=s
            last[arm]=s|{i}
        pairs=[(x,y) for x,y in combinations(range(n),2) if x not in P[y]]
        if not pairs: continue
        x,y=rng.choice(pairs)
        if rng.randrange(2): x,y=y,x
        S=P[x]|P[y]|{x,y}
        T=Q-S
        mins=[i for i in T if P[i]<=S]
        u=v=None
        for i in mins:
            if x in P[i] and (y not in P[i] or not any(x in P[g] and y not in P[g] for g in mins)) and u is None: u=i
            else: v=i
        assert {g for g in (u,v) if g is not None}==set(mins)
        assert (u is None or x in P[u]) and (v is None or y in P[v])
        P[-1]=set()
        for j in range(rng.randrange(3)):
            H={-1} if not j else P[n]|{n}
            for i in sorted(Q):
                if rng.random()<.23: H=H|P[i]|{i}
            P[n+j]=H
        words+=test(P,S,T,x,y,u,v)
        kinds[len(mins)]+=1
        tests+=1
    print('PASS:',tests,'marked examples,',words,'extension words. Cases by number of minima of T:',dict(kinds))
if __name__=='__main__': main()
