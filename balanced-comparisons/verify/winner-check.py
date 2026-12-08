"""Exact arithmetic checks for the leading minimum theorem. Python standard library."""
from fractions import Fraction as F
from math import factorial

def check(condition):
    if not condition:
        raise ValueError('bound failed')
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(13))
def fill(mass, caps):
    out=[]
    for u in caps:
        check(not out or u<=out[-1])
        out.append(min(mass,u))
        mass-=out[-1]
        if mass==0: return out
    raise ValueError('insufficient caps')
def sym(seq):
    # Entry i is i! times the elementary symmetric polynomial of degree i.
    a=[F(1)]
    for x in seq:
        a.append(F(0))
        for j in range(len(a)-1,0,-1): a[j]+=j*x*a[j-1]
    return a
check(F(8,7)*(1-sum((-F(7,8))**i/factorial(i) for i in range(10)))<F(2,3))
check(F(1,1)/exp_lower(F(5,6))<F(435,1000))
check(exp_lower(F(1))>F(2718,1000))
z=exp_lower(F(2718,1000)*F(2,15))
check(F(7,8)<F(61,100)*z and F(7,8)+F(36,100)<F(86,100)*z)
steps=[(435,292),(427,227),(412,207),(406,200)]
for (s,b),(v,c) in zip(steps,steps[1:]):
    S,B,V,C=[F(i,1000) for i in (s,b,v,c)]
    caps=[F(61,100)*S*F(2,3)**i for i in range(1,20)]
    a=sym(fill(F(2,3),[B]+caps))
    z=sym(fill(F(2,3)-B,caps))
    H=sum(a[j]/j for j in range(1,len(a)))
    check(V*exp_lower(H)>1 and 3*C*sum(z)>1)
    print('Verified next upper bounds',V,C)
check(F(136,100)*F(2,3)>C+F(172,100)*V)
print('PASS: all leading minimum inequalities')
