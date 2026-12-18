// JS-PHSE-149 / v1.6.0 — JShackleford / Trillion GDP Consulting.
// Node 22.13+ SQLite reference, local filesystem only; no external service or production approval.
// Database file, policy, clock and filesystem permissions are trusted external inputs.
import {DatabaseSync} from 'node:sqlite';
import {createHash,generateKeyPairSync,sign} from 'node:crypto';
import {mkdtempSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {canonical,authenticateFresh} from './evidence-freshness.mjs';
function openLedger(path,capacity=10000){
 if(typeof path!=='string'||!path||path===':memory:'||!Number.isSafeInteger(capacity)||capacity<1||capacity>1000000)throw Error('Invalid ledger configuration');
 const db=new DatabaseSync(path);
 try{
 db.exec('PRAGMA busy_timeout=2000; PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL;');
 db.exec('CREATE TABLE IF NOT EXISTS accepted (authority TEXT NOT NULL, evidence_id TEXT NOT NULL, digest TEXT NOT NULL, key_id TEXT NOT NULL, issued_at INTEGER NOT NULL, expires_at INTEGER NOT NULL, accepted_at INTEGER NOT NULL, PRIMARY KEY(authority,evidence_id)) STRICT');
 const get=db.prepare('SELECT 1 AS present FROM accepted WHERE authority=? AND evidence_id=?');
 const count=db.prepare('SELECT COUNT(*) AS n FROM accepted');
 const add=db.prepare('INSERT INTO accepted VALUES (?,?,?,?,?,?,?)');
 let closed=false;
 return Object.freeze({
  accept(record,bytes,signature,policy,now){
   if(closed)return {accepted:false,reason:'LEDGER_CLOSED'};
   if(!authenticateFresh(record,bytes,signature,policy,now))return {accepted:false,reason:'AUTHENTICATION_FAILED'};
   let tx=false;
   try{
    db.exec('BEGIN IMMEDIATE');tx=true;
    if(get.get(record.authority,record.id)){db.exec('ROLLBACK');tx=false;return {accepted:false,reason:'REPLAY'};}
    if(count.get().n>=capacity){db.exec('ROLLBACK');tx=false;return {accepted:false,reason:'CAPACITY_HOLD'};}
    add.run(record.authority,record.id,record.digest,record.keyId,record.issuedAt,record.expiresAt,now);
    db.exec('COMMIT');tx=false;return {accepted:true,reason:'SIGNED_FRESH_NEW_ID_COMMITTED'};
   }catch{if(tx){try{db.exec('ROLLBACK')}catch{}}return {accepted:false,reason:'STORAGE_HOLD'};}
  },
  count(){if(closed)throw Error('Closed');return count.get().n},
  close(){if(!closed){db.close();closed=true;}}
 });
 }catch(e){db.close();throw e;}
}
function selfTest(){
 const checks=[];function c(name,v){if(!v)throw Error(name);checks.push(name)}
 const dir=mkdtempSync(join(tmpdir(),'js-phse-149-')),path=join(dir,'evidence.sqlite'),handles=[];
 const open=()=>{const h=openLedger(path,2);handles.push(h);return h};
 try{
 const a=generateKeyPairSync('ed25519'),bytes=Buffer.from('synthetic fixture'),policy={keys:new Map([['lab:k1',a.publicKey],['lab:k2',a.publicKey]]),revoked:new Set(),maxAge:300};
 const r={id:'SIM-149',kind:'SYNTHETIC',digest:createHash('sha256').update(bytes).digest('hex'),authority:'lab',keyId:'k1',issuedAt:1000,expiresAt:1200},sg=x=>sign(null,canonical(x),a.privateKey);
 const first=open();
 c('bad signature no insert',!first.accept(r,bytes,Buffer.alloc(64),policy,1100).accepted&&first.count()===0);
 c('commit fresh ID',first.accept(r,bytes,sg(r),policy,1100).accepted);
 c('same handle replay',first.accept(r,bytes,sg(r),policy,1100).reason==='REPLAY');
 const second=open();c('second handle sees commit',second.count()===1);
 c('second handle replay',second.accept(r,bytes,sg(r),policy,1100).reason==='REPLAY');
 first.close();second.close();const reopened=open();
 c('reopen persists replay',reopened.accept(r,bytes,sg(r),policy,1100).reason==='REPLAY');
 const rot={...r,keyId:'k2'};c('rotation cannot bypass ID',reopened.accept(rot,bytes,sg(rot),policy,1100).reason==='REPLAY');
 const r2={...r,id:'SIM-150'};c('second commit',reopened.accept(r2,bytes,sg(r2),policy,1100).accepted);
 const r3={...r,id:'SIM-151'};c('capacity rejects',reopened.accept(r3,bytes,sg(r3),policy,1100).reason==='CAPACITY_HOLD');
 c('revocation rejects',reopened.accept(r3,bytes,sg(r3),{...policy,revoked:new Set(['lab:k1'])},1100).reason==='AUTHENTICATION_FAILED');
 c('expiry rejects',reopened.accept(r3,bytes,sg(r3),policy,1200).reason==='AUTHENTICATION_FAILED');
 c('count unchanged',reopened.count()===2);
 reopened.close();c('closed fails safe',reopened.accept(r3,bytes,sg(r3),policy,1100).reason==='LEDGER_CLOSED');
 return {status:'PASS',checks};
 }finally{for(const h of handles)h.close();rmSync(dir,{recursive:true,force:true});}
}
export {openLedger,selfTest};
