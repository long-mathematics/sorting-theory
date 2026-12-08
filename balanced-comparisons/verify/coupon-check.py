"""Exact checks for the repeat-count and harmonic-score bounds."""
from fractions import Fraction as F
if not __debug__: raise RuntimeError("Run without -O or -OO.")
from math import factorial

def upper_score(p,k):
    x = sum(F(1,i) for i in range(1,k+1))-k*p
    assert x>0
    return 1/sum(x**j/factorial(j) for j in range(13))

def repeat_bound(A,L,V,k):
    # One distinguished coupon has probability L. Concentrate the rest.
    z = [A]
    remaining = 1-L-A
    while remaining>0:
        mass = min(V, remaining)
        z.append(mass)
        remaining -= mass
    assert L+sum(z)==1
    # At each repeat count, process the seen sets in topological order.
    states = [F(1)]+[F(0)]*((1<<len(z))-1)
    cumulative = F(0)
    total = F(0)
    for r in range(k):
        for S in range(len(states)):
            for i,p in enumerate(z):
                if S & (1<<i):
                    states[S] += p*states[S^(1<<i)]
        cumulative += L*sum(states)
        total += cumulative
        states = [q*sum(p for i,p in enumerate(z) if S & (1<<i))
                  for S,q in enumerate(states)]
    return total/k

rows = [(F(7,12),120,2,3379,3872),(F(5,8),107,3,3447,3987),
        (F(2,3),95,4,3427,4005),(F(7,10),85,5,3398,4031),
        (F(3,4),70,7,3345,4127),(F(2,3),110,3,3432,3918)]
for A,l,k,a,b in rows:
    L = F(l,1000)
    M = L+F(1,40)
    if l != 110:
        assert L+F(129,50)*upper_score(L,1//L) < F(34,25)*(1-A)
    assert repeat_bound(A,L,M,k)>F(a,10000)>F(1,3)
    assert repeat_bound(A,M,F(1,5),k)>F(b,10000)>F(1,3)

U = F(133,1000)
assert F(11,100)+F(129,50)*U < F(34,75)
for j,(p,k) in enumerate([(F(13,100),7),(F(21,100),4),(F(34,100),2)],1):
    assert upper_score(p,k) < F(3,2)**j*U
print("PASS: five first-probability bounds, twelve repeat bounds, three flow bounds")
