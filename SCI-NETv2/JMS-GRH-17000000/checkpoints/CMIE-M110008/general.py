"""Conservative fixed-degree threshold construction; all constants rational.
Conditional on the inherited saddle bounds. Does not prove the all-degree conjecture.
"""
from fractions import Fraction as Q
from math import factorial, comb
from degree_framework import hermite,certificate


def moment_caps(d):
    # G(x)>= (2/5)|x| for |x|>=1; Z>=4/3.
    return [Q(1)]+[Q(3,2)*(Q(1,k+1)+factorial(k)*Q(5,2)**(k+1)) for k in range(1,d+1)]


def cumulant_caps(d):
    M=moment_caps(d); K=[Q(0)]
    for m in range(1,d+1):
        K.append(M[m]+sum(comb(m-1,k-1)*K[k]*M[m-k] for k in range(1,m)))
    return K


def hermite_points(d,max_refine=12):
    # Exact signs on a dyadic grid; return only a full alternating witness.
    if d<2:raise ValueError('degree')
    for r in range(max_refine+1):
        den=2**r; B=2*d+2; out=[]
        for k in range(-B*den,B*den+1):
            x=Q(k,den); h=hermite(d,x)
            if (-1)**(d-len(out))*h>0:
                out.append(x)
                if len(out)==d+1:return out
    raise ValueError('no witness found in search budget')


def plan(d,L):
    if type(d) is not int or type(L) is not int or d<2 or L<3:raise ValueError('scope')
    A=L*L
    R=A*3**A+5600;N=R*R
    K=cumulant_caps(d)
    # |f^(m)(t)| <= C[m] t^(-m/2), for m>=3, t>=N.
    C={m:2**m*K[m]/L**m+Q(factorial(m-1),R**m)+Q(factorial(m-2),R**(m-2)) for m in range(3,d+1)}
    # Complete Bell polynomials with an explicit N penalty for additional factors.
    # B_r is a cap after multiplication of p^(r) by t^((r+2)/2).
    B=[Q(1)]
    for r in range(1,d-1):
        B.append(C[r+2]+sum(comb(r-1,j-1)*C[j+2]*B[r-j]/N for j in range(1,r)))
    caps=[3**(r+2)*B[r] for r in range(1,d-1)]
    return {'N':N,'s0':Q(2,R),'bounds':caps,'a_min':A,'derivative_caps':C,
            'saddle_check':Q(4,3)*A*3**A<2*N+1,
            'curvature_check':Q(8,3*A)-Q(2*N,2*N+1)<-Q(3,5)}


def attempt(d,L,points=None):
    p=plan(d,L)
    if points is None:points=hermite_points(d)
    rows=certificate(d,points,p['s0'],p['bounds'],tight=False)
    return p,rows,p['saddle_check'] and p['curvature_check'] and all(r['pass'] for r in rows)
