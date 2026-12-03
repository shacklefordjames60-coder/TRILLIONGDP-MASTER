"""Directed integer Bernstein-row verification and exact geometric bounds."""
from fractions import Fraction as Q
from math import comb
import json


def bounds(height):
    t=Q(height)
    if t<=4: raise ValueError('height must exceed four')
    return 1+8/(t*t*(t*t-16))


def height_allowed(a,growth):
    a,g=Q(a),Q(growth)
    if a<=4 or g<=1: raise ValueError('domain')
    return (g-1)*a*a*(a*a-16)<=8


def rows(data,bits=4096):
    if data['scale']!=32 or type(bits) is not int or bits<32:
        raise ValueError('input scope')
    scale=1<<bits
    old=[]
    for k,(a,b) in enumerate(data['scaled_power_sums']):
        a,b=Q(a)/2**(k+1),Q(b)/2**(k+1)
        if a>b: raise ValueError('reversed enclosure')
        old.append(((scale*a).__floor__(),(scale*b).__ceil__()))
    # D_(k,0)=h_k; D_(k,r+1)=D_(k,r)-D_(k+1,r).
    diff=[old]
    while len(diff[-1])>1:
        x=diff[-1]
        diff.append([(a-d,b-c) for (a,b),(c,d) in zip(x,x[1:])])
    out=[]
    for n in range(len(old)):
        row=[diff[n-k][k] for k in range(n+1)]
        lo=sum(comb(n,k)*a for k,(a,b) in enumerate(row))
        hi=sum(comb(n,k)*b for k,(a,b) in enumerate(row))
        vlo=sum(comb(n,k)*(0 if a<=0<=b else min(abs(a),abs(b))) for k,(a,b) in enumerate(row))
        vhi=sum(comb(n,k)*max(abs(a),abs(b)) for k,(a,b) in enumerate(row))
        if not lo<=old[0][0]<=old[0][1]<=hi:
            raise ValueError('signed mass not enclosed')
        out.append({'degree':n,'positive':sum(a>0 for a,b in row),
                    'negative':sum(b<0 for a,b in row),
                    'inconclusive':sum(a<=0<=b for a,b in row),
                    'variation_equals_mass':all(a>=0 for a,b in row),
                    'variation_lower':str(Q(vlo,scale)),
                    'variation_upper':str(Q(vhi,scale))})
    return out


if __name__=='__main__':
    import sys
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    with open(sys.argv[1]) as f:data=json.load(f)
    print(json.dumps(rows(data),indent=2))


def probe_excess(a,b,m):
    """Exact |1-x+x*z_m|^2-1, z_m=(m+i)/(m-i)."""
    a,b=Q(a),Q(b)
    if a<=4 or abs(b)>Q(1,2) or type(m) is not int or m<1:
        raise ValueError('probe domain')
    return 64*(16-a*a+b*b+2*m*a*b)/((a*a+b*b)**2*(m*m+1))


def safe_probe(height,m):
    t=Q(height)
    if t<=4 or type(m) is not int or m<1:raise ValueError('domain')
    # For a>=T, a^2-ma-65/4 is increasing if 2T>=m.
    return 2*t>=m and t*t-m*t-Q(65,4)>=0
