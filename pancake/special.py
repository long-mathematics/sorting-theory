"""Check all exceptional diagonal witnesses and sharp examples from scratch."""
import sys

EXCEPTIONS = (
    (1,4,7,2,10,5,8,3,11,6,9),
    (1,4,8,2,6,10,3,7,11,5,9),
    (1,6,11,4,9,2,7,12,5,10,3,8),
    (1,9,3,6,12,4,7,10,2,8,11,5),
)
R = (1,5,7,3,6,4,2)
C = EXCEPTIONS[-1]


def check(value):
    if not value:
        raise RuntimeError("failed verification")


def reachable(block, budget, want=None):
    b = len(block) + 1
    start = (0,) + block + (b,0)
    target = (0,) + tuple(range(1,b+1)) + (0,)
    own = {x: int(x not in (0,1,-b)) for x in range(-b,b+1)}
    def good(x,y):
        if x and y:
            return abs(abs(x)-abs(y)) == 1
        return abs(x+y) in (1,b)
    delta = {(x,y): (own[-x]+own[y]) * good(x,y) for x in own for y in own}
    todo = [(start,0)]
    seen = set(todo)
    found = set()
    while todo:
        w,d = todo.pop()
        if len(w)==b+2 and tuple(map(abs,w)) == target:
            sig = ('+' if w[1]>0 else '-') + ('+' if w[-2]>0 else '-')
            found.add((sig,d))
            if want and want <= found:
                break
        z = tuple(v for x in w for v in ((x,) if x else (0,0)))
        for k in range(2,len(z)):
            t,x,y = z[0],z[k-1],z[k]
            cost = d+delta[x,y]+own[t]+own[y]-delta[-t,y]
            if cost>budget:
                continue
            raw = tuple(-v for v in z[k-1::-1])+z[k:]
            state = (tuple(v for i,v in enumerate(raw) if v or i==0 or raw[i-1]), cost)
            if state not in seen:
                todo.append(state)
                seen.add(state)
    if want:
        check(want <= found)
    return found,len(seen)


def main():
    from history import A,D,E,M
    for word,expected in [(A,{"-+","+-","--"}),(D,{"+-"}),(E,{"-+"}),(M,{"--"})]:
        found,_=reachable(word,1)
        check(found=={(s,1) for s in expected})
    if len(sys.argv)>1:
        lines=open(sys.argv[1],encoding='ascii').read().splitlines()
        blocks=[tuple(map(int,line.split()[3:])) for line in lines
                if line.startswith('diagonal check needed ')]
        check(blocks == [x for x in EXCEPTIONS if len(x)<=int(sys.argv[2])])
    for w in (*EXCEPTIONS,R):
        found,n = reachable(w,1)
        print(w,n,sorted(found))
        if w==C:
            check(found=={('++',1)} and n==10356)
        elif w==R:
            check(found=={(s,1) for s in ('++','+-','-+','--')})
        else:
            check(('--',1) in found)
            reachable(w,2,{('++',2)})
    print('special checks passed')


if __name__=='__main__':
    main()
