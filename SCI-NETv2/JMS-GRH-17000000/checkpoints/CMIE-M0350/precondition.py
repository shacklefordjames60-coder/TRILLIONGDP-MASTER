"""Approximate inverse Cholesky proposal, exact dyadic congruence acceptance."""
from fractions import Fraction as Q
from mpmath import mp
from centered import c,add,mul,sc,neg,sq,enc
from dyadic import I
import json,sys

def conj(x):return x[0],-x[1]
def mpq(q):return mp.mpf(q.numerator)/q.denominator
def midpoint(x):return mpq((x.lo+x.hi)/2)
def asdyad(t,bits=256):return Q(int(mp.nint(t*2**bits)),2**bits)
def compute(data,rank):
 mp.dps=140
 b=[(I(*x['real']),I(*x['imag'])) for x in data['coefficients'][:rank]]
 if len(b)!=rank or rank<1:raise ValueError('scope')
 A=[[b[j-k] if j>=k else conj(b[k-j]) for k in range(rank)] for j in range(rank)]
 M=mp.matrix([[mp.mpc(*map(midpoint,x)) for x in row] for row in A]); L=mp.cholesky(M); B=L**-1
 # B is lower triangular with real, nonzero diagonal after rounding. It is only a proposal.
 P=[[(asdyad(B[j,k].real),asdyad(B[j,k].imag)) if k<=j else (Q(0),Q(0)) for k in range(rank)] for j in range(rank)]
 return verify(data,P)
def verify(data,P):
 rank=len(P); b=[(I(*x['real']),I(*x['imag'])) for x in data['coefficients'][:rank]]
 if len(b)!=rank or not rank or any(len(row)!=rank for row in P):raise ValueError('scope')
 if any(P[j][j][0]<=0 or P[j][j][1] or any(P[j][k]!=(0,0) for k in range(j+1,rank)) for j in range(rank)):raise ValueError('noninvertible or nontriangular proposal')
 A=[[b[j-k] if j>=k else conj(b[k-j]) for k in range(rank)] for j in range(rank)]
 # Evaluate each transformed entry via direct linear combination of the shared moments.
 # Coefficient summation is exact rational before interval evaluation, reducing dependency.
 margins=[]; diagonals=[]; max_off=Q(0)
 for j in range(rank):
  row=[]
  for k in range(rank):
   coeff={d:[Q(0),Q(0)] for d in range(1-rank,rank)}
   for u in range(j+1):
    for v in range(k+1):
     a,e=P[j][u]; f,g=P[k][v]; coeff[u-v][0]+=a*f+e*g;coeff[u-v][1]+=e*f-a*g
   # Combine +d and -d, because b_-d=conj(b_d).
   re=I(0);im=I(0)
   for d in range(rank):
    a,e=coeff[d];f,g=coeff[-d] if d else (Q(0),Q(0)); x,y=b[d]
    re+=x*(a+f)+y*(g-e);im+=x*(e+g)+y*(a-f)
   if j==k:
    if not im.lo<=0<=im.hi:raise ValueError('non-Hermitian enclosure')
    diag=re.lo; diagonals.append(re.enc())
   else:
    ub=max(abs(re.lo),abs(re.hi))+max(abs(im.lo),abs(im.hi));row.append(ub);max_off=max(max_off,ub)
  margins.append(diag-sum(row))
 return {'rank':rank,'proposal':[[[str(a),str(b)] for a,b in row] for row in P],'diagonal_enclosures':diagonals,'dominance_margins':[str(x) for x in margins],'minimum_margin_display':float(min(margins)),'max_off_diagonal_upper_display':float(max_off),'conditional_pass':all(x>0 for x in margins)}
if __name__=='__main__':
 data=json.load(open(sys.argv[1])); out=[]
 for r in map(int,sys.argv[2:]):
  try:out.append(compute(data,r))
  except Exception as e:out.append({'rank':r,'conditional_pass':False,'error':str(e)})
 print(json.dumps(out,indent=2))
