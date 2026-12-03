"""Root proposals are numerical; acceptance uses interval signs and nesting."""
from contour import Engine,Q,bounds,qiv
from mpmath import mp,iv
import json
from pathlib import Path

def refine_slabs(paths,bits=80):
    e=Engine(40,cutoff=5,dps=90); mp.dps=100
    nodes=[(mp.mpf(j)/48,(mp.mpf(w._mpi_[0])+mp.mpf(w._mpi_[1]))/2) for j,(_,w) in enumerate(e.nodes)]
    def f(t):return mp.fsum(w*mp.cos(t*u) for u,w in nodes)
    out=[]
    for path in paths:
        for a,b in json.loads(Path(path).read_text())['brackets']:
            l,r=Q(a['t']),Q(b['t']); qmp=lambda z:mp.mpf(z.numerator)/z.denominator
            z=mp.findroot(f,(qmp(l),qmp(r)),tol=mp.mpf('1e-60'),verify=False)
            j=int(mp.floor(z*2**bits));lo,hi=Q(j-1,2**bits),Q(j+2,2**bits)
            en=[];sg=[]
            for t in (lo,hi):
                _,_,v=e.vertex((t,Q(0)));v=(v[0]-e.E,v[1]+e.E);en.append(list(map(str,v)));sg.append(1 if v[0]>0 else -1 if v[1]<0 else 0)
            if not l<lo<hi<r or sg!=[a['sign'],b['sign']] or sg[0]*sg[1]!=-1:raise ValueError(('failed bracket',float(l),float(r),str(z),sg,[a['sign'],b['sign']], [float(Q(v)) for row in en for v in row]))
            out.append(dict(index=23+len(out),lower=str(lo),upper=str(hi),signs=sg,enclosures=en,parent=[str(l),str(r)]))
            print('refined',out[-1]['index'],flush=True)
    return dict(height=40,bits=bits,rows=out,conditional=True)
if __name__=='__main__':
    import sys
    r=refine_slabs(sys.argv[1:]);Path('new-brackets.json').write_text(json.dumps(r,indent=2))
