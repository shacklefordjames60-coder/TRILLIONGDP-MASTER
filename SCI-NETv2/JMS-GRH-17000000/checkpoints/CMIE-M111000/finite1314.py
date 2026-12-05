"""Exact dyadic sign certificates on inherited grids; root proposals are not evidence."""
from fractions import Fraction as Q
from pathlib import Path
import json, math, sys
from extend import S,T,normalized,shifted,verify,propose
from quartic_bridge import ratios,overlap
from numpy.polynomial.hermite_e import hermeroots
PARENT=Path(__file__).resolve().parent.parent/'CMIE-M110259'
def check(degree,start,end,root=PARENT):
    A,B=[json.loads((root/f'grid{g}.json').read_text()) for g in (512,640)]
    if not 0<=start<=end<=min(A['max_moment'],B['max_moment'])-degree:raise ValueError('invalid scope')
    p,q=ratios(A),ratios(B); rr=hermeroots([0]*degree+[1]); xs=[rr[0]-1]+[(a+b)/2 for a,b in zip(rr,rr[1:])]+[rr[-1]+1]
    w=[]; fail=[[],[]]
    for n in range(start,end+1):
        c=shifted(normalized(p,n,degree));a,b=p[n]
        if not 0<a<=b<S:raise ValueError('invalid ratio')
        s=math.sqrt(1-float(Q(a+b,2*S)));v=[round(float(x)*s*T) for x in xs];v[-1]=min(T,v[-1]);
        if not verify(c,v):v=propose(c,s)
        if v is None or not verify(c,v):fail[0].append(n)
        if v is None or not verify(shifted(normalized(q,n,degree)),v):fail[1].append(n)
        w.append(v)
    return {'degree':degree,'start':start,'end':end,'cases':len(w),'passes':[len(w)-len(f) for f in fail],'failures':fail,'overlaps':overlap(A,B),'witnesses':w}
if __name__=='__main__':
    d,a,b=map(int,sys.argv[1:4]); r=check(d,a,b,Path(sys.argv[4]) if len(sys.argv)>4 else PARENT);out=Path(f'finite{d}-{a}-{b}.json');out.write_text(json.dumps(r,separators=(',',':'))+'\n');print({k:v for k,v in r.items() if k!='witnesses'},flush=True)
