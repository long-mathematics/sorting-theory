"""Exact replay for the frontier lemma. Standard library only.
Run python -I -S front_check.py beside front_weights.json.
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
from functools import lru_cache
import json

class Vec(tuple):
    def __add__(self, other):
        if len(self)!=len(other):
            raise ValueError("dimension mismatch")
        return Vec(a+b for a,b in zip(self,other))
    def __sub__(self, other):
        if len(self)!=len(other):
            raise ValueError("dimension mismatch")
        return Vec(a-b for a,b in zip(self,other))
    def __mul__(self,t):
        return Vec(t*a for a in self)
    __rmul__=__mul__

def quadratic(A,B):
    # coefficients x_i x_j in lexicographic order, i<=j
    return Vec(A[i]*B[j]+(A[j]*B[i] if i!=j else 0)
               for i,j in combinations_with_replacement(range(len(A)),2))

def roots():
    for rest in ('y','yz'):
        for du in (None,'a','ba','bx','bax'):
            p={'b':'','a':'','x':'b',**{j:'b' for j in rest}}
            if du is None:
                yield p,'bax'+rest,rest
                continue
            p['u']=du
            others='x'+rest
            for i in range(int('x' in du),len(others)+1):
                yield p,'ba'+others[:i]+'u'+others[i:],rest+'u'

def system(case):
    pred,order,frontier=case
    pred={i:frozenset(s) for i,s in pred.items()}
    exits=frozenset(frontier)
    choices={}
    def visit(I):
        if I in choices: return
        choices[I]=[j for j in pred if j not in I and pred[j]<=I]
        for j in choices[I]: visit(I|{j})
    visit(frozenset())
    @lru_cache(None)
    def e(I):
        if not I: return 1
        return sum(e(I-{i}) for i in I if all(i not in pred[j] for j in I))
    # E_I counts extensions per fixed order of I whose next element is outside D.
    active=[I for I in choices if I&exits]
    n=len(active)
    basis=[Vec(int(i==j) for j in range(n)) for i in range(n)]
    zero=Vec([0]*n)
    E=dict(zip(active,basis))
    F={}
    for I in sorted(choices,key=len,reverse=True):
        F[I]=sum((F[I|{j}] for j in choices[I]),E.get(I,zero))
    one=F[frozenset()]
    lin=[];quad=[]
    q=quadratic
    # Each majority comparison, its direct tally, and unseen minority events.
    for s,t in combinations(order,2):
        if s in pred[t]: continue
        tally=sum((e(I)*F[I|{t}] for I in choices if t in choices[I] and s not in I),zero)
        row=one-3*tally
        lin.append(row)
        miss=[I for I in E if t not in I and s not in I and pred[t]<=I|pred[s]]
        if miss:
            H=frozenset.intersection(*miss)|pred[s]
            mass=sum((e(I)*E[I] for I in miss),zero)
            quad.append(q(row,F[H])-3*q(mass,F[H|{t}]))
            if len(miss)>1:
                for I in miss:
                    H=I|pred[s]
                    quad.append(q(row,F[H])-3*e(I)*q(E[I],F[H|{t}]))
    # Fishburn for marked choices or the aggregate of unmarked choices.
    for I in choices:
        for j,k in combinations(choices[I],2):
            quad.append(q(F[I],F[I|{j,k}])-q(F[I|{j}],F[I|{k}]))
        if I in E:
            for j in choices[I]:
                quad.append(q(F[I],E[I|{j}])-q(F[I|{j}],E[I]))
    return basis,lin,quad,active.index(frozenset(pred))

def verify(case,part):
    basis,lin,quad,m=system(case)
    n=len(basis)
    rows=lin+basis
    indices=[(i,j) for i,j in combinations_with_replacement(range(len(rows)),2)
             if i<len(lin)]
    total=Vec([0]*(n*(n+1)//2))
    for idx,wgt in part:
        if type(idx)!=int or idx<0 or type(wgt)!=int or wgt<0:
            raise ValueError("bad row reference or multiplier")
        if idx<len(quad):
            V=quad[idx]
        else:
            i,j=indices[idx-len(quad)]
            V=quadratic(rows[i],rows[j])
        total=total+wgt*V
    col=list(combinations_with_replacement(range(n),2)).index((m,m))
    if max(total)>0 or total[col]>=0:
        raise ValueError(("failed polynomial certificate",case,total))

def replay(weights):
    tasks=list(roots())
    if len(weights)!=len(tasks):raise ValueError("wrong case count")
    for case,cert in zip(tasks,weights):verify(case,cert)
    return len(tasks)

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('front_weights.json').read_text())
    print('PASS. Certificates',replay(data))
