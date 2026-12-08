"""Exact certificate for a minimal element with two boundary sets of size at most two.

Run python -I -S check.py for verification. Regeneration with --generate
requires SciPy, which only suggests weights for the rational checker.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

CERT = Path(__file__).with_name("weights.json")

class Row(tuple):
    def __add__(self, other):
        return Row(a+b for a,b in zip(self, other))
    def __sub__(self, other):
        return Row(a-b for a,b in zip(self, other))
    def __mul__(self, scalar):
        return Row(a*scalar for a in self)
    __rmul__ = __mul__
    def __truediv__(self, scalar):
        return self * (F(1)/scalar)
    def __neg__(self):
        return self * (-1)

r,B,z,C,G,L,M,K,N,Ux,Uy,Uo,Vx,Vy,Vo = [
    Row(F(i == j) for i in range(15)) for j in range(15)]
U = Ux+Uy+Uo
V = Vx+Vy+Vo
X,Y,O = Ux+Vx,Uy+Vy,Uo+Vo
one = r+B+U+V
f = one/3

def cases():
    # h=2. Bit 1 records x below the T minimum, bit 2 records y below it.
    # Subdivide B/2 and the first probability of x as necessary.
    for u in range(4):
        for v in range(4):
            split = (u,v) in ((0,0),(0,2),(2,2))
            for i in (range(11,18) if split else [None]):
                refine = (u,v,i) in ((0,0,12),(0,2,12),(0,2,13))
                for l in (range(12) if refine else [None]):
                    yield 2,1,1,u,v,i,l
    for h in range(3,13):
        for k in range(1,h):
            for j in range(h-k,h):
                yield h,k,j,None,None,None,None

def root(case):
    h,k,j = case[:3]
    interval = (F(h-k,h),F(j,h))
    if k == j == h-1:
        interval = (F(1,2),F(1,2))
    return ((F(0),F(1)), (F(0),F(1)), interval)

def rows(case,box):
    """Each yielded linear form has to be nonnegative."""
    h,k,j,u,v,i,l = case
    (d,D),(e,E),(t,T) = box
    # Basic probabilities and the two comparisons with a.
    yield B-h*z
    yield z-(1-D-E)*r
    yield (1-d-e)*r-z
    yield f-U-d*(1+e)*r-d*(V-N)
    yield f-V-e*(1+d)*r-e*(U-K)
    yield f-B+C-L
    yield f-B+G-M
    yield B-2*C-2*G
    yield B+z-4*one/9
    yield f-t*(r+h*z)-X
    # Elementary inclusions between events.
    yield L+M-K-N
    yield K+N-L
    yield K+N-M
    yield U-K
    yield V-N
    yield Y+O-L
    yield X+O-M
    yield K+N+O-L-M
    # Lower bound on the probability that a comes next.
    lam = F(4,9*(h+1))
    if i is not None:
        yield B-F(i,40)*one
        yield F(i+1,40)*one-B
        lam = max(lam,F(i,80))
    yield L-lam*(Y+O)
    yield M-lam*(X+O)
    yield L+M-lam*(X+Y)-(3*lam-lam**2)*O
    yield K+N-lam*(X+Y)-(2*lam-lam**2)*O
    yield K-lam*U
    yield N-lam*V
    # Count additional comparisons by moving a earlier.
    yield f-U-d*r-(h+1)*d*z-lam*((k+1)*Ux+(j+1)*Uy+Uo)
    for a,b,c in ((Ux,Uy,Uo),(Vx,Vy,Vo)):
        yield f-b-c-lam*((j+1)*b+c)
        yield f-a-c-lam*((k+1)*a+c)
    # Contributions from the two maximal elements of S.
    lower = []
    for size,H,A,U1,V1,W in ((k,C,T,Ux,Vx,X),(j,G,1-t,Uy,Vy,Y)):
        n = h-size
        coef = F(n+1,2*h)
        g = F(n,size+1) if k+j == h else F(n,2)
        if k+j == h:
            yield H-g*z
        yield coef*(B-h*z)+g*z-H
        yield (1-A)*(coef*(B-h*z)-H)+A*z
        lower.append((H-g*z)/coef)
        total = sum(A**b for b in range(n))*(W+H+A*r)
        yield D*total-U1
        yield E*total-V1
        yield min(F(1),D+E)*total-W
    px,py = lower
    yield f-t*(r+h*z)-X-px
    yield B-h*z-px-py
    if h != 2:
        return
    # Two minimal elements x,y in S.
    for w,p,P,a,b,c in ((u,d,D,Ux,Uy,Uo),(v,e,E,Vx,Vy,Vo)):
        yield P*one-c
        if w & 1:
            yield -b
        if w & 2:
            yield -a
        if w:
            yield -c
        else:
            yield c-a
            yield c-b
            yield a-p*r/2
            yield b-p*r/2
    xp = C+X+r/2
    phi = lam
    if l is not None:
        yield xp-F(l,36)*one
        yield F(l+1,36)*one-xp
        yield Ux-F(l,36)*Uo
        yield Vx-F(l,36)*Vo
        phi = max(lam, (F(4,9)-F(i+1,40))*F(18,l+1))
    if not ((u|v) & 1):
        yield f-xp-C-(1+2*phi)*X
        yield M-phi*X-lam*(O+X)
        extra = (Uy if not u else U*0) + (Vy if not v else V*0)
        yield L-lam*(Y+O+extra)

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
    sol = linprog(np.r_[np.zeros(n),-1], A_ub=np.column_stack((R.T,np.ones(15))),
                  b_ub=np.zeros(15), A_eq=[np.r_[np.ones(n),0]],b_eq=[1],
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
