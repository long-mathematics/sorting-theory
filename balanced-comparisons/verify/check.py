"""Rational certificate for the two-maxima lemma. Run python check.py.
Only --generate needs scipy. The checker uses Python's standard library.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
import json

CERT = Path(__file__).with_name('weights.json')
NAMES = "r B z U V L M C G".split()

class Row(tuple):
    def __add__(self, other):
        return Row(a+b for a,b in zip(self,other))
    def __sub__(self, other):
        return Row(a-b for a,b in zip(self,other))
    def __mul__(self, scalar):
        return Row(a*scalar for a in self)
    __rmul__ = __mul__
    def __truediv__(self, scalar):
        return self * F(1,scalar)

r,B,z,U,V,L,M,C,G = [Row(F(int(i==j)) for i in range(9)) for j in range(9)]
one = r+B+U+V
f = one/3

def cases():
    # h=11 stands for every h>=11. For 5..10, j is a lower bound.
    yield (11,0,0,None)
    for h in range(5,11):
        for k in range(1,h):
            yield (h,k,h-k,None)
    for h in (2,3,4):
        for k in range(1,h):
            for j in range(h-k,h):
                if (h,k,j)==(3,2,1):
                    for i in range(5):
                        yield (h,k,j,i)
                else:
                    yield (h,k,j,None)

def root(case):
    h,k,j,i = case
    interval = (F(0),F(1))
    if k:
        interval = (F(1,h),F(h-1,h))
    if h<=4 and k+j==h:
        interval = (F(j,h),F(j,h))
    if (h,k,j)==(3,2,2):
        interval = (F(1,2),F(1,2))
    return ((F(0),F(1)),(F(0),F(1)),interval)

def rows(case,box):
    h,k,j,i = case
    (d,D),(e,E),(t,T) = box
    # All expressions below must be nonnegative.
    yield B-h*z
    yield U-L
    yield V-M
    yield z-(1-D-E)*r
    yield (1-d-e)*r-z
    yield f-U-d*(1+e)*r-d*(V-M)
    yield f-V-e*(1+d)*r-e*(U-L)
    yield f-B+C-M
    yield f-B+G-L
    yield B-2*C-2*G
    yield D*(T*r+C+U)-(1-T)*U
    yield E*((1-t)*r+G+V)-t*V
    yield f-t*(r+h*z)-U
    if not k:
        return
    def side(n,w,a,H,W):
        c = F(n+1,2*h)
        yield c*(B-h*z)+F(n,2)*z-H
        yield (1-a)*(c*(B-h*z)-H)+a*z
        poly = sum(a**l*(1-w)**(n-1-l) for l in range(n))
        yield w*poly*(a*r+H)-(1-w)**n*W
    yield from side(h-k,D,T,C,U)
    yield from side(h-j,E,1-t,G,V)
    if h<=4:
        px = (C-F(h-k,2)*z)/F(h-k+1,2*h)
        py = (G-F(h-j,2)*z)/F(h-j+1,2*h)
        yield f-t*(r+h*z)-U-px
        yield B-h*z-px-py
    if i is not None:
        yield G-z
        yield C-z/3
        yield B-2*z-3*C
        yield 32*z-i*one
        yield (i+1)*one-32*z
        yield 32*M-i*V

def bisect(box):
    dim = max(range(3),key=lambda i:box[i][1]-box[i][0])
    lo,hi = box[dim]
    mid = (lo+hi)/2
    for half in ((lo,mid),(mid,hi)):
        yield box[:dim]+(half,)+box[dim+1:]

def valid(A,weights):
    if len(weights)!=len(A) or not all(type(w)==int and w>=0 for w in weights):
        return False
    return all(sum(w*a for w,a in zip(weights,col) if w)<0 for col in zip(*A))

def propose(A):
    import numpy as np
    from scipy.optimize import linprog
    R = np.array(A,dtype=float)
    n = len(R)
    sol = linprog(np.r_[np.zeros(n),-1], A_ub=np.column_stack((R.T,np.ones(9))),
                  b_ub=np.zeros(9), A_eq=[np.r_[np.ones(n),0]],b_eq=[1],
                  bounds=[(0,None)]*n+[(None,None)])
    if sol.success and sol.fun < -1e-10:
        for scale in (10**5,10**8,10**12):
            weights = [max(0,round(float(w)*scale)) for w in sol.x[:-1]]
            if valid(A,weights):
                return weights
    return None

def generate(case,box,depth=0):
    if depth>40:
        raise ValueError((case,box))
    if box[0][0]+box[1][0]>1:
        return 0
    weights = propose(list(rows(case,box)))
    if weights is not None:
        return weights
    return [generate(case,b,depth+1) for b in bisect(box)]

def check(case,box,tree):
    if tree==0:
        if box[0][0]+box[1][0]<=1:
            raise ValueError('invalid discarded box')
        return (0,1)
    if not isinstance(tree,list):
        raise ValueError('invalid node')
    if len(tree)==2:
        left,right = [check(case,b,t) for b,t in zip(bisect(box),tree)]
        return (left[0]+right[0],left[1]+right[1])
    if not valid(list(rows(case,box)),tree):
        raise ValueError(('invalid certificate',case,box))
    return (1,0)

if __name__=='__main__':
    tasks = list(cases())
    if sys.argv[1:]==['--generate']:
        trees=[]
        for case in tasks:
            tree=generate(case,root(case))
            trees.append(tree)
            print(case,check(case,root(case),tree),flush=True)
        CERT.write_text(json.dumps(trees,separators=(',',':')))
    data = json.loads(CERT.read_text())
    if len(data)!=len(tasks):
        raise ValueError('wrong number of cases')
    counts = [check(c,root(c),tree) for c,tree in zip(tasks,data)]
    print('PASS:',len(tasks),'cases,',sum(a for a,b in counts),'exact negative combinations,',
          sum(b for a,b in counts),'boxes with d+e>1')
