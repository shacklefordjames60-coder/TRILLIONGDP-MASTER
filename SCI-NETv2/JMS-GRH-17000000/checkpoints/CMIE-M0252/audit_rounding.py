"""Static audit of explicit interval construction; targeted executable defect tests."""
import ast, json, importlib.util, math, sys
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256

def load(p):
 spec=importlib.util.spec_from_file_location('legacy_'+p.parent.name.replace('-','_'),p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def fixed_upper(self,x,y=None):
 if isinstance(x,self.__class__):
  if y is not None:raise ValueError('ambiguous copy')
  self.lo,self.hi=x.lo,x.hi;return
 if y is not None and Q(x)>Q(y):raise ValueError('reversed endpoints')
 v=float(x);self.lo=self.hi=v
 if isinstance(x,(str,Q,int)):
  q=Q(x);self.lo=math.nextafter(v,-math.inf) if Q(v)>q else v;self.hi=math.nextafter(v,math.inf) if Q(v)<q else v
 if y is not None:
  self.hi=float(y)
  if isinstance(y,(str,Q,int)) and Q(self.hi)<Q(y):self.hi=math.nextafter(self.hi,math.inf)
 if not math.isfinite(self.lo) or not math.isfinite(self.hi) or self.lo>self.hi:raise ValueError('invalid interval')

def audit(root):
 rows=[];defects=[]
 for v,f in [('0234','backend.py'),('0235','backend.py'),('0250','base.py')]:
  p=root/f'CMIE-M{v}'/f;m=load(p);legacy=m.I.__init__
  bad=[str(x) for x in (Q(1,3),Q(1,10),Q(2,7),Q(-1,10)) if Q(m.I(-1,x).hi)<x]
  m.I.__init__=fixed_upper
  corrected=all(Q(m.I(-1,x).hi)>=x for x in (Q(1,3),Q(1,10),Q(2,7),Q(-1,10)))
  defects.append({'module':str(p.relative_to(root)),'inward_examples':bad,'patched_examples_enclosed':corrected})
  m.I.__init__=legacy
  for q in sorted(p.parent.glob('*.py')):
   src=q.read_text();tree=ast.parse(src)
   for node in ast.walk(tree):
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='I' and len(node.args)==2:
     expr=ast.unparse(node.args[1]);rows.append({'file':str(q.relative_to(root)),'sha256':sha256(q.read_bytes()).hexdigest(),'line':node.lineno,'upper_expression':expr,'review':'already rounded float or exact integer 0/1' if (expr.endswith('.hi') or expr in ('1','err','self.err','e.err','tail(k).hi') or expr.startswith(('up(','tr(','pi(','min(','-a.lo'))) else 'inspect'})
 return {'files_audited':sorted(set(r['file'] for r in rows)),'call_sites':rows,'defect_reproductions':defects,'scope':'static production top-level Python call sites; no claim of exhaustive runtime exposure or whole-backend qualification'}
if __name__=='__main__':print(json.dumps(audit(Path(sys.argv[1] if len(sys.argv)>1 else '..')),indent=2))
