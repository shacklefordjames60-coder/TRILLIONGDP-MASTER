"""JS-131–140: adaptive symbolic discovery and local authenticated certificates."""
import hashlib
import hmac
import json
from collections import Counter
from learned_language import hypotheses, prediction, pin, receive_learned


def typed(value):
    if type(value) not in (bool, int) or abs(value)>10**9:
        raise ValueError('invalid denotation')
    return type(value).__name__, value

# 131: fixed, inspectable probe vocabulary; no hidden or executable channel.
PROBES = [[op,['u1',a],['u1',b]] for op in ('a1','a2','a3','c1','c2')
          for a,b in ((3,2),(2,2),(1,3),(-2,3))]

# 132–133: partition hypotheses and minimize worst remaining ambiguity.
def partition(wire, candidates):
    return Counter(typed(prediction(wire,m)) for m in candidates)


def choose(candidates):
    if len(candidates)<2: return None
    q=min(PROBES,key=lambda w:max(partition(w,candidates).values()))
    return q if max(partition(q,candidates).values())<len(candidates) else None

# 134–135: bounded adaptive discovery and explicit abstention.
def discover(oracle, budget=8):
    if type(budget) is not int or not 0<=budget<=8: raise ValueError('budget')
    candidates=list(hypotheses()); observations=[]
    for _ in range(budget):
        q=choose(candidates)
        if q is None: break
        y=oracle(json.loads(json.dumps(q))); target=typed(y)
        observations.append([q,y])
        candidates=[m for m in candidates if typed(prediction(q,m))==target]
        if len(candidates)<=1: break
    return {'observations':observations,'mapping':candidates[0] if len(candidates)==1 else None,
            'status':'UNIQUE' if len(candidates)==1 else 'AMBIGUOUS' if candidates else 'INCONSISTENT',
            'executionAuthorized':False}

# 136: independent probe evaluator (does not use the inherited evaluator).
def direct_probe(w,m):
    if w not in PROBES: raise ValueError('unapproved probe')
    op=m[w[0]]; a,b=w[1][1],w[2][1]
    if op=='ADD': return a+b
    if op=='SUB': return a-b
    if op=='MUL': return a*b
    if op=='EQ': return a==b
    if op=='LT': return a<b
    raise ValueError('operation')

# 137: independently replay the evidence against every allowed mapping.
def verify_certificate(cert):
    try:
        if type(cert) is not dict or set(cert)!={'observations','mapping','status','executionAuthorized'}: return False
        if cert['status']!='UNIQUE' or cert['executionAuthorized'] is not False: return False
        obs=cert['observations']
        if type(obs) is not list or not 1<=len(obs)<=8: return False
        if any(type(r) is not list or len(r)!=2 or r[0] not in PROBES for r in obs): return False
        candidates=[m for m in hypotheses() if all(typed(direct_probe(w,m))==typed(y) for w,y in obs)]
        return len(candidates)==1 and candidates[0]==cert['mapping']
    except (ValueError,TypeError,KeyError): return False

# 138: authenticated certificate binds expected challenge and sender context.
def seal(cert,key,sender,receiver,challenge):
    if type(key) is not bytes or len(key)!=32: raise ValueError('key')
    if any(type(x) is not str or not 1<=len(x)<=128 for x in (sender,receiver,challenge)): raise ValueError('context')
    if not verify_certificate(cert): raise ValueError('certificate')
    body=json.dumps(['JNP10',sender,receiver,challenge,cert],sort_keys=True,separators=(',',':')).encode()
    return {'body':body.decode(),'mac':hmac.new(key,body,hashlib.sha256).hexdigest()}

# 139: one-time local challenge, pinned codebook, authenticated sender.
class Gate:
    def __init__(self,key,sender,receiver,challenge,expected_pin):
        self.key=key; self.context=(sender,receiver,challenge); self.expected=expected_pin; self.used=False
    def accept(self,packet):
        if self.used: raise ValueError('challenge consumed')
        if type(packet) is not dict or set(packet)!={'body','mac'} or type(packet['body']) is not str or len(packet['body'])>16384: raise ValueError('envelope')
        try: data=json.loads(packet['body'])
        except (ValueError,RecursionError) as e: raise ValueError('envelope') from e
        if type(data) is not list or len(data)!=5 or data[:4]!=['JNP10',*self.context]: raise ValueError('context')
        cert=data[4]
        expected=seal(cert,self.key,*self.context)
        if type(packet['mac']) is not str or not packet['mac'].isascii() or expected['body']!=packet['body'] or not hmac.compare_digest(expected['mac'],packet['mac']) or pin(cert['mapping'])!=self.expected: raise ValueError('authentication or pin')
        self.used=True
        return {'status':'UNIQUE','remaining':1,'mapping':cert['mapping'],'executionAuthorized':False}

# 140: locally verified semantic exchange.
def exchange(wire,packet,gate):
    learned=gate.accept(packet)
    return receive_learned(wire,learned,gate.expected)
