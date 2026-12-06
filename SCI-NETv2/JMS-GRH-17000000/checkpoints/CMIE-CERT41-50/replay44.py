"""Two-grid exact contour replay; conditional on inherited analytic premises."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
import local_contour25 as C
import remainder37 as B
R=Path(__file__).resolve().parent
T=int(sys.argv[1]); K=int(sys.argv[2]); n=int(sys.argv[3]); prec=int(sys.argv[4]); paths=[Path(x) for x in sys.argv[5:]]; grids=tuple(json.loads(p.read_text())['grid'] for p in paths)
C.S=10**(prec-50); C.SCALE=256 if T+10<=256 else 512
try:
 a,e=C.load(paths,grids,K,prec); m=B.last_upper(paths)
 def uniform(errors,r):
  C.require(r in (T+1,T+10),'unexpected bound request')
  return B.bound(errors,m,r,Q(1,2) if r==T+1 else Q(9),U=9)
 C.uniform_bound=uniform
 out=C.run(T,a,e,n);out['input_grids']=grids;out['precision']=prec;out['remainder_method']='strip integral cutoff 9'
except (ValueError,AssertionError) as ex:out={'T':T,'status':'INCONCLUSIVE','reason':str(ex)}
(R/f'contour-{T}-{K}-{prec}.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:v for k,v in out.items() if k not in ('certificates','brackets','uniform_error_exact','disk_error_exact','total_component_error_exact')},flush=True)
