from fractions import Fraction as Q
import json

def count(a,b):
 if len(a)<len(b):raise ValueError('scope')
 return sum(max(Q(x[0]),Q(y[0]))<=min(Q(x[1]),Q(y[1])) for x,y in zip(a,b))
def run():
 a=json.load(open('fresh-spectral.json'));b=json.load(open('parent-spectral.json'))
 return {key:{'matched':count(a[key],b[key]),'inherited':len(b[key])} for key in ('moments','scaled_power_sums')}
if __name__=='__main__':print(json.dumps(run(),indent=2))
