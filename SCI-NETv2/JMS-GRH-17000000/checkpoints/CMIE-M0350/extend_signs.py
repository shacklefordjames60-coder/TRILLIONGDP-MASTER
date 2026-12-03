"""Fresh critical-line sign checks, NOT a complex contour count."""
from contour import Engine,Q
import json

def run(T=32):
 e=Engine(T); last=None; rows=[]
 def sgn(t):
  _,_,r=e.vertex((t,Q(0))); lo,hi=r[0]-e.E,r[1]+e.E
  return (1 if lo>0 else -1 if hi<0 else 0,[str(lo),str(hi)])
 for j in range(28*4,T*4+1):
  t=Q(j,4); s,_=sgn(t)
  if not s:continue
  if last and last[1]*s==-1:
   a,b=last[0],t; sa=last[1]
   for _ in range(12):
    m=(a+b)/2; sm,_=sgn(m)
    if not sm:break
    if sm==sa:a=m
    else:b=m
   ends=[sgn(a),sgn(b)]; rows.append({'a':str(a),'b':str(b),'signs':[x[0] for x in ends],'intervals':[x[1] for x in ends],'display':[float(a),float(b)]})
  last=(t,s)
 return {'range':[28,T],'rows':rows,'sign_change_brackets':len(rows),'complex_contour_complete':False,'certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
