// JS-PHSE-139 / v1.5.0 — JShackleford / Trillion GDP Consulting.
// In-memory replay guard around signed freshness validation. Not durable or multi-process.
// Reject on capacity exhaustion. Trust policy and clock remain caller responsibilities.
import {createHash,generateKeyPairSync,sign} from 'node:crypto';
import {canonical,authenticateFresh} from './evidence-freshness.mjs';
function createReplayGuard(capacity=10000){
 if(!Number.isSafeInteger(capacity)||capacity<1||capacity>100000)throw Error('Invalid capacity');
 const seen=new Set();
 return Object.freeze({
  accept(record,bytes,signature,policy,now){
   if(!authenticateFresh(record,bytes,signature,policy,now))return {accepted:false,reason:'AUTHENTICATION_FAILED'};
   const token=JSON.stringify([record.authority,record.id]);
   if(seen.has(token))return {accepted:false,reason:'REPLAY'};
   if(seen.size>=capacity)return {accepted:false,reason:'CAPACITY_HOLD'};
   seen.add(token);return {accepted:true,reason:'SIGNED_FRESH_NEW_ID'};
  },
  count(){return seen.size}
 });
}
function selfTest(){
 const checks=[];function c(n,v){if(!v)throw Error(n);checks.push(n)}
 const bytes=Buffer.from('synthetic fixture'),a=generateKeyPairSync('ed25519'),policy={keys:new Map([['lab:k1',a.publicKey],['lab:k2',a.publicKey]]),revoked:new Set(),maxAge:300};
 const r={id:'SIM-139',kind:'SYNTHETIC',digest:createHash('sha256').update(bytes).digest('hex'),authority:'lab',keyId:'k1',issuedAt:1000,expiresAt:1200},sg=x=>sign(null,canonical(x),a.privateKey),guard=createReplayGuard(2);
 c('bad signature does not consume ID',!guard.accept(r,bytes,Buffer.alloc(64),policy,1100).accepted&&guard.count()===0);
 c('fresh signed evidence accepted',guard.accept(r,bytes,sg(r),policy,1100).accepted);
 c('identical replay rejected',guard.accept(r,bytes,sg(r),policy,1100).reason==='REPLAY');
 const rotated={...r,keyId:'k2'};c('rotation does not bypass ID',guard.accept(rotated,bytes,sg(rotated),policy,1100).reason==='REPLAY');
 const r2={...r,id:'SIM-140'};c('second distinct ID',guard.accept(r2,bytes,sg(r2),policy,1100).accepted);
 const r3={...r,id:'SIM-141'};c('capacity fail closed',guard.accept(r3,bytes,sg(r3),policy,1100).reason==='CAPACITY_HOLD');
 c('expired rejected',guard.accept(r3,bytes,sg(r3),policy,1200).reason==='AUTHENTICATION_FAILED');
 c('revoked rejected',guard.accept(r3,bytes,sg(r3),{...policy,revoked:new Set(['lab:k1'])},1100).reason==='AUTHENTICATION_FAILED');
 c('count unchanged',guard.count()===2);
 c('restart limitation demonstrated',createReplayGuard().accept(r,bytes,sg(r),policy,1100).accepted);
 return {status:'PASS',checks};
}
export {createReplayGuard,selfTest};
