"""Independent finite checks for the structural proof. Requires Python 3.10+."""
from itertools import combinations_with_replacement as words
from functools import lru_cache

def depth(rows, n):
    # Each row gives the number of B items before each successive A.
    rows=tuple(rows)
    assert len(rows)==len(set(rows))
    queries={sum(1<<i for i,row in enumerate(rows) if row[a]<j)
             for a in range(len(rows[0])) for j in range(1,n+1)}
    @lru_cache(None)
    def feasible(S,h):
        count=S.bit_count()
        if count<2:return True
        if count>2**h:return False
        for mask in queries:
            x=mask&S
            y=S^x
            if x and y and feasible(x,h-1) and feasible(y,h-1):return True
        return False
    full=(1<<len(rows))-1
    h=(len(rows)-1).bit_length()
    while not feasible(full,h):h+=1
    return h

def splits(rows,n,cap):
    for i in range(len(rows[0])):
        for j in range(1,n+1):
            a=[x for x in rows if x[i]<j]
            if max(len(a),len(rows)-len(a))<=cap:
                yield i+1,j,a

for N in (5,9):
    E=[x for x in words(range(N),3) if x[1]>=N-4 and x[2]>=N-3]
    assert len(E)==9*N-17
    first=list(splits(E,N-1,4*(N-1)))
    print('N',N,'inputs',len(E),'feasible root sizes',[(a,b,len(X)) for a,b,X in first])
    if N==5:
        assert [(i,j) for i,j,_ in first]==[(2,3),(3,4)]
        for i,j,X in first:
            assert not list(splits(X,N-1,8))
    else:assert not first
    print('Exact depth',depth(E,N-1))

R=list(words(range(3),4))
A=list(words(range(3),5))
B1=[x for x in words(range(4),4) if x[-2]<=2]
B=list(words(range(4),4))
pair=[x for x in words(range(4),5) if x[2]<=2]
for label,rows,n,expected in [('R',R,2,5),('A[2]',A,2,5),('B[1]',B1,3,5),
                               ('B full',B,3,6),('paired',pair,3,6)]:
    d=depth(rows,n)
    print(label,'inputs',len(rows),'depth',d)
    assert d==expected
