"""Separate libmpdec directed interval real-cell integration, sampled moments.
No MPFR, mpmath, trapezoid strip-error bound, or pruning. Broad enclosure cross-check only.
Requires correctly rounded Decimal exp/sqrt, with outward neighboring decimals.
"""
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN, MAX_EMAX, MIN_EMIN
from fractions import Fraction as Q
from pathlib import Path
import json,zipfile
R=Path(__file__).resolve().parent;P=R.parent
lo=Context(prec=70,rounding=ROUND_FLOOR,Emax=MAX_EMAX,Emin=MIN_EMIN)
hi=Context(prec=70,rounding=ROUND_CEILING,Emax=MAX_EMAX,Emin=MIN_EMIN)
mid=Context(prec=70,rounding=ROUND_HALF_EVEN,Emax=MAX_EMAX,Emin=MIN_EMIN)
Z=D(0);O=D(1)
def qbound(q):return lo.divide(D(q.numerator),D(q.denominator)),hi.divide(D(q.numerator),D(q.denominator))
def atan_bounds(m,terms=100):
 s=sum((Q((-1)**j,(2*j+1)*m**(2*j+1)) for j in range(terms)),Q(0));t=Q((-1)**terms,(2*terms+1)*m**(2*terms+1));return min(s,s+t),max(s,s+t)
def exp_down(x):return max(Z,lo.next_minus(mid.exp(x)))
def exp_up(x):return hi.next_plus(mid.exp(x))
def pwr(a,n,ctx):
 assert a>=0 and n>=0;r=O
 while n:
  if n&1:r=ctx.multiply(r,a)
  n//=2
  if n:a=ctx.multiply(a,a)
 return r
def eta_bounds(qlo,qhi,M):
 assert Z<qlo<=qhi<O
 a=qlo;b=qhi; pl=ph=O;pl23=ph23=O;q23lo=pwr(qlo,23,lo);q23hi=pwr(qhi,23,hi)
 for _ in range(M):
  pl=lo.multiply(pl,lo.subtract(O,b));ph=hi.multiply(ph,hi.subtract(O,a))
  pl23=lo.multiply(pl23,lo.subtract(O,q23hi));ph23=hi.multiply(ph23,hi.subtract(O,q23lo))
  a=lo.multiply(a,qlo);b=hi.multiply(b,qhi)
  q23lo=lo.multiply(q23lo,pwr(qlo,23,lo));q23hi=hi.multiply(q23hi,pwr(qhi,23,hi))
 tail=hi.add(hi.divide(b,lo.subtract(O,qhi)),hi.divide(q23hi,lo.subtract(O,pwr(qhi,23,hi))))
 assert tail<O
 return lo.multiply(lo.multiply(lo.multiply(qlo,pl),pl23),lo.subtract(O,tail)),hi.multiply(hi.multiply(qhi,ph),ph23)
def dy_bound(pair,ctx):
 m,e=pair
 if e>=0:return ctx.multiply(D(m),pwr(D(2),e,ctx))
 other=hi if ctx is lo else lo
 return ctx.divide(D(m),pwr(D(2),-e,other))
def main():
 a,b=atan_bounds(5);c,d=atan_bounds(239);pmin=16*a-4*d;pmax=16*b-4*c
 piL=qbound(pmin)[0];piH=qbound(pmax)[1];sqrtL=lo.next_minus(mid.sqrt(D(23)));sqrtH=hi.next_plus(mid.sqrt(D(23)))
 cL=lo.divide(lo.multiply(D(2),piL),sqrtH);cH=hi.divide(hi.multiply(D(2),piH),sqrtL)
 N=4096;U=D(14);h=lo.divide(U,D(N));ks=(0,1,100,1500,65542,1137922);sums={k:[Z,Z] for k in ks}
 for j in range(N):
  l=lo.multiply(D(j),h);r=hi.multiply(D(j+1),h)
  ql=exp_down(hi.multiply(cH,exp_up(r)).copy_negate());qh=exp_up(lo.multiply(cL,exp_down(l)).copy_negate());M=48 if j<300 else 16 if j<600 else 4
  wL,wH=eta_bounds(ql,qh,M)
  wL=lo.multiply(lo.multiply(lo.multiply(D(2),h),exp_down(lo.divide(l,D(2)))),wL)
  wH=hi.multiply(hi.multiply(hi.multiply(D(2),h),exp_up(hi.divide(r,D(2)))),wH)
  for k in ks:
   sums[k][0]=lo.add(sums[k][0],lo.multiply(wL,pwr(l,2*k,lo)));sums[k][1]=hi.add(sums[k][1],hi.multiply(wH,pwr(r,2*k,hi)))
 for k in ks:
  rate=lo.subtract(lo.subtract(lo.multiply(cL,exp_down(U)),hi.divide(D(2*k),U)),D('0.5'));assert rate>Z
  exponent=hi.subtract(hi.divide(U,D(2)),lo.multiply(cL,exp_down(U)))
  tail=hi.divide(hi.multiply(hi.multiply(D(2),exp_up(exponent)),pwr(U,2*k,hi)),rate)
  sums[k][1]=hi.add(sums[k][1],tail)
 with zipfile.ZipFile(P/'CMIE-M110259.zip') as z:
  base=[json.loads(z.read(f'CMIE-M110259/grid{g}.json')) for g in (512,640)]
 with zipfile.ZipFile(P/'CMIE-M17000000.zip') as z:
  final=[json.loads(z.read(f'CMIE-M17000000/batch02/window{g}.json')) for g in (4096,4608)]
 results=[]
 for k,(l,h) in sums.items():
  refs=final if k>65542 else base;inside=[]
  for a in refs:
   x,y=a['moments'][k-a.get('start_moment',0)];x=dy_bound(x,lo);y=dy_bound(y,hi)
   assert l<=x<=y<=h,(k,'not contained')
   inside.append(a['grid'])
  results.append({'moment':k,'lower':str(l),'upper':str(h),'relative_width_upper':str(hi.divide(hi.subtract(h,l),l)),'archived_grids_contained':inside})
  print(k,inside,'width',results[-1]['relative_width_upper'],flush=True)
 (R/'decimal-moments.json').write_text(json.dumps({'backend':'libmpdec Decimal, precision 70','method':'real-cell interval sum plus tangent tail, no trapezoid strip argument','panels':N,'sample_moments':len(ks),'archived_enclosures_contained':2*len(ks),'results':results,'full_independent_enclosure_reproduction':False},indent=2)+'\n')
if __name__=='__main__':main()
