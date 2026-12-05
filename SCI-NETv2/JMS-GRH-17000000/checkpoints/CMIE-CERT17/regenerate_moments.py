"""Generate both moment blocks, compare against original and archived grids."""
from fractions import Fraction as Q
from pathlib import Path
from decimal import Decimal as D
import json,zipfile,hashlib
from replay import P,R,require
import moments_block as m
import narrow_decimal as N

def main():
    archive=P.parent/'CMIE-M110259.zip'
    require(hashlib.sha256(archive.read_bytes()).hexdigest()=='26d916dbd70142f33cd3d4c69f2a0c77734c48c672a196b269d63212db3966ff','archive hash mismatch')
    with zipfile.ZipFile(archive) as z:
        for g in (512,1024):
            a=m.compute(g,K=256,U=7);old=json.loads((P/f'moments-{g}.json').read_text())['moments']
            require(len(a['moments'])==257 and len(old)==97,'length mismatch')
            require(all(max(Q(l),Q(x))<=min(Q(h),Q(y)) for (l,h),(x,y) in zip(a['moments'],old)),'parent overlap failed')
            count=0
            for g0 in (512,640):
                b=json.loads(z.read(f'CMIE-M110259/grid{g0}.json'))['moments'];require(len(b)>=257,'archive truncated')
                for k,(l,h) in enumerate(a['moments']):
                    x,y=b[k];require(D(l)<=N.B.dy_bound(y,N.lo) and N.B.dy_bound(x,N.hi)<=D(h),'archive overlap failed');count+=1
            (R/f'moments-{g}-256.json').write_text(json.dumps(a,indent=2)+'\n')
            print(g, len(a['moments']),count,a['max_relative_width_upper'],flush=True)
if __name__=='__main__':main()
