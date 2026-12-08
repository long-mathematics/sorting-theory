"""Exact replay for the restricted-antichain fork lemma. Standard library only.
Run python -I -S rectangle_check.py beside rectangle_weights.json.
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

SPECIAL=({'b':'','a':'','x':'b','y':'b','w':'bax','t':'bax','z':'bay'},
         'baxywtz','wtz')

def alternate(case):
    if case!=SPECIAL:raise ValueError('wrong special case')
    p,o,C=case
    yield p,o,'tz!'
    for i in range(5,8):
        yield {**p,'j':'baxw'},o[:i]+'j'+o[i:],'tzj!'


def limited(p,T):
    return any(len(p[j])<=2 for j in T)

FORK=({'b':'','a':'','x':'b','y':'b','w':'bax','t':'bax'},'baxywt','ywt')

def reveal(case):
    if case!=FORK:raise ValueError('invalid reveal')
    p,o,C=case
    yield p,o,'wt?'
    for ds in ('by','bay'):
        for i in range(4,7):
            yield {**p,'z':ds},o[:i]+'z'+o[i:],(o[:i]+'z'+o[i:])[4:]


def roots():
    yield {'b':'','a':'','x':'b','y':'b'},'baxy','axy'

def advance(case):
    p,order,C=case
    if len(C) not in (2,3) or order[-len(C):]!=C:
        raise ValueError('unexpected frontier')
    g=C[0]
    L=order[:-len(C)]
    H=L+g
    retained=C[1:]
    if not limited(p,retained):raise ValueError("need more choices")
    unused=''.join(j for j in 'wtzjklmnpqrs' if j not in p)
    if len(unused)<3-len(retained):raise ValueError("not enough labels")
    options=[]
    for bits in product((0,1),repeat=len(L)):
        A=''.join(j for j,b in zip(L,bits) if b)+g
        if all(set(p[j])<=set(A) for j in A):options.append(A)
    for count in range(4-len(retained)):
        new=unused[:count]
        for choices in product(options,repeat=count):
            Q={**p,**dict(zip(new,choices))}
            # Test all ways of interleaving the two lists in their orders.
            for seq in permutations(retained+new):
                c=''.join(seq)
                if ''.join(j for j in c if j in retained)!=retained:continue
                if ''.join(j for j in c if j in new)!=new:continue
                yield Q,H+c,c

def greatest(case):
    p,order,C=case
    if set('!?')&set(C) or len(C)!=3 or order[-3:]!=C:return False
    L=order[:-3]
    g=C[0]
    return (set(p[g])==set(L) and limited(p,C[1:]) and
            all(any(set(p[s])<=set(p[r]) for r in L) for s in C[1:]))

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
    # If three marked choices including a restricted set are available, no exterior point
    # could have been available at any I contained in J.
    blocked=[J for J in choices if len(choices[J])>=3 and limited(pred,choices[J])]
    early=('?' in exits or (pred.get('w')==pred.get('t')==frozenset('bax')
                              and pred.get('z')==frozenset('bay')))
    special='!' in exits
    active=[I for I in choices if (I&exits or (special and set('baxyw')<=I) or (early and set('bxy')<=I))
            and not any(I<=J for J in blocked)]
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
    if special:
        for I,J in combinations(choices,2):
            if I<=J or J<=I: continue
            K=I|J; H=I&J
            quad.append(q(F[K],F[H])-q(F[I],F[J]))
            if I in E or J in E:
                r=q(E[K],F[H])
                if I in E and J in E and H not in E:
                    quad.append(r-q(E[I],F[J])-q(E[J],F[I]))
                else:
                    if I in E:quad.append(r-q(E[I],F[J]))
                    if J in E:quad.append(r-q(E[J],F[I]))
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
    counts=[0,0,0,0,0]
    def node(case,tree):
        if tree=='G':
            if not greatest(case):raise ValueError('invalid use of greatest lemma')
            counts[2]+=1
        elif isinstance(tree,dict) and set(tree)=={'reveal'}:
            counts[4]+=1
            level(list(reveal(case)),tree['reveal'])
        elif isinstance(tree,dict) and set(tree)=={'alternate'}:
            counts[3]+=1
            level(list(alternate(case)),tree['alternate'])
        elif isinstance(tree,dict) and set(tree)=={'advance'}:
            if set('!?')&set(case[2]):raise ValueError('special cases must be leaves')
            counts[1]+=1
            level(list(advance(case)),tree['advance'])
        else:
            verify(case,tree)
            counts[0]+=1
    def level(cases,items):
        if len(cases)!=len(items):raise ValueError('missing case')
        for case,tree in zip(cases,items):node(case,tree)
    level(list(roots()),weights)
    return counts

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('rectangle_weights.json').read_text())
    print('PASS. Certificates, expansions, greatest-element cases, special steps, reveals',replay(data))
