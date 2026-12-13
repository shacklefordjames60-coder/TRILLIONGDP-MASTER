// JShackleford: generic server-side transactional registry reference.
// The injected manager must provide durable generation fencing and commit semantics.
// Never expose this module directly to an unauthenticated caller.
import { createHash } from 'node:crypto';
const id = x => typeof x === 'string' && /^[A-Za-z0-9_.:-]{1,128}$/.test(x);
const hex = x => typeof x === 'string' && /^[a-f0-9]{64}$/.test(x);
const uint = x => Number.isSafeInteger(x) && x >= 0;
export function patchHash(p) {
  if (!p || ![p.appId,p.generation,p.patchId].every(id) ||
      !uint(p.revision) || p.revision === Number.MAX_SAFE_INTEGER ||
      !hex(p.from) || !hex(p.to) || p.from === p.to) throw Error('INVALID_PATCH');
  return createHash('sha256').update('OMEGA-SYNC-PATCH/v2\0'+JSON.stringify([
    p.appId,p.generation,p.patchId,p.revision,p.from,p.to
  ])).digest('hex');
}
export const SQL = Object.freeze({
  state:'SELECT generation, revision, release_hash FROM omega_sync_state WHERE app_id=? FOR UPDATE',
  receipt:'SELECT generation, patch_hash, revision, release_hash FROM omega_sync_receipts WHERE app_id=? AND patch_id=?',
  release:'SELECT release_hash FROM omega_sync_allowed_releases WHERE app_id=? AND release_hash=? AND revoked=0 FOR UPDATE',
  approvals:'SELECT approval_id, admin_id FROM omega_sync_approvals WHERE app_id=? AND generation=? AND patch_hash=? AND consumed=0 AND revoked=0 AND expires_at>UNIX_TIMESTAMP() ORDER BY approval_id FOR UPDATE',
  consume:'UPDATE omega_sync_approvals SET consumed=1 WHERE app_id=? AND approval_id=? AND consumed=0 AND revoked=0 AND expires_at>UNIX_TIMESTAMP()',
  cas:'UPDATE omega_sync_state SET revision=?, release_hash=? WHERE app_id=? AND generation=? AND revision=? AND release_hash=?',
  insert:'INSERT INTO omega_sync_receipts (app_id,patch_id,generation,patch_hash,revision,release_hash) VALUES (?,?,?,?,?,?)'
});
const decision = (status,extra={}) => Object.freeze({status,...extra});
function receiptMatches(r,p,h) {
  return r && r.generation===p.generation && r.patch_hash===h &&
    Number(r.revision)===p.revision+1 && r.release_hash===p.to;
}
// manager.withFencedTransaction(appId,generation,fn) must:
// authenticate trusted generation and recovery readiness, serialize transitions,
// commit before resolving, rollback on throw, and throw on unknown commit.
// tx.rows / tx.write use parameterized SQL and return rows / affected-row count.
// manager must not silently provision missing state or retry ambiguous commits.
// Approvals are pre-registered by authenticated server workflows, with current
// admin role/revocation and separation-of-duties protected by the same fence.
export async function commitPatch(manager,p) {
  try {
    const h=patchHash(p);
    p=Object.freeze({...p});
    return await manager.withFencedTransaction(p.appId,p.generation,async tx=>{
      const [s]=await tx.rows(SQL.state,[p.appId]);
      if (!s || s.generation!==p.generation) return decision('HELD_FENCE');
      const [r]=await tx.rows(SQL.receipt,[p.appId,p.patchId]);
      if (r) return decision(receiptMatches(r,p,h)?'ALREADY_COMMITTED':'HELD_CONFLICT');
      if (Number(s.revision)!==p.revision || s.release_hash!==p.from) return decision('HELD_STALE');
      const releases=await tx.rows(SQL.release,[p.appId,p.to]);
      if (releases.length!==1 || releases[0].release_hash!==p.to) return decision('HELD_RELEASE');
      const approvals=await tx.rows(SQL.approvals,[p.appId,p.generation,h]);
      const unique=new Map();
      for (const a of approvals) {
        if (!id(a.admin_id)||!id(a.approval_id)) throw Error('INVALID_APPROVAL');
        if (!unique.has(a.admin_id)) unique.set(a.admin_id,a.approval_id);
      }
      if (unique.size<2) return decision('HELD_APPROVAL');
      const selected=[...unique.values()].slice(0,2);
      if (new Set(selected).size!==2) throw Error('DUPLICATE_APPROVAL');
      for (const a of selected) if (await tx.write(SQL.consume,[p.appId,a])!==1) throw Error('APPROVAL_CHANGED');
      if (await tx.write(SQL.cas,[p.revision+1,p.to,p.appId,p.generation,p.revision,p.from])!==1) throw Error('CAS_FAILED');
      if (await tx.write(SQL.insert,[p.appId,p.patchId,p.generation,h,p.revision+1,p.to])!==1) throw Error('RECEIPT_FAILED');
      return decision('REGISTRY_COMMITTED',{revision:p.revision+1,patchHash:h});
    });
  } catch { return decision('HELD_UNAVAILABLE_OR_AMBIGUOUS'); }
}
export async function recoverPatch(manager,p) {
  try {
    const h=patchHash(p);
    p=Object.freeze({...p});
    return await manager.withFencedTransaction(p.appId,p.generation,async tx=>{
      const [s]=await tx.rows(SQL.state,[p.appId]);
      if (!s || s.generation!==p.generation) return decision('HELD_FENCE');
      const [r]=await tx.rows(SQL.receipt,[p.appId,p.patchId]);
      if (!r) return decision('UNKNOWN_RECEIPT');
      return decision(receiptMatches(r,p,h)&&Number(s.revision)>=Number(r.revision)
        ?'RECEIPT_CONFIRMED_NO_EXECUTION':'HELD_CONFLICT');
    });
  } catch { return decision('HELD_UNAVAILABLE_OR_AMBIGUOUS'); }
}
