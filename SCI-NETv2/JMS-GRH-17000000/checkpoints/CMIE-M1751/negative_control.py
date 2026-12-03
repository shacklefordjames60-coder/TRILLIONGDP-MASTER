"""Exact negative control: strip, mass and a generic count asymptotic are insufficient.
Synthetic spectrum t=5, t=105 +/- i/2, integer heights j>=1e6 with
multiplicities floor(j log j)-floor((j-1) log(j-1)). No Hecke claim.
"""
from fractions import Fraction as Q


def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]


def power(z,n):
    out=(Q(1),Q(0))
    while n:
        if n&1:out=mul(out,z)
        n//=2
        if n:z=mul(z,z)
    return out


def evaluate():
    a,b=Q(105),Q(1,2)
    x=(16*(a*a-b*b)/(a*a+b*b)**2,-32*a*b/(a*a+b*b)**2)
    k,r=330,3300
    p=2*mul(power(x,k+1),power((1-x[0],-x[1]),r))[0]
    known=Q(16,25)**(k+1)*Q(9,25)**r
    # m_j <= log j+2 <= sqrt(j) for j>=1e6. Tail mass <=32/sqrt(999999)<1/25.
    tail=Q(1,25)*Q(16,10**12)**k
    assert p<0 and known+tail < -p
    return dict(k=k,r=r,negative=True,known_plus_tail_less_than_negative_pair=True,
                synthetic=True,classification='EXACT_NEGATIVE_CONTROL',
                unknown_mass_bound='1/25 + 32/(105^2+1/4) < 1')

if __name__=='__main__':
    import json
    print(json.dumps(evaluate(),indent=2))
