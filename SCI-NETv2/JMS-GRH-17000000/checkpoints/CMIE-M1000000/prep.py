import json,sys,pathlib,hashlib
from numpy.polynomial.hermite_e import hermeroots
P=pathlib.Path(__file__).parent.parent/'CMIE-M110259'
for g in (512,640):
 f=P/f'grid{g}.json'; a=json.loads(f.read_text());
 with open(f'grid{g}.txt','w') as out:
  out.write(str(len(a['moments']))+'\n');out.writelines(' '.join(str(x) for p in r for x in p)+'\n' for r in a['moments'])
for d in range(2,19):
 r=hermeroots([0]*d+[1]); xs=[r[0]-1]+[(a+b)/2 for a,b in zip(r,r[1:])]+[r[-1]+1];pathlib.Path(f'points{d}.txt').write_text(' '.join(map(str,xs))+'\n')
