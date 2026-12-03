"""Replay M0.1650 contour and derive finite bounds using unmodified M0.1501 inputs."""
from pathlib import Path
from fractions import Fraction as Q
import argparse
import json
import os
import sys


def run(parent, slab):
    parent, slab = Path(parent).resolve(), Path(slab).resolve()
    sys.set_int_max_str_digits(0)
    sys.path.insert(0, str(parent))
    import band1400 as b
    from replay import check
    oldcwd = Path.cwd()
    try:
        os.chdir(parent)
        old = b.load('m1501-results.json')
        cp = b.load('checkpoint.json')
        if (cp['checkpoint'], old['height'], old['known_nodes'], old['band']['r_max']) != ('M0.1501',102,109,104620):
            raise ValueError('unexpected parent checkpoint')
        roots, res, _ = b.parent.inputs()
        roots += b.load('parent1400-band.json')['new_brackets']
        roots += old['new_brackets']
        if len(roots) != 109:
            raise ValueError('parent bracket count')
        data = json.loads(slab.read_text())
        rr = check(data)
        if not rr['conditional_complete'] or (data['start'], data['height']) != (102,104):
            raise ValueError('incomplete or wrong slab')
        for a,z in data['brackets']:
            roots.append(dict(index=len(roots)+1,lower=a['t'],upper=z['t'],signs=[a['sign'],z['sign']]))
        prev = Q(0)
        for row in roots:
            lo,hi = Q(row['lower']),Q(row['upper'])
            if not prev<lo<hi<104:
                raise ValueError('root ordering')
            prev=hi
        band=b.band(104,104620,roots,res)
        mass,S=b.mass_for(104,roots,res)
        w=b.wedge(104,band['r_max'],roots,res)
        return dict(height=104,known_nodes=len(roots),replay=rr,band=band,wedge=w,new_brackets=roots[109:],mass_upper=str(mass),mass_display=float(mass),S=str(S),classification='CONDITIONAL_PRODUCER_RESEARCH')
    finally:
        os.chdir(oldcwd)
        sys.path.remove(str(parent))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('parent',help='Extracted M0.1501 directory')
    p.add_argument('--slab',default='contour_attempt/slab-102-104.json')
    p.add_argument('--output',default='new-contour-results.json')
    a=p.parse_args()
    Path(a.output).write_text(json.dumps(run(a.parent,a.slab),indent=2)+'\n')
