"""Exact rational bounds for the numerical steps on page 3. Use Python 3."""
from fractions import Fraction as R

def ln(x):
    # All calls have x >= 1 or use inversion. Bound the positive series tail.
    x = R(x)
    if x < 1:
        a,b = ln(1/x)
        return -b,-a
    z = (x-1)/(x+1)
    a = 2*sum(z**(2*k+1)/(2*k+1) for k in range(36))
    return a, a+2*z**73/(73*(1-z*z))

lo,hi = ln(2)
def lg(x):
    a,b = ln(x)
    return a/(hi if a>=0 else lo), b/(lo if b>=0 else hi)

p=R(7,6)
t=p+1
c=R(2,3)
C_upper=3-lg(2*lo)[0]-1/hi
assert C_upper<R(10861,10000)
C_lower=3-lg(2*hi)[1]-1/lo
assert C_lower>1
a0=lg(c)[0]+t*(1/hi-c)-C_upper
a1=p+c*p*t/2-t/(2*lo)-R(1,3)
a2=t/(3*hi)-p*t/2-c*p*t*(t+1)/6
a3=p*t*(t+1)/6-t/(4*lo)
bounds=[R(10,1000),R(113,1000),R(-1112,1000),R(552,1000)]
for x,y in zip((a0,a1,a2,a3),bounds):
    assert x>y
print('Coefficient lower bounds certified:',*[str(x) for x in bounds])

def K(i):
    # Bracket 3*i^(7/6) on a decimal grid by integer sixth powers.
    scale=10**12
    a,b=0,3*i*i*scale+1
    v=(3*scale)**6*i**7
    while b-a>1:
        m=(a+b)//2
        if m**6<=v: a=m
        else: b=m
    if a**6==v: b=a
    return R(a,scale),R(b,scale)
def ceil(x):
    return -(-x.numerator//x.denominator)
print('i  L  q  certified lower bound for slack (thousandths)')
for i in range(1,10):
    k,h=K(i)
    kn,hn=K(i+1)
    L=ceil(k)
    assert L==ceil(h)
    q=L.bit_length()-1
    # log2(c*K_i)=1+p*log2(i)
    G=1+p*lg(i)[0]+(t*i+p)*lg(R(i+1,i))[0]-c+c*i*(k/hn-1)
    B=max(q+1,q+2-(2**(q+1)-L)/hn)
    slack=(G-B)*1000
    floor=slack.numerator//slack.denominator
    G_upper=1+p*lg(i)[1]+(t*i+p)*lg(R(i+1,i))[1]-c+c*i*(h/kn-1)
    B_lower=max(q+1,q+2-(2**(q+1)-L)/kn)
    assert 1000*(G_upper-B_lower)<floor+1
    print(i,L,q,floor)
    assert floor>=36
