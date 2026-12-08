from sys import argv
from array import array
for name in argv[1:]:
 h=array('I',[0]); n=0
 with open(name+'.body') as f:
  for row in f:
   k,*kids=map(int,row.split())
   if k>0:
    assert k==len(h)-1
    print(name,k,h[k]);break
   assert -k==len(h) and kids.pop()==0
   h.append(1+max((h[x] for x in kids),default=0))
