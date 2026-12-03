"""Synthetic nonreal-ray witness using outward-rounded dyadic complex arithmetic."""
from fractions import Fraction as Q
from rays import node, complement, envelope

BITS=192
S=1<<BITS


def exact_mul(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c


def power(z,n,mul,one):
    if type(n) is not int or n<0:raise ValueError('exponent')
    y=one
    while n:
        if n&1:y=mul(y,z)
        n//=2
        if n:z=mul(z,z)
    return y


def box(v):
    a=Q(v)*S
    return a.__floor__(),a.__ceil__()


def add(a,b):return a[0]+b[0],a[1]+b[1]


def sub(a,b):return a[0]-b[1],a[1]-b[0]


def mul(a,b):
    v=[x*y for x in a for y in b]
    return min(v)//S,-(-max(v)//S)


def cmul(z,w):
    a,b=z;c,d=w
    return sub(mul(a,c),mul(b,d)),add(mul(a,d),mul(b,c))


def evaluate():
    x=node(105,Q(1,2));p,q,n=686,1,108347
    B=envelope(p,q)
    y=exact_mul(x,power(complement(x),p,exact_mul,(Q(1),Q(0))))
    z=tuple(box(v/B) for v in y)
    w=power(z,n,cmul,((S,S),(0,0)))
    pair=cmul(tuple(box(v) for v in x),w)[0]
    upper=Q(2*pair[1],S)
    # Known real node has normalized ray weight <1/2. The remaining
    # synthetic real tail has total mass <=1/25 and normalized weight <=1.
    real=Q(16,25)
    assert real*(1-real)**p < B/2
    known=Q(1,100);tail=Q(1,25)
    assert real/2**7<known and n>=7
    return {'p':p,'q':q,'n':n,'k':q*n,'r':p*n,
            'pair_normalized_upper':str(upper),
            'total_normalized_upper':str(upper+known+tail),
            'negative':upper+known+tail<0,'synthetic':True,'bits':BITS}


if __name__=='__main__':
    import json
    print(json.dumps(evaluate(),indent=2))
