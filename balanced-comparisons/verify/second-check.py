"""Check the numbers in 'The second minimum and the majority order'."""
from fractions import Fraction as F
from math import factorial

def check_exp(k, endpoint, bound):
    x = sum(F(1,i) for i in range(1,k+1)) - k*endpoint
    assert x > 0 and bound*sum(x**i/factorial(i) for i in range(9)) > 1

check_exp(7,F(135,1000),F(193,1000))
assert F(135,1000)+F(258,100)*F(193,1000) < F(136,100)*F(7,15)
for lo,hi,k,c,n,lower in [(135,139,7,199,7,33397),
                          (139,151,6,215,5,33359),
                          (151,190,5,265,4,33344)]:
    L,V,C = (F(i,1000) for i in (lo,hi,c))
    check_exp(k,V,C)
    caps = [F(8,15)]+[F(61,100)*C*F(2,3)**i for i in range(n-1)]
    assert sum(caps[:-1]) < 1-V <= sum(caps)
    caps[-1] = 1-V-sum(caps[:-1])
    a = [F(1)]
    for t in caps:
        a.append(F(0))
        for j in range(len(a)-1,0,-1):
            a[j] += j*t*a[j-1]
    assert L*sum(a) > F(lower,100000) > F(1,3)
print('PASS: four exponential bounds and three prefix bounds')
