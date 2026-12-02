"""Exact flat Hausdorff reconstruction, including algebraic support nodes."""
from fractions import Fraction as Q
import sympy as sp
from truncated_m0243 import _moments, feasibility
from spectral_m0168 import exact_q


def recover(values, scale=1, bits=24):
    m = _moments(values)
    c = exact_q(scale)
    if len(m)<3 or len(m)%2==0 or c<=0 or type(bits) is not int or not 1<=bits<=128:
        raise ValueError('Require even moment order >=2, positive scale, bounded precision')
    if not feasibility(m)['feasible']:
        raise ValueError('Infeasible Hausdorff prefix')
    r=(len(m)-1)//2
    def hankel(n):
        return sp.Matrix(n,n,lambda i,j:m[i+j])
    k=hankel(r+1).rank()
    if k!=hankel(r).rank():
        raise ValueError('Nonflat prefix')
    flags=dict(actual_xi_evaluated=False,universal_grh_verified=False,
               project_certified=False,authorization='DISABLED')
    if k==0:
        return dict(rank=0,annihilator=(Q(1),),weight_polynomial=(),
                    root_intervals=(),multiplicity_factors=(),spectral_quantization=True,**flags)
    x=sp.Symbol('x')
    coeff=list(hankel(k).inv()*(-sp.Matrix(m[k:2*k])))+[sp.Integer(1)]
    q=sp.Poly(sum(v*x**i for i,v in enumerate(coeff)),x,domain=sp.QQ)
    if any(sum(coeff[i]*m[j+i] for i in range(k+1)) for j in range(len(m)-k)):
        raise ArithmeticError('Moment recurrence mismatch')
    intervals=q.intervals(eps=sp.Rational(1,2**bits),inf=0,sup=1)
    if len(intervals)!=k or any(mult!=1 for _,mult in intervals):
        raise ArithmeticError('Support isolation mismatch')
    # Newton sums are traces of multiplication by x in Q[x]/(q).
    C=sp.zeros(k)
    for i in range(k-1): C[i+1,i]=1
    for i in range(k): C[i,k-1]=-coeff[i]
    powers=[sp.Integer(k)]; P=sp.eye(k)
    for _ in range(1,len(m)+k-1):
        P=P*C; powers.append(sp.trace(P))
    W=sp.Matrix(k,k,lambda i,j:powers[i+j]).inv()*sp.Matrix(m[:k])
    if any(sum(W[i]*powers[j+i] for i in range(k))!=v for j,v in enumerate(m)):
        raise ArithmeticError('Algebraic moment replay mismatch')
    w=sp.Poly(sum(v*x**i for i,v in enumerate(W)),x,domain=sp.QQ)
    factors=[]
    for f,_ in q.factor_list()[1]:
        f=f.monic(); mult=None
        if f.eval(0)!=0:
            ratio=(w*sp.invert(sp.Poly(c*x,x,domain=sp.QQ),f)).rem(f)
            if ratio.degree()==0 and ratio.LC().is_Integer and ratio.LC()>0:
                mult=int(ratio.LC())
        factors.append((tuple(Q(v) for v in reversed(f.all_coeffs())),mult))
    return dict(rank=k,annihilator=tuple(map(Q,coeff)),weight_polynomial=tuple(map(Q,W)),
                root_intervals=tuple((Q(a),Q(b)) for (a,b),_ in intervals),
                multiplicity_factors=tuple(factors),
                spectral_quantization=all(v is not None for _,v in factors),**flags)
