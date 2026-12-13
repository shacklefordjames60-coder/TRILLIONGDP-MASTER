// JShackleford: generic capability assurance reference; not runtime authorization.
import { verify, createPublicKey } from 'node:crypto';

export const dependencies = Object.freeze({
  interval: [], gram: [], spectral: [], precision: [], residual: ['interval'],
  convergence: ['interval'], merkle: [], deployment: [],
  replay: ['deployment'], governance: ['residual', 'convergence', 'replay'],
  policy: ['governance'], provenance: ['merkle'], watchdog: ['governance'],
  voice: ['governance'], accessibility: [], navigation: ['accessibility']
});
for (const value of Object.values(dependencies)) Object.freeze(value);

export function resolve(requested, graph = dependencies) {
  const active = new Set(), done = new Set(), order = [];
  function visit(id) {
    if (!Object.hasOwn(graph, id)) throw Error('UNKNOWN_DEPENDENCY');
    if (active.has(id)) throw Error('DEPENDENCY_CYCLE');
    if (done.has(id)) return;
    active.add(id);
    for (const dep of graph[id]) visit(dep);
    active.delete(id); done.add(id); order.push(id);
  }
  for (const id of requested) visit(id);
  return order;
}

const hex = /^[a-f0-9]{64}$/;
const id = /^[A-Za-z0-9_.:-]{1,128}$/;
const integer = x => Number.isSafeInteger(x) && x >= 0;
export function manifestBytes(m) {
  if (!m || m.schema !== 1 || !id.test(m.appId) || typeof m.appId !== 'string' ||
      !id.test(m.audience) || typeof m.audience !== 'string' ||
      typeof m.release !== 'string' || !hex.test(m.release) ||
      !integer(m.revision) || !integer(m.issuedAt) || !integer(m.expiresAt) ||
      m.expiresAt <= m.issuedAt || !Array.isArray(m.capabilities) ||
      m.capabilities.length > Object.keys(dependencies).length) throw Error('INVALID_MANIFEST');
  const seen = new Set();
  const rows = m.capabilities.map(r => {
    if (!Array.isArray(r) || r.length !== 3 || typeof r[0] !== 'string' ||
        !Object.hasOwn(dependencies,r[0]) || seen.has(r[0]) ||
        !['VERIFIED','MISSING','DEFECTIVE','UNKNOWN'].includes(r[1]) ||
        typeof r[2] !== 'string' || !hex.test(r[2])) throw Error('INVALID_CAPABILITY');
    seen.add(r[0]); return [...r];
  }).sort((a,b) => a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0);
  return Buffer.from('OMEGA-CAPABILITIES/v1\0' + JSON.stringify([
    m.schema,m.appId,m.audience,m.release,m.revision,m.issuedAt,m.expiresAt,rows
  ]));
}

export function verifyManifest(m, signature, trusted) {
  try {
    const bytes = manifestBytes(m);
    if (!trusted || trusted.revoked !== false || !integer(trusted.now) ||
        !integer(trusted.minRevision) || m.appId !== trusted.appId ||
        m.audience !== trusted.audience || m.release !== trusted.release ||
        m.revision < trusted.minRevision || m.issuedAt > trusted.now ||
        m.expiresAt <= trusted.now || m.expiresAt-m.issuedAt > 3600 ||
        !Buffer.isBuffer(signature) || signature.length !== 64) return false;
    const key = createPublicKey(trusted.publicKeyPem);
    return key.asymmetricKeyType === 'ed25519' && verify(null,bytes,key,signature);
  } catch { return false; }
}
