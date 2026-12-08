"""Independent verifier for fork certificates by evaluation at unit vectors
and pair sums. Reads only the JSON certificate. Does not import fork_check.
"""
from pathlib import Path
from itertools import combinations as pairs, combinations_with_replacement as mon, permutations, product
from collections import defaultdict
import json
if not __debug__: raise RuntimeError("Run without -O or -OO.")

def cases():
 yield {'b':'','a':'','x':'b','y':'b'}, 'baxy', 'axy'

def merge(a,b):
 if not a or not b:
  yield a+b
  return
 for t in merge(a[1:],b):yield a[0]+t
 for t in merge(a,b[1:]):yield b[0]+t

def limited(p,names):
 return min(map(lambda k:len(p[k]),names))<=2

def reveal(p,order,front):
 assert p==dict(b='',a='',x='b',y='b',w='bax',t='bax') and order=='baxywt' and front=='ywt'
 yield p,order,'wt?'
 for d in ('by','bay'):
  for seq in ('zwt','wzt','wtz'):
   yield p|{'z':d},'baxy'+seq,seq

def other(p,order,front):
 assert p==dict(b='',a='',x='b',y='b',w='bax',t='bax',z='bay') and order=='baxywtz' and front=='wtz'
 yield p,order,'tz!'
 for tail in ['jtz','tjz','tzj']: yield p|{'j':'baxw'},'baxyw'+tail,'tzj!'

def children(p,order,front):
 assert limited(p,front[1:])
 assert len(front) in (2,3) and order.endswith(front)
 released=front[0]
 rest=front[1:]
 old=order[:-len(front)]
 pool=''.join(c for c in 'wtzjklmnpqrs' if c not in p)
 assert len(pool)>=3-len(rest)
 priors=[]
 for k in range(2**len(old)):
  prior=''.join(j for i,j in enumerate(old) if k>>(len(old)-1-i)&1)+released
  if all(set(p[j])<=set(prior) for j in prior):priors.append(prior)
 for m in range(4-len(rest)):
  new=pool[:m]
  for predecessors in product(priors,repeat=m):
   q=p|dict(zip(new,predecessors))
   for tail in merge(rest,new):
    yield q,old+released+tail,tail

def greatest(p,order,front):
 assert len(front)==3 and order.endswith(front) and limited(p,front[1:])
 old=order[:-3]
 assert set(p[front[0]])==set(old)
 for s in front[1:]:
  assert any(set(p[s])<=set(p[i]) for i in old)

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
 impossible=[J for J,C in choices.items() if len(C)>=3 and limited(pre,C)]
 active=[I for I in choices if (I&marked or (('?' in frontier or (pre.get('w')==pre.get('t')==frozenset('bax') and pre.get('z')==frozenset('bay'))) and set('bxy')<=I) or ('!' in frontier and set('baxyw')<=I))
         and not any(I<=J for J in impossible)]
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
  if '!' in frontier:
   for I,J in pairs(choices,2):
    if I<=J or J<=I:continue
    K,H=I|J,I&J
    Q.append(F[H]*F[K]-F[I]*F[J])
    terms=[F[B]*E[A] for A,B in ((I,J),(J,I)) if A in E]
    if len(terms)>1 and H not in E: terms=[sum(terms)]
    for term in terms:Q.append(E[K]*F[H]-term)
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
def walk(tasks,certs):
 assert len(tasks)==len(certs)
 for case,sub in zip(tasks,certs):
  if sub=='G':
   greatest(*case)
   nums[2]+=1
  elif type(sub) is dict and set(sub)=={'reveal'}:
   nums[4]+=1
   walk(list(reveal(*case)),sub['reveal'])
  elif type(sub) is dict and set(sub)=={'alternate'}:
   nums[3]+=1
   walk(list(other(*case)),sub['alternate'])
  elif type(sub) is dict:
   assert set(sub)=={'advance'}
   nums[1]+=1
   walk(list(children(*case)),sub['advance'])
  else:
   nums[0]+=score(case,sub)

nums=[0,0,0,0,0]
data=json.loads((Path(__file__).resolve().parent/'rectangle_weights.json').read_text())
walk(list(cases()),data)
print(nums)
