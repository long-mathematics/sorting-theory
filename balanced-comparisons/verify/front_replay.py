"""Independent verifier for frontier certificates by evaluation at unit vectors
and pair sums. Reads only the JSON certificate. Does not import front_check.
"""
from pathlib import Path
from itertools import combinations as pairs, combinations_with_replacement as mon, permutations, product
from collections import defaultdict
import json
if not __debug__: raise RuntimeError("Run without -O or -OO.")

def cases():
 for k in [2,3]:
  children='xyz'[:k]
  p={'b':'','a':''}|{i:'b' for i in children}
  yield p,'ba'+children,children[1:]
  for subset in ['a','ba','bx','bax']:
   for pos in range(k+1):
    if pos==0 and 'x' in subset:continue
    yield p|{'u':subset},'ba'+children[:pos]+'u'+children[pos:],children[1:]+'u'

def score(case,tree):
 pre,order,frontier=case
 pre={i:frozenset(v) for i,v in pre.items()}
 D=frozenset(pre)
 marked=frozenset(frontier)
 choices={}
 prefixes=defaultdict(list)
 def add(w):
  I=frozenset(w)
  prefixes[I].append(w)
  choices[I]=[j for j in pre if j not in I and pre[j]<=I]
  for j in choices[I]: add(w+j)
 add('')
 active=[I for I in choices if I&marked]
 dims=len(active)
 lenE=lambda I:len(prefixes[I])
 # F(I) per-order suffix count directly from all admissible prefixes of D
 # followed by an outsider (or the end).
 suffixes={}
 for I in choices:
  suffixes[I]=[(J,sum(s.startswith(prefixes[I][0]) for s in prefixes[J])) for J in active if I<=J]
 counts={(i,j):[sum(j in s and (i not in s or s.index(j)<s.index(i)) for s in prefixes[I]) for I in active]
         for i,j in pairs(order,2) if i not in pre[j]}
 def scalar(x):
  E=dict(zip(active,x))
  F={I:sum(k*E[J] for J,k in v) for I,v in suffixes.items()}
  W={I:lenE(I)*E[I] for I in active}
  O=sum(W.values())
  lin=[]; Q=[]
  for i,j in pairs(order,2):
   if i in pre[j]:continue
   t=sum(k*z for k,z in zip(counts[i,j],x))
   left=O-3*t
   lin.append(left)
   uncertain=[I for I in active if i not in I and j not in I and pre[j]-pre[i]<=I]
   if uncertain:
    def term(ids):
     H=pre[i]|frozenset.intersection(*ids)
     return left*F[H]-3*sum(W[z] for z in ids)*F[H|{j}]
    Q.append(term(uncertain))
    if len(uncertain)>1:
     Q.extend(term([I]) for I in uncertain)
  for I,C in choices.items():
   for i,j in pairs(C,2):
    Q.append(F[I]*F[I|{i,j}]-F[I|{i}]*F[I|{j}])
   if I in E:
    for i in C:
     Q.append(E[I|{i}]*F[I]-E[I]*F[I|{i}])
  assert all(type(i)==type(w)==int and i>=0 and w>=0 for i,w in tree)
  vec=lin+x
  terms=Q+[g*v for i,g in enumerate(lin) for v in vec[i:]]
  return sum(terms[i]*w for i,w in tree)
 diag=[scalar([int(i==j) for i in range(dims)]) for j in range(dims)]
 assert max(diag)<=0 and diag[active.index(D)]<0
 for i,j in pairs(range(dims),2):
  u=scalar([int(k in (i,j)) for k in range(dims)])
  assert u-diag[i]-diag[j]<=0
 return 1

data=json.loads((Path(__file__).resolve().parent/'front_weights.json').read_text())
tasks=list(cases())
assert len(data)==len(tasks)==26
print('PASS. Independent replays',sum(score(case,weights) for case,weights in zip(tasks,data)))
