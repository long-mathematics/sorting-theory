"""Read only the integer tree and reconstruct the constraints column by column."""
import json
if not __debug__:
    raise RuntimeError("This replay uses asserts. Run without -O or -OO.")
from pathlib import Path
from fractions import Fraction as Q
data=json.loads((Path(__file__).resolve().parent/'weights.json').read_text())
def setup(h,k,j,i,mode):
    unit=(Q(0),Q(1))
    angle=(Q(1,h),Q(h-1,h)) if mode!=0 else unit
    if mode==2:
        if k+j==h: angle=(Q(j,h),Q(j,h))
        if h==3 and k==j==2: angle=(Q(1,2),Q(1,2))
    return [unit,unit,angle]
def expressions(params,box,col):
    h,k,j,i,mode=params
    r,B,z,U,V,L,M,C,G=[Q(int(col==j)) for j in range(9)]
    (d,D),(e,E),(a,A)=box
    norm=r+B+U+V
    f=norm/3
    values=[B-h*z,U-L,V-M,z-r+r*(D+E),r-r*(d+e)-z]
    values.extend([f-(U+d*(r+r*e+V-M)),f-(V+e*(r+r*d+U-L)),f-(B-C+M),f-(B-G+L)])
    values.extend([B-2*(C+G),D*(U+C+A*r)-(1-A)*U,E*(V+G+(1-a)*r)-a*V,f-(U+a*(r+h*z))])
    if not mode: return values
    proper=[]
    for n,prob,angle,exit,before in [(h-k,D,A,U,C),(h-j,E,1-a,V,G)]:
        c=Q(n+1,2*h)
        values += [c*(B-h*z)+z*n/2-before,(1-angle)*(c*(B-h*z)-before)+angle*z]
        total=Q(0)
        for _ in range(n): total=(1-prob)**_+angle*total
        values.append(prob*(r*angle+before)*total-exit*(1-prob)**n)
        proper.append((before-z*n/2)/c)
    if mode==2:
        values += [f-U-a*(r+h*z)-proper[0],B-h*z-sum(proper)]
    if i is not None:
        values += [G-z,C-z/3,B-2*z-3*C,32*z-i*norm,(i+1)*norm-32*z,32*M-i*V]
    return values
def verify(case,box,cert):
    # A discarded box must lie strictly beyond the probability simplex.
    if type(cert) is int and cert == 0:
        if box[0][0]+box[1][0]<=1:
            raise ValueError("Discarded box meets the probability simplex")
        return 0
    if not isinstance(cert,list):
        raise ValueError("Invalid certificate node")
    if len(cert)==2:
        idx=max(range(3),key=lambda j:box[j][1]-box[j][0])
        lo,hi=box[idx]
        mid=(lo+hi)/2
        return sum(verify(case,box[:idx]+[sub]+box[idx+1:],c) for sub,c in zip(((lo,mid),(mid,hi)),cert))
    assert all(type(w) is int and w>=0 for w in cert)
    for col in range(9):
        X=expressions(case,box,col)
        assert len(X)==len(cert)
        assert sum(w*x for w,x in zip(cert,X))<0
    return 1
tasks=[(11,0,0,None,0)]
for size in range(5,11):
    for k in range(1,size):tasks.append((size,k,size-k,None,1))
for size in range(2,5):
    for k in range(1,size):
        for j in range(1,size):
            if k+j<size:continue
            for i in range(5) if (size,k,j)==(3,2,1) else (None,):tasks.append((size,k,j,i,2))
assert len(tasks)==len(data)==54
print(sum(verify(case,setup(*case),tree) for case,tree in zip(tasks,data)))
