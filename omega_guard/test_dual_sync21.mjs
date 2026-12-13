import { test } from 'node:test';
import assert from 'node:assert/strict';
import { SQL,patchHash,commitPatch,recoverPatch } from './dual_sync21.mjs';
const p={appId:'A',generation:'g1',patchId:'p1',revision:1,from:'a'.repeat(64),to:'b'.repeat(64)};
function harness(opts={}) {
 let db={state:{generation:'g1',revision:1,release_hash:p.from},
 approvals:[{approval_id:'x',admin_id:'alice'},{approval_id:'y',admin_id:'bob'}],receipts:{}};
 let tail=Promise.resolve(), writes=0;
 const manager={withFencedTransaction(app,g,fn){
   const run=tail.then(async()=>{
     if(opts.unavailable||app!=='A'||g!=='g1') throw Error('FENCE');
     const d=structuredClone(db);
     const tx={
       async rows(q,v){
         if(q===SQL.state)return opts.noState?[]:[d.state];
         if(q===SQL.receipt)return d.receipts[v[1]]?[d.receipts[v[1]]]:[];
         if(q===SQL.release)return opts.revokedRelease?[]:[{release_hash:v[1]}];
         if(q===SQL.approvals)return v[2]===patchHash(p)?d.approvals.filter(a=>!a.used):[];
         throw Error('SQL');
       },
       async write(q,v){
         writes++;
         if(q===SQL.consume){const a=d.approvals.find(a=>a.approval_id===v[1]&&!a.used);if(!a||opts.consumeFail)return 0;a.used=true;return 1;}
         if(q===SQL.cas){if(opts.casFail)return 0;d.state.revision=v[0];d.state.release_hash=v[1];return 1;}
         if(q===SQL.insert){if(opts.receiptFail)throw Error('INSERT');d.receipts[v[1]]={generation:v[2],patch_hash:v[3],revision:v[4],release_hash:v[5]};return 1;}
         throw Error('SQL');
       }
     };
     const result=await fn(tx);db=d;
     if(opts.ambiguous&&result.status==='REGISTRY_COMMITTED')throw Error('COMMIT_ACK_LOST');
     return result;
   });tail=run.catch(()=>{});return run;
 }};
 if(opts.sameAdmin)db.approvals[1].admin_id='alice';
 if(opts.single)db.approvals.pop();
 if(opts.stale)db.state.revision=2;
 return {manager,read:()=>db,writes:()=>writes};
}
test('valid commit',async()=>{const h=harness();assert.equal((await commitPatch(h.manager,p)).status,'REGISTRY_COMMITTED');assert.equal(h.read().state.revision,2);assert.equal(h.read().approvals.filter(a=>a.used).length,2);});
test('concurrent duplicate',async()=>{const h=harness();const rs=await Promise.all(Array.from({length:16},()=>commitPatch(h.manager,p)));assert.equal(rs.filter(x=>x.status==='REGISTRY_COMMITTED').length,1);assert.equal(rs.filter(x=>x.status==='ALREADY_COMMITTED').length,15);});
test('same admin',async()=>assert.equal((await commitPatch(harness({sameAdmin:true}).manager,p)).status,'HELD_APPROVAL'));
test('single admin',async()=>assert.equal((await commitPatch(harness({single:true}).manager,p)).status,'HELD_APPROVAL'));
test('stale revision',async()=>assert.equal((await commitPatch(harness({stale:true}).manager,p)).status,'HELD_STALE'));
test('revoked release',async()=>assert.equal((await commitPatch(harness({revokedRelease:true}).manager,p)).status,'HELD_RELEASE'));
test('no state',async()=>assert.equal((await commitPatch(harness({noState:true}).manager,p)).status,'HELD_FENCE'));
test('unavailable',async()=>assert.equal((await commitPatch(harness({unavailable:true}).manager,p)).status,'HELD_UNAVAILABLE_OR_AMBIGUOUS'));
test('generation substitution',async()=>assert.equal((await commitPatch(harness().manager,{...p,generation:'g2'})).status,'HELD_UNAVAILABLE_OR_AMBIGUOUS'));
test('app substitution',async()=>assert.equal((await commitPatch(harness().manager,{...p,appId:'B'})).status,'HELD_UNAVAILABLE_OR_AMBIGUOUS'));
for(const k of ['consumeFail','casFail','receiptFail'])test(k+' rollback',async()=>{const h=harness({[k]:true});assert.equal((await commitPatch(h.manager,p)).status,'HELD_UNAVAILABLE_OR_AMBIGUOUS');assert.equal(h.read().state.revision,1);assert.equal(h.read().approvals.some(a=>a.used),false);});
test('ambiguous ack recovery',async()=>{const h=harness({ambiguous:true});assert.equal((await commitPatch(h.manager,p)).status,'HELD_UNAVAILABLE_OR_AMBIGUOUS');const n=h.writes();assert.equal((await recoverPatch(h.manager,p)).status,'RECEIPT_CONFIRMED_NO_EXECUTION');assert.equal(h.writes(),n);});
test('missing receipt',async()=>assert.equal((await recoverPatch(harness().manager,p)).status,'UNKNOWN_RECEIPT'));
test('patch id substitution',async()=>{const h=harness();await commitPatch(h.manager,p);assert.equal((await commitPatch(h.manager,{...p,to:'c'.repeat(64)})).status,'HELD_CONFLICT');});
test('malformed input',async()=>assert.equal((await commitPatch(harness().manager,null)).status,'HELD_UNAVAILABLE_OR_AMBIGUOUS'));
