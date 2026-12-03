#!/usr/bin/env python3
"""M0.159 JSON registry companion. POSIX synthetic fixtures only.
Incompatible v2 format; never imports or migrates v1 evidence automatically.
No gate approval, production certification, or signature authentication.
"""
from __future__ import annotations
import argparse, copy, fcntl, hashlib, json, os, stat, tempfile
from contextlib import contextmanager
from pathlib import Path

SCHEMA = 'JMS-GRH/synthetic-json-registry/v2'
MAX_BYTES = 16 * 1024 * 1024
MAX_ENTRIES = 4096
ZERO = '0'*64

class RegistryError(ValueError): pass

def require(ok, message):
    if not ok: raise RegistryError(message)

def is_hash(x):
    return type(x) is str and len(x)==64 and all(c in '0123456789abcdef' for c in x)

def validate(x, depth=0):
    require(depth <= 40, 'JSON nesting limit')
    if x is None or type(x) is bool: return
    if type(x) is str:
        require(not any(0xD800 <= ord(c) <= 0xDFFF for c in x),
                'non-scalar Unicode code point')
        return
    if type(x) is int:
        require(-(2**63)<=x<2**63, 'integer outside signed 64-bit range'); return
    if type(x) is list:
        for y in x: validate(y,depth+1)
    elif type(x) is dict:
        for k,y in x.items():
            require(type(k) is str,'non-string key')
            validate(k,depth)
            validate(y,depth+1)
    else: raise RegistryError('unsupported persisted type')

def canonical_bytes(x):
    validate(x)
    return json.dumps(x,sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False).encode('ascii')

def digest(tag,x):
    return hashlib.sha256(b'JMS-GRH/JSON/v2\0'+tag.encode('ascii')+b'\0'+canonical_bytes(x)).hexdigest()

def unique(pairs):
    result={}
    for k,v in pairs:
        require(k not in result,'duplicate JSON key'); result[k]=v
    return result

def read_json(path):
    # O_NOFOLLOW prevents final-component symlink traversal. Parent directory
    # must be controlled by the operator; this is not a hostile-filesystem sandbox.
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,'rb') as f:
        require(stat.S_ISREG(os.fstat(f.fileno()).st_mode),'not a regular file')
        raw=f.read(MAX_BYTES+1)
    require(len(raw)<=MAX_BYTES,'file limit')
    obj=json.loads(raw.decode('utf-8'),object_pairs_hook=unique)
    validate(obj); return obj

def leaf(entry): return digest('leaf',[entry['key'],entry['entry_hash']])
def node(a,b): return digest('node',[a,b])
def root_wrap(n,h): return digest('root',[n,h])
def merkle(leaves,index=None):
    level=list(leaves); n=len(level); path=[]
    require(all(is_hash(h) for h in level),'bad leaf')
    if index is not None: require(type(index) is int and 0<=index<n,'bad index')
    i=index
    while len(level)>1:
        if len(level)%2: level.append(level[-1])
        if i is not None: path.append(level[i^1]); i//=2
        level=[node(level[j],level[j+1]) for j in range(0,len(level),2)]
    return root_wrap(n,level[0] if level else digest('empty',None)),path

def make_entry(key,value,producer):
    require(type(key) is str and key.startswith('SYNTHETIC_FIXTURE:') and len(key)>18,'synthetic key required')
    require(type(producer) is str and bool(producer.strip()),'producer label required')
    e={'key':key,'value':copy.deepcopy(value),'producer_id':producer,'evidence_class':'SIMULATED'}
    e['entry_hash']=digest('entry',e); return e

def check_entry(e):
    require(type(e) is dict and set(e)=={'key','value','producer_id','evidence_class','entry_hash'},'entry fields')
    require(e==make_entry(e['key'],e['value'],e['producer_id']),'entry mismatch')

def make_snapshot(epoch,parent,entries):
    require(type(epoch) is int and 0<=epoch<2**63 and is_hash(parent),'invalid epoch/parent')
    require(type(entries) is list and len(entries)<=MAX_ENTRIES,'entry limit')
    for e in entries: check_entry(e)
    entries=sorted(copy.deepcopy(entries),key=lambda e:e['key'])
    require(len({e['key'] for e in entries})==len(entries),'duplicate entry key')
    require(epoch==len(entries) and (parent==ZERO)==(epoch==0),'invalid fixture epoch or parent')
    s={'schema':SCHEMA,'epoch':epoch,'parent':parent,'entries':entries,'root':merkle([leaf(e) for e in entries])[0]}
    s['snapshot_hash']=digest('snapshot',s); return s

def check_snapshot(s):
    require(type(s) is dict and set(s)=={'schema','epoch','parent','entries','root','snapshot_hash'},'snapshot fields')
    require(s['schema']==SCHEMA,'schema mismatch')
    require(s==make_snapshot(s['epoch'],s['parent'],s['entries']),'snapshot mismatch')
    return s

def checkpoint(s):
    check_snapshot(s)
    return {'schema':SCHEMA,'epoch':s['epoch'],'root':s['root'],'snapshot_hash':s['snapshot_hash'],'count':len(s['entries'])}

@contextmanager
def lock(path):
    fd=os.open(str(path)+'.lock',os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW|os.O_NONBLOCK,0o600)
    try:
        require(stat.S_ISREG(os.fstat(fd).st_mode),'invalid lock file')
        fcntl.flock(fd,fcntl.LOCK_EX); yield
    finally: os.close(fd)

class SyntheticRegistry:
    def __init__(self,path): self.path=Path(path)
    def load(self): return check_snapshot(read_json(self.path))
    def _write(self,s):
        check_snapshot(s); raw=canonical_bytes(s)+b'\n'; require(len(raw)<=MAX_BYTES,'file limit')
        fd,name=tempfile.mkstemp(dir=self.path.parent,prefix='.fixture-')
        try:
            with os.fdopen(fd,'wb') as f: f.write(raw); f.flush(); os.fsync(f.fileno())
            os.replace(name,self.path)
            d=os.open(self.path.parent,os.O_RDONLY|os.O_DIRECTORY)
            try: os.fsync(d)
            finally: os.close(d)
        finally:
            if os.path.exists(name): os.unlink(name)
    def initialize(self):
        with lock(self.path):
            require(not os.path.lexists(self.path),'already initialized')
            s=make_snapshot(0,ZERO,[]); self._write(s); return checkpoint(s)
    def append(self,key,value,producer,expected_snapshot_hash):
        require(is_hash(expected_snapshot_hash),'expected snapshot hash required')
        e=make_entry(key,value,producer)
        with lock(self.path):
            s=self.load(); require(s['snapshot_hash']==expected_snapshot_hash,'stale snapshot')
            old=next((x for x in s['entries'] if x['key']==key),None)
            if old is not None:
                require(old==e,'conflicting existing key'); return checkpoint(s)
            candidate=make_snapshot(s['epoch']+1,s['snapshot_hash'],s['entries']+[e])
            self._write(candidate); return checkpoint(candidate)
    def proof(self,key):
        s=self.load(); i=next((i for i,e in enumerate(s['entries']) if e['key']==key),None)
        require(i is not None,'missing entry')
        _,path=merkle([leaf(e) for e in s['entries']],i)
        return {'checkpoint':checkpoint(s),'entry':s['entries'][i],'index':i,'path':path}

def verify_proof(proof,expected):
    try:
        require(type(proof) is dict and set(proof)=={'checkpoint','entry','index','path'},'proof fields')
        require(type(expected) is dict and set(expected)=={'schema','epoch','root','snapshot_hash','count'},'checkpoint fields')
        require(expected['schema']==SCHEMA and all(is_hash(expected[k]) for k in ('root','snapshot_hash')),'checkpoint identity')
        require(type(expected['epoch']) is int and type(expected['count']) is int and expected['epoch']==expected['count'],'checkpoint count')
        require(canonical_bytes(proof['checkpoint'])==canonical_bytes(expected),'checkpoint mismatch')
        check_entry(proof['entry']); i=proof['index']; n=expected['count']; path=proof['path']
        require(type(i) is int and 0<=i<n<=MAX_ENTRIES and type(path) is list,'proof index/path')
        h=leaf(proof['entry']); width=n; cursor=0
        while width>1:
            require(cursor<len(path) and is_hash(path[cursor]),'missing/invalid sibling')
            sibling=path[cursor]; cursor+=1
            if i%2==0 and i+1==width: require(sibling==h,'invalid duplicated sibling')
            h=node(sibling,h) if i%2 else node(h,sibling)
            i//=2; width=(width+1)//2
        return cursor==len(path) and root_wrap(n,h)==expected['root']
    except (RegistryError,TypeError,KeyError,ValueError,RecursionError): return False

def audit(path,expected=None):
    try:
        cp=checkpoint(SyntheticRegistry(path).load())
        if expected is not None: require(canonical_bytes(cp)==canonical_bytes(expected),'checkpoint mismatch')
        return {'status':'PASS_UNAUTHENTICATED','checkpoint':cp,'checkpoint_compared':expected is not None,'certified_artifacts':0,'release_authorized':False}
    except (OSError,ValueError,TypeError,KeyError,RecursionError) as e:
        return {'status':'FAIL','reason':str(e),'certified_artifacts':0,'release_authorized':False}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['audit','proof','verify']); p.add_argument('path',type=Path); p.add_argument('--key'); p.add_argument('--checkpoint',type=Path); a=p.parse_args()
    try:
        expected=read_json(a.checkpoint) if a.checkpoint else None
        if a.command=='audit': result=audit(a.path,expected)
        elif a.command=='proof': result={'status':'PASS_UNAUTHENTICATED','proof':SyntheticRegistry(a.path).proof(a.key)}
        else:
            require(expected is not None,'external checkpoint required'); result={'status':'PASS_UNAUTHENTICATED' if verify_proof(read_json(a.path),expected) else 'FAIL'}
    except (OSError,ValueError,TypeError,KeyError,RecursionError) as e: result={'status':'FAIL','reason':str(e)}
    result.update(certified_artifacts=0,release_authorized=False)
    print(json.dumps(result,indent=2)); return int(result['status']=='FAIL')

if __name__=='__main__': raise SystemExit(main())
