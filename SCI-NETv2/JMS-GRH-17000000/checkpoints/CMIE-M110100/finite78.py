"""Producer-side finite septic/octic extension from inherited dyadic moment grids."""
import json, math
from pathlib import Path
from fractions import Fraction as Q
from extend import S,T,normalized,shifted,verify,propose
from quartic_bridge import ratios,overlap
DEGREES=(7,8)

def generate(data):
    from numpy.polynomial.hermite_e import hermeroots
    p=ratios(data); out={}
    for d in DEGREES:
        rr=hermeroots([0]*d+[1]); xs=[rr[0]-1]+[(a+b)/2 for a,b in zip(rr,rr[1:])]+[rr[-1]+1]
        rows=[]
        for n in range(data['max_moment']-d+1):
            c=shifted(normalized(p,n,d)); s=math.sqrt(1-float(Q(sum(p[n]),2*S)))
            w=[round(float(x)*s*T) for x in xs]; w[-1]=min(T,w[-1])
            if not verify(c,w):w=propose(c,s)
            rows.append(w)
        out[str(d)]=rows
        print('degree',d,'passes',sum(w is not None for w in rows),'/',len(rows),flush=True)
    return out

def replay(data,rows):
    if set(rows)!=set(map(str,DEGREES)):raise ValueError('degree scope')
    p=ratios(data); out={}
    for d in DEGREES:
        w=rows[str(d)]; count=data['max_moment']-d+1
        if len(w)!=count:raise ValueError('shift scope')
        fail=[n for n,v in enumerate(w) if v is None or not verify(shifted(normalized(p,n,d)),v)]
        out[str(d)]={'cases':count,'pass':count-len(fail),'failures':fail}
    return out

if __name__=='__main__':
    A,B=[json.loads(Path(f'grid{g}.json').read_text()) for g in (256,320)]
    w=generate(A);Path('witnesses.json').write_text(json.dumps(w,separators=(',',':')))
    r={'overlap':overlap(A,B),'256':replay(A,w),'320':replay(B,w)}
    Path('replay.json').write_text(json.dumps(r,indent=2)+'\n');print(r,flush=True)
