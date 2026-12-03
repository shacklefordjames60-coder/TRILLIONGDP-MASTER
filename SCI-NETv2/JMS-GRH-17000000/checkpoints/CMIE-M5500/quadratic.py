"""Exact interval replay for quadratic Bernstein energy; conditional on input enclosures."""
import hashlib
import json
from fractions import Fraction as Q
from math import comb


def triangle(data, bits=4096):
    if data['scale'] != 32 or type(bits) is not int or bits < 32:
        raise ValueError('input scope')
    scale = 1 << bits
    first = []
    for k, (a, b) in enumerate(data['scaled_power_sums']):
        a, b = Q(a)/2**(k+1), Q(b)/2**(k+1)
        if a > b:
            raise ValueError('reversed interval')
        first.append(((a*scale).__floor__(), (b*scale).__ceil__()))
    if not first:
        raise ValueError('empty moments')
    return differences(first), scale


def differences(first):
    rows = [list(first)]
    while len(rows[-1]) > 1:
        rows.append([(a-d,b-c) for (a,b),(c,d) in zip(rows[-1], rows[-1][1:])])
    return rows


def square(a,b):
    if a>b:
        raise ValueError('reversed interval')
    return (0 if a<=0<=b else min(a*a,b*b), max(a*a,b*b))


def energies(data,bits=4096):
    rows, scale = triangle(data,bits)
    out=[]
    for n in range(len(rows)):
        low=high=0
        for k in range(n+1):
            a,b=rows[n-k][k]
            l,h=square(a,b)
            c=comb(n,k)**2
            low+=c*l; high+=c*h
        out.append((low,high))
    return out,scale**2


def report(data,bits=4096):
    e,s=energies(data,bits)
    d=differences(e)
    packed=json.dumps([[hex(a),hex(b)] for a,b in e],separators=(',',':')).encode()
    return dict(degrees=len(e), energy_interval_sha256=hashlib.sha256(packed).hexdigest(),
        scale_bits=2*bits, positive_energy=sum(a>0 for a,b in e),
        decreasing=sum(a>0 for a,b in d[1]) if len(e)>1 else 0,
        all_differences_positive=sum(a>0 for row in d for a,b in row),
        all_differences_negative=sum(b<0 for row in d for a,b in row),
        inconclusive=sum(a<=0<=b for row in d for a,b in row),
        by_order=[dict(order=r,positive=sum(a>0 for a,b in row),negative=sum(b<0 for a,b in row),inconclusive=sum(a<=0<=b for a,b in row)) for r,row in enumerate(d)],
        energy_samples=[dict(n=n,lower=float(Q(e[n][0],s)),upper=float(Q(e[n][1],s))) for n in sorted(set([0,len(e)//4,len(e)//2,3*len(e)//4,len(e)-1]))])


if __name__=='__main__':
    import sys
    with open(sys.argv[1]) as f: data=json.load(f)
    print(json.dumps(report(data),indent=2))
