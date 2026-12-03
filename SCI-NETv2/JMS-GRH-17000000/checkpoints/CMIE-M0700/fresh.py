"""M0.251: higher precision spectral audit. Producer-side only."""
from mpmath import iv, mp
from math import factorial
from fractions import Fraction
import json, sys

def exact(t):
    sign, man, exp, bc=t
    if bc<0: raise ValueError('nonfinite')
    return Fraction((-1 if sign else 1)*man)*Fraction(2)**exp

def enc(x): return [str(exact(t)) for t in x._mpi_]
def dec(x): return [mp.nstr(mp.mpf(t),18) for t in x._mpi_]
def positive(x): return exact(x._mpi_[0])>0

def calculate(rank=12, dps=90, step=128, cutoff=6, terms=256):
    if not 1<=rank<=80 or dps<40 or step<32 or cutoff<4 or terms<32: raise ValueError('scope')
    iv.dps=dps; mp.dps=dps
    c=2*iv.pi/iv.sqrt(23); a=iv.mpf(1)/2; b=c*iv.cos(a); h=iv.mpf(1)/step; L=iv.exp(cutoff); N=step*cutoff
    K=4*rank; totals=[iv.mpf(0) for _ in range(K//2+1)]
    for j in range(N+1):
        u=h*j; q=iv.exp(-c*iv.exp(u)); q23=q**23; r=s=iv.mpf(1); p=iv.mpf(1)
        # Reduce product length for larger u; the actual omitted tail is always enclosed.
        # Integer floor of u gives a conservative scheduling choice, not a proof premise.
        local_terms=max(12,terms//(2**(j//step)))
        for l in range(local_terms):
            r*=q; s*=q23; p*=(1-r)*(1-s)
        omitted=q**(local_terms+1)/(1-q)+q23**(local_terms+1)/(1-q23)
        if not positive(1-omitted): raise ValueError('eta tail')
        w=2*iv.exp(u/2)*q*p*iv.mpf([(1-omitted).a,1])*h
        if j==0: w/=2
        v=iv.mpf(1); u2=u*u
        for k in range(len(totals)): totals[k]+=w*v; v*=u2
    moments=[]; errors=[]
    for j, v in enumerate(totals):
        k=2*j
        integ=iv.exp(-b)*sum((iv.mpf(factorial(k)//factorial(l))/b**(k-l+1) for l in range(k+1)),iv.mpf(0))
        B=2*(1+a)**k*integ/(1-iv.exp(-b))**2
        disc=2*B/(iv.exp(2*iv.pi*a/h)-1)
        rate=c*L-1-iv.mpf(k)/cutoff
        if not positive(rate): raise ValueError('tail monotonicity')
        tail=2*cutoff**k*iv.exp(cutoff-c*L)/rate
        err=(disc+tail).b
        moments.append(v+iv.mpf([-err,err])); errors.append(dec(err)[1])
    if not positive(moments[0]): raise ValueError('normalization')
    A=[(-1)**j*moments[j]*32**j/(moments[0]*factorial(2*j)) for j in range(2*rank+1)]
    A[0]=iv.mpf(1); p=[]
    for k in range(2*rank): p.append(-(k+1)*A[k+1]-sum((A[j]*p[k-j] for j in range(1,k+1)),iv.mpf(0)))
    return {'rank':rank,'dps':dps,'step_denominator':step,'cutoff':cutoff,'eta_terms':terms,'scale':32,'moment_orders':list(range(0,K+1,2)),'moments':[enc(x) for x in moments],'analytic_errors_display':errors,'scaled_power_sums':[enc(x) for x in p],'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__': print(json.dumps(calculate(*map(int,sys.argv[1:])),indent=2))
