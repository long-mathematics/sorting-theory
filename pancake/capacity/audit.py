"""Cross-check the AMA exclusion with the Python graphs of the parent note."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from history import A, M, local, graph, project, edges, require
from special import reachable

require(reachable(M,1)[0]=={('--',1)})
require(reachable(A,1)[0]=={('+-',1),('-+',1),('--',1)})
lm = local(M,[-1,-1])
for i in (1,-1):
    s,t,f = graph([A,M],[i,-1,-1],[local(A,[i,-1]),lm])
    for j in (1,-1):
        u,v,g = graph([M,A],[-1,-1,j],[lm,local(A,[-1,j])])
        def left(x):
            return project(x[0],len(A),len(A)+len(M)+1),x[1][1]
        def right(x):
            return project(x[0],0,1+len(M)),x[1][0]
        require(left(s)==right(u))
        ends = {left(x) for x in t} & {right(y) for y in v}
        shared = edges(f,left) & edges(g,right)
        reach = {left(s)}
        while True:
            new = {y for x,y in shared if x in reach} - reach
            if not new:
                break
            reach |= new
        print(i,j,len(f),len(g),len(ends),len(shared),len(reach),flush=True)
        require(not reach & ends)
