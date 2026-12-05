"""Independent exact Fraction replay (unshifted polynomial) and scope audit."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb,prod
import json,hashlib,random
ROOT=Path(__file__).resolve().parent
P=ROOT.parent/'CMIE-M110259'
T=2**32

def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def check(A,n,d,w):
    # Check on original z = w/T - 1; avoid large absolute dyadic exponents.
    J=A['moments']; u,e=J[n][0]; v,f=J[n+1][0]
    def bound(k,hi):
        m,g=J[n+k][int(hi)]; a,b=J[n][int(not hi)]
        x=Q(comb(d,k)*m*(u*(2*n+1))**k,a*v**k*prod(2*(n+i)+1 for i in range(k)))
        E=g-b+k*(e-f)
        return x*2**E if E>=0 else x/2**(-E)
    c=[(Q(1),Q(1))]+[(bound(k,False),bound(k,True)) for k in range(1,d+1)]
    if len(w)!=d+1 or w[-1]>T or any(x>=y for x,y in zip(w,w[1:])) or c[-1][0]<=0:return False
    for i,x in enumerate(w):
        z=Q(x,T)-1; lo=hi=Q(0)
        for l,h in reversed(c):lo,hi=hi*z+l,lo*z+h
        if not (lo>0 if (d-i)%2==0 else hi<0):return False
    return True

def main():
    A,B=[json.loads((P/f'grid{g}.json').read_text()) for g in (512,640)]
    parent={f'grid{g}.json':digest(P/f'grid{g}.json') for g in (512,640)}
    expected=json.loads((P/'parent-grid-hashes.json').read_text());assert parent==expected,(parent,expected)
    assert A['max_moment']==B['max_moment']==65542
    from quartic_bridge import overlap
    assert overlap(A,B)==65543
    counts=[]; rng=random.Random(110259); sample_count=0
    for d in range(2,19):
        rows=[];fail=0
        with (ROOT/f'direct{d}.txt').open() as f:
            for n,line in enumerate(f):
                fields=line.split(); assert int(fields[0])==n
                if fields[1:]==['FAIL']:fail+=1;continue
                w=list(map(int,fields[1:]));assert len(w)==d+1 and w[-1]<=T and all(x<y for x,y in zip(w,w[1:]));rows.append((n,w))
        assert len(rows)+fail==65543-d
        r=list(map(int,(ROOT/f'replay{d}.log').read_text().split()));assert r==[d,0,65542-d,len(rows),fail]
        ids={0,len(rows)//2,len(rows)-1,*rng.sample(range(len(rows)),10)}
        for i in sorted(ids):
            n,w=rows[i]
            assert check(A,n,d,w) and check(B,n,d,w),(d,n)
            sample_count+=2
        counts.append({'degree':d,'attempted':len(rows)+fail,'passed_both':len(rows),'inconclusive':fail})
    result={'parent_grid_hashes':parent,'parent_grid_overlaps':65543,'counts':counts,'attempted':sum(x['attempted'] for x in counts),'passed_both':sum(x['passed_both'] for x in counts),'inconclusive':sum(x['inconclusive'] for x in counts),'fraction_sample_evaluations':sample_count,'full_saved_witness_replay':True,'fresh_integration':False,'independent_certification':False}
    (ROOT/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
