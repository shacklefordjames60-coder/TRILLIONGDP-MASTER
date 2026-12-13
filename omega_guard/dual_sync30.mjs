// JShackleford — reference assurance layer; no external execution authority.
import {createPublicKey, verify} from 'node:crypto';
import {sha, certificateBytes, verifyCertificate, verifyArtifacts, STANDARD} from './dual_sync20.mjs';
import {verifyManifest} from './dual_sync13.mjs';
const id=x=>typeof x==='string'&&/^[A-Za-z0-9_.:-]{1,128}$/.test(x);
const hex=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);
const uint=x=>Number.isSafeInteger(x)&&x>=0;
const bytes=(domain,fields)=>Buffer.from(domain+'\0'+JSON.stringify(fields));
const SCOPES=Object.freeze(['FINITE_INTERVAL_REGRESSION','FINITE_MATRIX_REGRESSION','EVIDENCE_INTEGRITY','CAPABILITY_REGRESSION']);
export function evaluatorResult(c,sig,trust) {
  if (!c||!trust||!SCOPES.includes(c.scope)||!id(trust.producer)||trust.producer===c.evaluator||
      !uint(trust.now)||!uint(c.issuedAt)||!uint(c.expiresAt)||c.expiresAt-c.issuedAt>86400) return 'UNKNOWN';
  return verifyCertificate(c,sig,trust);
}
// Adapter must fence generation, check current evaluator roles/revocation, and commit
// a unique append-only record before resolving. Unknown commit is never retried.
export async function registerCertificate(manager,c,sig,generation) {
  try {
    c=Object.freeze({...c}); sig=Buffer.from(sig);
    if(!id(generation)||!id(c.appId)||!id(c.evaluator)) return 'HELD';
    return await manager.withFencedTransaction(c.appId,generation,async tx=>{
      const trust=await tx.evaluatorTrust(c);
      const result=evaluatorResult(c,sig,trust);
      if(result==='UNKNOWN')return 'HELD';
      const digest=sha(certificateBytes(c));
      const outcome=await tx.appendCertificate({appId:c.appId,generation,digest,certificate:c,signature:sig.toString('hex')});
      return outcome==='NEW'?'RECORDED':outcome==='EXISTS'?'ALREADY_RECORDED':'HELD';
    });
  } catch{return 'HELD';}
}
export function provenanceHash(n) {
  if(!n||!hex(n.payload)||!id(n.kind)||!Array.isArray(n.parents)||n.parents.length>64||
     !Array.from(n.parents).every(hex)||new Set(n.parents).size!==n.parents.length)throw Error('INVALID_NODE');
  return sha(bytes('OMEGA-PROVENANCE/v1',[n.kind,n.payload,[...n.parents].sort()]));
}
// Nodes in topological order; all supplied nodes must be ancestors of root.
export function verifyProvenance(nodes,root) {
  try{
    if(!hex(root)||!Array.isArray(nodes)||!nodes.length||nodes.length>4096)return false;
    const seen=new Map();
    for(const n of nodes){if(n.hash!==provenanceHash(n)||seen.has(n.hash)||!n.parents.every(p=>seen.has(p)))return false;seen.set(n.hash,n);}
    const pending=[root], reachable=new Set();
    while(pending.length){const h=pending.pop();if(reachable.has(h))continue;const n=seen.get(h);if(!n)return false;reachable.add(h);pending.push(...n.parents);}
    return reachable.size===seen.size;
  }catch{return false;}
}
export function releaseBytes(m){
  if(!m||!id(m.appId)||!hex(m.release)||!hex(m.provenance)||!Array.isArray(m.files)||!m.files.length||m.files.length>4096)throw Error('INVALID_RELEASE');
  const seen=new Set();
  const rows=Array.from(m.files,r=>{if(!Array.isArray(r)||r.length!==2||typeof r[0]!=='string'||r[0].length>512||
    !r[0].split('/').every(p=>/^[A-Za-z0-9_.-]+$/.test(p)&&p!=='.'&&p!=='..')||!hex(r[1])||seen.has(r[0]))throw Error('INVALID_FILE');seen.add(r[0]);return [...r];});
  rows.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
  return bytes('OMEGA-RELEASE/v1',[m.appId,m.release,m.provenance,rows]);
}
export function verifyRelease(m,sig,trust,actual,nodes){
  try{
    const data=releaseBytes(m);
    if(!trust||trust.revoked!==false||m.appId!==trust.appId||m.release!==trust.release||!Buffer.isBuffer(sig)||sig.length!==64)return false;
    const key=createPublicKey(trust.publicKeyPem);
    return key.asymmetricKeyType==='ed25519'&&verify(null,data,key,sig)&&verifyArtifacts(new Map(m.files),actual)&&verifyProvenance(nodes,m.provenance);
  }catch{return false;}
}
// Trusted registry and approval objects are server-side only. No URLs, keys or network calls.
export function pluginPlan(r,body,registry,approval,now){
  try{
    if(!r||![r.appId,r.tenant,r.generation,r.provider,r.operation].every(id)||!hex(r.release)||!Buffer.isBuffer(body)||body.length>1048576||!uint(now)||!uint(r.maxUnits)||r.maxUnits===0)return null;
    if(!registry||registry.enabled!==true||registry.revoked!==false||registry.appId!==r.appId||registry.tenant!==r.tenant||registry.provider!==r.provider||!id(registry.credentialRef)||!Array.isArray(registry.operations)||!registry.operations.includes(r.operation)||!uint(registry.maxUnits)||r.maxUnits>registry.maxUnits)return null;
    const requestHash=sha(bytes('OMEGA-PLUGIN/v1',[r.appId,r.tenant,r.generation,r.release,r.provider,r.operation,r.maxUnits,sha(body),registry.credentialRef]));
    if(approval?.verified!==true||approval.requestHash!==requestHash||!uint(approval.expiresAt)||approval.expiresAt<=now)return null;
    return Object.freeze({requestHash,credentialRef:registry.credentialRef,disposition:'REVIEW_ONLY'});
  }catch{return null;}
}
export function watchdog(sample,limits,now){
  const fields=['latencyMs','errorPpm','units'];
  if(!sample||!limits||!uint(now)||!uint(sample.at)||!uint(limits.maxAge)||sample.at>now||now-sample.at>limits.maxAge||!fields.every(k=>uint(sample[k])&&uint(limits[k])))return 'HALT_UNKNOWN';
  return fields.some(k=>sample[k]>limits[k])?'HALT_LIMIT':'WITHIN_LIMITS';
}
export function discrepancy(a,b){
  try {
  if(!a||!b||a.manifest?.appId===b.manifest?.appId||!verifyManifest(a.manifest,a.signature,a.trust)||!verifyManifest(b.manifest,b.signature,b.trust)||a.manifest.audience!==b.manifest.appId||b.manifest.audience!==a.manifest.appId)return null;
  const index=m=>new Map(m.capabilities.map(r=>[r[0],r[1]]));
  const x=index(a.manifest),y=index(b.manifest);
  return Object.keys(STANDARD).map(k=>{const left=x.get(k)??'UNKNOWN',right=y.get(k)??'UNKNOWN';return {capability:STANDARD[k],left,right,status:left==='UNKNOWN'||right==='UNKNOWN'?'AUDIT':left!==right?'DIFFERENCE':left==='VERIFIED'?'MATCH_DECLARED':'BOTH_NEED_REVIEW'};});
  }catch{return null;}
}
// Attestations must be authenticated by trusted internal services, not clients.
export function assurance30(s,now){
  if(!s||!uint(now)||!hex(s.requestHash)||!id(s.appId)||!id(s.generation)||!hex(s.release)||!Array.isArray(s.attestations)||s.attestations.length!==7)return 'HELD';
  const required=new Set(['JIPDE','JMIE','GOVERNANCE','HUMAN','SAFETY','RELEASE','WATCHDOG']);
  for(const a of s.attestations){if(!a||!required.delete(a.kind)||a.passed!==true||!uint(a.expiresAt)||a.expiresAt<=now||!uint(a.issuedAt)||a.issuedAt>now||a.expiresAt-a.issuedAt>300||a.appId!==s.appId||a.generation!==s.generation||a.release!==s.release||a.requestHash!==s.requestHash)return 'HELD';}
  return !required.size&&Array.isArray(s.gates)&&s.gates.length===8&&Array.from(s.gates).every(x=>x===true)&&s.watchdog==='WITHIN_LIMITS'&&s.simulation===false&&s.emergencyStop===false?'REVIEW_ELIGIBLE_NOT_EXECUTED':'HELD';
}
