"""Rational constants for the improved quartic tail; inherits M8001 bounds."""
from fractions import Fraction as Q
from math import comb
N=32768
s=Q(1,181)

def base():
    P={}
    for k in range(5):
        m=k*(k-1)//2
        for j in range(k+1):
            for i in range(m+1):
                key=(j+2*i,j)
                P[key]=P.get(key,0)+comb(4,k)*comb(k,j)*comb(m,i)*(-1)**(k-j+i)
    return {k:v for k,v in P.items() if v}

def checks():
    P=base(); E=Q(26)*Q(25,9)*(1+Q(2,N))**2
    H=Q(25,9)*(1+Q(2,N))**2*(Q(32,49)+Q(8,N)+Q(676,N*N))
    errors={}
    for X in (Q(0),Q(7,4),Q(3)):
        M=(1+X*s)**4
        errors[str(X)]=sum(abs(v)*X**j*s**(i-4) for (i,j),v in P.items() if i>=5)+4*M*(X+3*s)*E*s+M*H+M*7*E*Q(26,N*N)
    out={
        'fsecond':Q(8,21)-Q(2*N,2*N+1)<-Q(61,100),
        'gap_lower':Q(61,100)*(1-Q(61,200*(N+2)))>=Q(3,5),
        'gap_upper':Q(1,N)+Q(1,N*N)<=s*s,
        'fthird':Q(160,7)+3<26,
        'fourth_cumulant':Q(16*8,4*7**2)==Q(32,49),
        'leading':{k:v for k,v in P.items() if k[0]<=4}=={(4,0):3,(4,2):-6,(4,4):1},
        'negative_witnesses':3*s<1,
        'sign_zero':errors['0']<3,
        'sign_inner':errors['7/4']<Q(1535,256),
        'sign_outer':errors['3']<30,
    }
    return out,errors

if __name__=='__main__':
    import json
    a,b=checks(); print(json.dumps({'checks':a,'bounds':{k:str(v) for k,v in b.items()},'approx':{k:float(v) for k,v in b.items()}},indent=2)); assert all(a.values())
