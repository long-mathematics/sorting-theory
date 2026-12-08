"""Optional generator using NumPy and SciPy. The checker uses integers only."""
from rectangle_check import FORK, reveal, SPECIAL, alternate, roots, advance, greatest, system, verify, replay
from pathlib import Path
import json
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import numpy as np
import math
def generate(case):
    basis,lin,quad,m=system(case)
    n=len(basis)
    mat=np.array(lin+basis,dtype=np.int64)
    a,b=np.triu_indices(len(mat))
    keep=a<len(lin)
    a=a[keep][:,None]; b=b[keep][:,None]
    i,j=np.triu_indices(n)
    A=np.vstack((quad,mat[a,i]*mat[b,j]+(i!=j)*mat[a,j]*mat[b,i]))
    sc=np.maximum(1,np.abs(A).max(axis=1))
    R=csr_matrix(A/sc[:,None])
    target=np.flatnonzero((i==m)&(j==m)).item()
    rhs=np.zeros(len(i))
    rhs[target]=-10**5
    sol=linprog(np.ones(len(A)),A_ub=R.T,b_ub=rhs,bounds=(0,None),options={'dual_feasibility_tolerance':1e-8,'primal_feasibility_tolerance':1e-8})
    if not sol.success:return None
    pos=np.flatnonzero(sol.x>1.e-10)
    x=sol.x[pos]/sc[pos]/10**5
    for mult in (10**3,10**6,10**9,10**12):
        cert=[(int(k),round(float(w)*mult)) for k,w in zip(pos,x)]
        try:
            verify(case,cert)
            return cert
        except ValueError:pass
    return exact(case,A,pos,x,target)
def exact(case,A,pos,x,target):
    from fractions import Fraction as F
    from scipy.linalg import qr
    H=A[pos].T
    val=H@x
    tight=np.flatnonzero((abs(val)<1.e-10)|(np.arange(len(val))==target))
    def pack(sol):
        den=math.lcm(*(w.denominator for w in sol))
        cert=[(int(k),int(w*den)) for k,w in zip(pos,sol)]
        verify(case,cert)
        return cert
    for d in [10000,10**6]:
        try:return pack([F(float(w)).limit_denominator(d) for w in x])
        except ValueError:pass
    n=len(pos)
    idx=qr(H[tight].T,pivoting=True,mode='economic')[2][:n]
    B=[H[i].tolist()+[-int(i==target)] for i in tight[idx]]
    den=1
    for j in range(n):
        k=next(k for k in range(j,n) if B[k][j])
        B[j],B[k]=B[k],B[j]
        r=B[j]
        for h in range(j+1,n):
            z=B[h];a=z[j]
            for i in range(j+1,n+1):z[i]=(r[j]*z[i]-a*r[i])//den
        den=r[j]
    sol=[F(0)]*n
    for j in range(n-1,-1,-1):
        sol[j]=(F(B[j][-1])-sum(u*v for u,v in zip(B[j][j+1:n],sol[j+1:])))/B[j][j]
    return pack(sol)
def node(case):
    if case==FORK:
        return {'reveal':[node(c) for c in reveal(case)]}
    if case==SPECIAL:
        return {'alternate':[node(c) for c in alternate(case)]}
    if greatest(case):
        print('G',case,flush=True);return 'G'
    cert=generate(case)
    if cert is not None:
        print('OK',case,len(cert),flush=True);return cert
    print('OPEN',case,flush=True)
    if len(case[0])>10:raise ValueError('bound exceeded')
    return {'advance':[node(c) for c in advance(case)]}
if __name__=='__main__':
    data=[node(c) for c in roots()]
    print(replay(data))
    Path('rectangle_candidate.json').write_text(json.dumps(data,separators=(',',':')))
