"""Replayable quintic and sextic certificates on the M110001 moment grids."""
import json, math, sys
from pathlib import Path
from fractions import Fraction as Q
from extend import S,T,normalized,shifted,verify,propose
from quartic_bridge import ratios
DEGREES=(5,6)

def generate(data):
    p=ratios(data); out={}
    for d in DEGREES:
        rows=[]
        for n in range(data['max_moment']-d+1):
            c=shifted(normalized(p,n,d)); s=math.sqrt(1-float(Q(sum(p[n]),2*S)))
            xs=(-4,-2,-.7,.7,2,4) if d==5 else (-4,-2.5,-1.3,0,1.3,2.5,4)
            w=[round(x*s*T) for x in xs]; w[-1]=min(T,w[-1])
            if not verify(c,w):w=propose(c,s)
            rows.append(w)
        out[str(d)]=rows
        print(d,sum(w is not None for w in rows),len(rows),file=sys.stderr,flush=True)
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
    root=Path(sys.argv[1]); A,B=[json.loads((root/f'grid{g}.json').read_text()) for g in (256,320)]
    w=generate(A);Path('witnesses.json').write_text(json.dumps(w,separators=(',',':')))
    print(json.dumps({'256':replay(A,w),'320':replay(B,w)},indent=2))
