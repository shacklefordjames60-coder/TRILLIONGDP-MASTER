import json,sys
from fractions import Fraction as Q
import improved_operator as o, toeplitz as t

def read(p):
 with open(p) as f:return json.load(f)
def run():
 h=o.enclosures(read('fresh-spectral.json'));r=[tuple(map(Q,x)) for x in read('residual-moments.json')['moments']];c=read('centered-60.json')
 for name,values in [('hankel-rank72.json',h),('residual-rank20.json',r)]:
  for v in read(name)['results']:
   w=o.verify(values,v['kind'],v['proposal']);assert w['conditional_pass'] and w['margin_numerators']==v['margin_numerators'];print(name,v['kind'],'PASS',flush=True)
 v=read('toeplitz-rank55.json')[0];w=t.verify(c,v['proposal']);assert w['conditional_pass'] and w['margin_numerators']==v['margin_numerators'];print('Toeplitz rank 55 PASS',flush=True)
if __name__=='__main__':run()
