"""Cost-one histories for the two overlapping pairs in D A E and D M E."""
from collections import defaultdict

D = (1,11,3,6,9,4,7,10,5,8,2)
E = (1,11,5,8,3,6,9,4,7,10,2)
A = (1,4,7,2,5,8,3,6)
M = (1,6,11,4,9,2,7,12,5,10,3,8)


def require(condition):
    if not condition:
        raise ValueError("history regression")


def pack(word):
    out = []
    for x in word:
        if x or not out or out[-1]:
            out.append(x)
    return tuple(out)


def steps(w):
    z = tuple(y for x in w for y in ((x,) if x else (0,0)))
    for k in range(2,len(z)):
        yield pack(tuple(-x for x in z[k-1::-1])+z[k:]), (z[0],z[k-1],z[k])


def code(x,a,b):
    return (1 if x>0 else -1)*(abs(x)-a) if a<abs(x)<=b else 0


def project(w,a,b):
    return pack(code(x,a,b) for x in w)


def price(t,x,y,b):
    def p(i):
        return i not in (0,1,-b)

    def g(i,j):
        return abs(abs(i)-abs(j))==1 if i*j else abs(i+j) in (1,b)
    return (p(-x)+p(y))*g(x,y)+(p(t)+p(y))*(not g(t,y))


def graph(words,signs,live=None):
    """Return start, goals and edges lying on complete budget-feasible paths."""
    w = (0,)
    spans = []
    for v in words:
        a = len(w)-1
        w += tuple(i+a for i in v)
        spans.append((a,a+len(v)+1))
    start = (w+(len(w),0),(0,)*len(words))
    target = (0,)+tuple(range(1,len(w)+1))+(0,)
    indices = [1]+[b for a,b in spans]
    todo = [start]
    back = {start:set()}
    goals = set()
    for node in todo:
        u,d = node
        if tuple(map(abs,u))==target and all(u[i]*j>0 for i,j in zip(indices,signs)):
            goals.add(node)
        for v,tr in steps(u):
            e = []
            for i,(a,b) in enumerate(spans):
                f = d[i]+price(*(code(x,a,b) for x in tr),b-a)
                if f>1 or (live and (project(v,a,b),f) not in live[i]):
                    break
                e.append(f)
            else:
                nxt = (v,tuple(e))
                if nxt not in back:
                    todo.append(nxt)
                    back[nxt] = set()
                back[nxt].add(node)
    good = list(goals)
    forward = {x:set() for x in goals}
    for v in good:
        for u in back[v]:
            if u not in forward:
                good.append(u)
                forward[u] = set()
            forward[u].add(v)
    require(start in forward)
    return start,goals,forward


def local(w,signs):
    return {(v,d[0]) for v,d in graph([w],signs)[2]}


def edges(f,p):
    return {(p(x),p(y)) for x in f for y in f[x] if p(x)!=p(y)}


def check(mid):
    ld = local(D,[1,-1])
    la = local(mid,[-1,-1])
    le = local(E,[-1,1])
    s,t,f = graph([D,mid],[1,-1,-1],[ld,la])
    u,v,g = graph([mid,E],[-1,-1,1],[la,le])

    def pf(x):
        return project(x[0],len(D),len(D)+len(mid)+1),x[1][1]

    def pg(x):
        return project(x[0],0,1+len(mid)),x[1][0]

    require(pf(s)==pg(u))
    common = {pf(x) for x in f} & {pg(y) for y in g}
    ends = {pf(x) for x in t} & {pg(y) for y in v}
    h = edges(f,pf) & edges(g,pg)
    adj = defaultdict(set)
    for a,b in h:
        adj[a].add(b)
    reach = {pf(s)}
    todo = list(reach)
    for x in todo:
        for y in adj[x]-reach:
            reach.add(y)
            todo.append(y)
    require(not reach & ends)
    stats = (len(f),len(g),len(common),len(ends),len(h),len(reach))
    print("DAE" if mid==A else "DME",stats)
    require(stats==((575,575,8,2,8,4) if mid==A else (549,549,2,0,2,2)))


if __name__=='__main__':
    check(A)
    check(M)
