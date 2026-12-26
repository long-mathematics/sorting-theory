"""Exercise every role using expanded prefix and suffix markers."""
if not __debug__:
    raise RuntimeError("assertions required")
from collections import Counter
def rev(u):return [-x for x in u[::-1]]
def ints(s):return [ord(x)-64 for x in s]
def cuts(s):return tuple(map(ints,s.split('/')))if s!='-'else None
scripts={w:[None,None,cuts(y),None]for w,x,y,h1,h2 in map(str.split,open('rows'))}
for w,x0,x1,y1 in map(str.split,open("modes")):
   scripts[w][0],scripts[w][1],scripts[w][3]=map(cuts,(x0,x1,y1))
P=[0,100,101,102]; count=Counter()
def inspect(l,r,mode):
   c=len(l)+1
   b=c+len(r)
   T=[b,120,121,122,0]
   u=P+ints(l)+[x+c-1 for x in ints(r)]+[b]
   h=[0,-2*len(l),-2*len(r)]
   def owner(x):
       if 1 < x <= c or 1 <= -x < c:return 1
       if c < x <= b or c <= -x < b:return 2
       return 0
   def flip(k):
       nonlocal u
       assert 2<=k<len(u)
       h[owner(u[0])]+=1;h[owner(u[k])]+=1
       u=rev(u[:k])+u[k:]
   def phase(ops,length=1):
       pos=0
       for k in ops:
           if pos<k:
               pos=k-1-pos;k+=length-1
           flip(k)
   X,L=scripts[l][mode];Y,R=scripts[r][mode+2]
   phase(Y,len(P)+len(l))
   if mode==0:
       flip(u.index(c))
   assert u[:len(l)+mode]==rev(ints(l)+([c] if mode else []))
   phase(X)
   n=len(l)+mode
   V=u[:n];B=u[n+len(P):-1]
   assert V[-1]==-1 and u[n:n+len(P)]==rev(P) and u[-1]==b
   h[owner(V[0])]+=1
   u=B+T+V
   phase(R)
   phase(L,len(T)+len(r)-mode)
   assert u[:len(T)]==rev(T)
   v=rev(u[len(T):])
   assert v[0]==1 and v[c-1]==-c and [abs(x)for x in v]==list(range(1,b))
   assert h==[1,1,1]
   count[mode]+=1
sample='ACGEBFD'
for w,t in scripts.items():
    for j,script in enumerate(t):
        if script:
            inspect(w,sample,j%2) if j<2 else inspect(sample,w,j%2)
print(count, sum(count.values()))
