"""CERT10: 0..96 moment block, directed libmpdec (shared analytic strip theorem)."""
import narrow_decimal as N
from decimal import Decimal as D
import json,zipfile,sys
from pathlib import Path
R=Path(__file__).resolve().parent; P=R.parent
lo,hi,B=N.lo,N.hi,N.B
Z,O,two,half=N.Z,N.O,N.two,N.half

def compute(G,K=96,U=7):
    h=D(1)/D(G); assert h*G==1
    l=[Z]*(K+1);r=l.copy();bound=l.copy()
    for j in range(U*G+1):
        u=D(j)*h; a,b=N.weight(u,h)
        if not j:a=lo.multiply(a,half);b=hi.multiply(b,half)
        z=lo.multiply(u,u);w=hi.multiply(u,u)
        for k in range(K+1):
            l[k]=lo.add(l[k],a);r[k]=hi.add(r[k],b)
            a=lo.multiply(a,z);b=hi.multiply(b,w)
    step=D(1)/D(256)
    for j in range(U*256):
        a=D(j)*step;b=D(j+1)*step
        e=hi.subtract(hi.multiply(b,half),lo.multiply(N.bL,B.exp_down(a)))
        v=hi.multiply(hi.multiply(hi.multiply(two,N.C),step),B.exp_up(e)); z=hi.add(hi.multiply(b,b),hi.multiply(N.delta,N.delta))
        for k in range(K+1):bound[k]=hi.add(bound[k],v);v=hi.multiply(v,z)
    U=D(U);y=B.exp_down(U);ZB=hi.add(hi.multiply(U,U),hi.multiply(N.delta,N.delta));ZR=hi.multiply(U,U)
    vB=hi.multiply(hi.multiply(two,N.C),B.exp_up(hi.subtract(hi.multiply(U,half),lo.multiply(N.bL,y))))
    vR=hi.multiply(two,B.exp_up(hi.subtract(hi.multiply(U,half),lo.multiply(N.cL,y))))
    factor=hi.divide(two,lo.subtract(B.exp_down(lo.divide(lo.multiply(lo.multiply(two,N.piL),N.delta),h)),O))
    out=[];width=Z
    for k in range(K+1):
        rateB=lo.subtract(lo.subtract(lo.multiply(N.bL,y),hi.divide(D(2*k),U)),half)
        rateR=lo.subtract(lo.subtract(lo.multiply(N.cL,y),hi.divide(D(2*k),U)),half)
        assert rateB>0 and rateR>0
        disc=hi.multiply(factor,hi.add(bound[k],hi.divide(vB,rateB)))
        L=lo.subtract(l[k],disc); H=hi.add(hi.add(r[k],disc),hi.divide(vR,rateR));assert 0<L<=H
        width=max(width,hi.divide(hi.subtract(H,L),L));out.append([str(L),str(H)])
        vB=hi.multiply(vB,ZB);vR=hi.multiply(vR,ZR)
    return {'grid':G,'cutoff':str(U),'precision':lo.prec,'max_moment':K,'max_relative_width_upper':str(width),'moments':out}

def main():
    G=int(sys.argv[1]);a=compute(G)
    with zipfile.ZipFile(P/'CMIE-M110259.zip') as z:
        for g in (512,640):
            b=json.loads(z.read(f'CMIE-M110259/grid{g}.json'))
            for k,(l,h) in enumerate(a['moments']):
                x,y=b['moments'][k];assert D(l)<=B.dy_bound(y,lo) and B.dy_bound(x,hi)<=D(h),(k,g)
    a['archive_overlap_comparisons']=2*len(a['moments']);(R/f'moments-{G}.json').write_text(json.dumps(a,indent=2)+'\n');print(G,a['max_relative_width_upper'],a['archive_overlap_comparisons'],flush=True)
if __name__=='__main__':main()
