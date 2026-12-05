"""Verify new shifts only, using exact dyadic sign arithmetic."""
import json, math
from pathlib import Path
from fractions import Fraction as Q
from extend import S,T,normalized,shifted,verify,propose
from quartic_bridge import ratios,overlap
START={11:5592,12:5591}

def generate(A):
    from numpy.polynomial.hermite_e import hermeroots
    p=ratios(A);out={}
    for d,start in START.items():
        rr=hermeroots([0]*d+[1]);xs=[rr[0]-1]+[(a+b)/2 for a,b in zip(rr,rr[1:])]+[rr[-1]+1]
        rows=[]
        for n in range(start,A['max_moment']-d+1):
            c=shifted(normalized(p,n,d)); a,b=p[n]
            if not 0<a<=b<S:raise ValueError(f'ratio scope {n}')
            s=math.sqrt(1-float(Q(a+b,2*S)))
            w=[round(float(x)*s*T) for x in xs];w[-1]=min(T,w[-1])
            if not verify(c,w):w=propose(c,s)
            rows.append(w)
        out[str(d)]=rows
    return out

def replay(A,w):
    if set(w)!=set(map(str,START)):raise ValueError('degree scope')
    p=ratios(A);out={}
    for d,start in START.items():
        rows=w[str(d)];count=A['max_moment']-d+1-start
        if count<=0 or len(rows)!=count:raise ValueError('shift scope')
        fails=[start+i for i,v in enumerate(rows) if v is None or not verify(shifted(normalized(p,start+i,d)),v)]
        out[str(d)]={'start':start,'end':start+count-1,'count':count,'pass':count-len(fails),'failures':fails}
    return out
if __name__=='__main__':
    A,B=[json.loads(Path(f'grid{g}.json').read_text()) for g in (512,640)]
    w=generate(A);Path('witnesses1112.json').write_text(json.dumps(w,separators=(',',':')))
    out={'overlap':overlap(A,B),'512':replay(A,w),'640':replay(B,w)}
    Path('replay1112.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
