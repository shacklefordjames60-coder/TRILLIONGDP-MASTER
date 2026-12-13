// JShackleford. Generic reference; no deployment or execution authority.
import { createHash, createPublicKey, verify } from 'node:crypto';
import { dependencies, resolve, verifyManifest, manifestBytes } from './dual_sync13.mjs';
export { resolve, verifyManifest };
export const STANDARD = Object.freeze({
  interval:'JMIE_INTERVAL_RISK', gram:'JMIE_GRAM_TOEPLITZ', spectral:'JMIE_SPECTRAL_ANALYSIS',
  precision:'JMIE_ADAPTIVE_PRECISION', residual:'JMIE_RESIDUAL_BOUNDS', convergence:'JMIE_EVIDENCE_CONVERGENCE',
  merkle:'MERKLE_EVIDENCE_REGISTRY', deployment:'JIPDE_SIGNED_DEPLOYMENT', replay:'JIPDE_HA_REPLAY_PROTECTION',
  governance:'G0_G7_GOVERNANCE', policy:'DUAL_ADMIN_POLICY_EDITOR', provenance:'PROVENANCE_DAG',
  watchdog:'WATCHDOG_THRESHOLDS', voice:'VOICE_SENTINEL', accessibility:'INTERACTION_ACCESSIBILITY', navigation:'RESPONSIVE_NAVIGATION'
});
const hex = x => typeof x==='string' && /^[a-f0-9]{64}$/.test(x);
const id = x => typeof x==='string' && /^[A-Za-z0-9_.:-]{1,128}$/.test(x);
const uint = x => Number.isSafeInteger(x) && x>=0;
export const sha = x => createHash('sha256').update(x).digest('hex');
const bytes = (domain, fields) => Buffer.from(domain+'\0'+JSON.stringify(fields));

// Reports must already have been authenticated by a trusted ingestion service.
export function compareRegression(a,b,required) {
  if (!a || !b || !id(a.appId) || !id(b.appId) || a.appId===b.appId ||
      !hex(a.release) || !hex(b.release) || !hex(a.contract) || a.contract!==b.contract ||
      !Array.isArray(required) || !required.length || required.some(x=>!id(x)) ||
      new Set(required).size!==required.length) return 'UNKNOWN';
  const index = r => {
    if (!Array.isArray(r.tests)) throw Error('INVALID_TESTS');
    const out=new Map();
    for (const row of r.tests) {
      if (!row || !id(row.id) || out.has(row.id) || !['PASS','FAIL','SKIP'].includes(row.status)) throw Error('INVALID_TEST');
      out.set(row.id,row.status);
    }
    return out;
  };
  try {
    const x=index(a), y=index(b);
    if (required.some(k=>x.get(k)==='FAIL'||y.get(k)==='FAIL')) return 'REGRESSION';
    return required.every(k=>x.get(k)==='PASS'&&y.get(k)==='PASS')?'PARITY':'INCOMPLETE';
  } catch { return 'UNKNOWN'; }
}

// Trusted entitlement is supplied by the private JIPDE service, never a client.
export function portReview(manifest, signature, trust, target, capability, entitlement) {
  try {
    if (!id(target) || !Object.hasOwn(STANDARD,capability) || target===manifest.appId ||
        trust.audience!==target || !verifyManifest(manifest,signature,trust) ||
        entitlement?.verified!==true || entitlement.source!==manifest.appId ||
        entitlement.target!==target || entitlement.release!==manifest.release ||
        entitlement.capability!==capability || !uint(entitlement.expiresAt) ||
        entitlement.expiresAt<=trust.now || entitlement.revoked!==false ||
        entitlement.manifestHash!==sha(manifestBytes(manifest))) return 'DENY';
    return manifest.capabilities.some(r=>r[0]===capability&&r[1]==='VERIFIED')?'REVIEW_ONLY':'DENY';
  } catch { return 'DENY'; }
}

// Pure CAS planning: database adapter must atomically check revision/generation,
// consume approval, update pointer and persist receipt. No side effects here.
export function patchPlan(state, patch, approval) {
  if (!state || !patch || !id(state.appId) || !id(state.generation) || !uint(state.revision) ||
      state.revision===Number.MAX_SAFE_INTEGER || !hex(state.release) ||
      patch.appId!==state.appId || patch.generation!==state.generation ||
      patch.expectedRevision!==state.revision || patch.from!==state.release ||
      !hex(patch.to) || patch.to===patch.from || !id(patch.id) ||
      approval?.verified!==true || approval.patchHash!==sha(bytes('OMEGA-PATCH/v1',[
        patch.id,patch.appId,patch.generation,patch.expectedRevision,patch.from,patch.to
      ]))) return null;
  return Object.freeze({appId:state.appId,generation:state.generation,patchId:patch.id,
    expectedRevision:state.revision,revision:state.revision+1,from:patch.from,to:patch.to});
}
export function rollbackRequest(state, receipt, newId) {
  if (!state || !receipt || !id(newId) || newId===receipt.patchId ||
      state.appId!==receipt.appId || state.generation!==receipt.generation ||
      state.revision!==receipt.revision || state.release!==receipt.to || !hex(receipt.from)) return null;
  return {id:newId,appId:state.appId,generation:state.generation,
    expectedRevision:state.revision,from:state.release,to:receipt.from};
}

// Bounded certification statement; trust registry must establish independence.
export function certificateBytes(c) {
  if (!c || !id(c.appId) || !id(c.evaluator) || !id(c.scope) || !hex(c.release) ||
      !hex(c.evidence) || !hex(c.method) || !uint(c.issuedAt) || !uint(c.expiresAt) ||
      c.expiresAt<=c.issuedAt || c.scope==='RH_PROOF' || c.scope==='GRH_PROOF' ||
      !['PASS','FAIL','UNKNOWN'].includes(c.result)) throw Error('INVALID_CERTIFICATE');
  return bytes('OMEGA-BOUNDED-CERT/v1',[c.appId,c.evaluator,c.scope,c.release,c.evidence,c.method,c.issuedAt,c.expiresAt,c.result]);
}
export function verifyCertificate(c, signature, trust) {
  try {
    const payload=certificateBytes(c);
    if (!trust || trust.independent!==true || trust.revoked!==false || !uint(trust.now) ||
        c.appId!==trust.appId || c.evaluator!==trust.evaluator || c.scope!==trust.scope ||
        c.release!==trust.release || c.evidence!==trust.evidence || c.method!==trust.method ||
        c.issuedAt>trust.now || c.expiresAt<=trust.now || !Buffer.isBuffer(signature) || signature.length!==64) return 'UNKNOWN';
    const key=createPublicKey(trust.publicKeyPem);
    if (key.asymmetricKeyType!=='ed25519' || !verify(null,payload,key,signature)) return 'UNKNOWN';
    return c.result;
  } catch { return 'UNKNOWN'; }
}

// Expected inventory must come from an authenticated immutable release manifest.
export function verifyArtifacts(expected, actual) {
  if (!(expected instanceof Map) || !(actual instanceof Map) || !expected.size || expected.size!==actual.size) return false;
  for (const [path,digest] of expected) {
    if (typeof path!=='string' || !path || !hex(digest) || !Buffer.isBuffer(actual.get(path)) || sha(actual.get(path))!==digest) return false;
  }
  return true;
}
export function standardOrder(requested) {
  return resolve(requested).map(key=>({key,capability:STANDARD[key],requires:[...dependencies[key]]}));
}
