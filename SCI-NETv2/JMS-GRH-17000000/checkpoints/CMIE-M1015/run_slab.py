import json
from pathlib import Path
from contour import Engine,Q
from recordcheck import check

def run():
 e=Engine(36);bs=[];last=None
 for j in range(32*16,36*16+1):
  t=Q(j,16);_,_,r=e.vertex((t,Q(0)));s=1 if r[0]>e.E else -1 if r[1]<-e.E else 0
  if s and last and last[1]*s==-1:
   a,b=last[0],t;sa=last[1]
   for _ in range(12):
    m=(a+b)/2;_,_,r=e.vertex((m,Q(0)));sm=1 if r[0]>e.E else -1 if r[1]<-e.E else 0
    if not sm:break
    if sm==sa:a=m
    else:b=m
   bs.append((a,b))
  if s:last=(t,s)
 print('brackets',bs,flush=True)
 result=e.run(bs,maxdepth=16,start=32)
 Path('contour-slab-32-36.json').write_text(json.dumps(result)); replay=check(result)
 Path('slab-replay.json').write_text(json.dumps(replay,indent=2));print(replay,flush=True)
if __name__=='__main__':run()
