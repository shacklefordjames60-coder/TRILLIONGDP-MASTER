// JS-PHSE-129 / v1.4.0 — JShackleford / Trillion GDP Consulting.
// Signed freshness envelope. Trusted policy, time and revocation list must be independently provisioned.
// No persistent private keys or real laboratory trust roots. No replay prevention or external timestamping.
import {createHash,generateKeyPairSync,sign,verify} from 'node:crypto';
function canonical(record){
 const {id,kind,digest,authority,keyId,issuedAt,expiresAt}=record;
 if([id,authority,keyId].some(v=>typeof v!=='string'||!/^[A-Za-z0-9._-]{1,80}$/.test(v))||!['SYNTHETIC','EXPERIMENTAL_UNVERIFIED'].includes(kind)||typeof digest!=='string'||!/^[a-f0-9]{64}$/.test(digest)||!Number.isSafeInteger(issuedAt)||!Number.isSafeInteger(expiresAt)||issuedAt<0||expiresAt<=issuedAt)throw Error('Invalid signed envelope');
 return Buffer.from(JSON.stringify({domain:'JS-PHSE-129-v1',id,kind,digest,authority,keyId,issuedAt,expiresAt}));
}
function authenticateFresh(record,bytes,signature,policy,now){
 try{
 const msg=canonical(record);
 if(!Number.isSafeInteger(now)||now<0||!policy||!(policy.keys instanceof Map)||!(policy.revoked instanceof Set)||!Number.isSafeInteger(policy.maxAge)||policy.maxAge<=0)return false;
 if(record.issuedAt>now||now>=record.expiresAt||now-record.issuedAt>policy.maxAge||record.expiresAt-record.issuedAt>policy.maxAge)return false;
 const label=record.authority+':'+record.keyId;
 if(policy.revoked.has(label)||!policy.keys.has(label))return false;
 const key=policy.keys.get(label);
 if(key.type!=='public'||key.asymmetricKeyType!=='ed25519'||!(bytes instanceof Uint8Array)||bytes.length>1000000||!(signature instanceof Uint8Array)||signature.length!==64)return false;
 if(createHash('sha256').update(bytes).digest('hex')!==record.digest)return false;
 return verify(null,msg,key,signature);
 }catch{return false;}
}
function selfTest(){
 const checks=[];function c(name,v){if(!v)throw Error(name);checks.push(name)}
 const bytes=Buffer.from('synthetic fixture'),a=generateKeyPairSync('ed25519'),b=generateKeyPairSync('ed25519'),policy={keys:new Map([['fixture:k1',a.publicKey]]),revoked:new Set(),maxAge:300};
 const r={id:'SIM-129',kind:'SYNTHETIC',digest:createHash('sha256').update(bytes).digest('hex'),authority:'fixture',keyId:'k1',issuedAt:1000,expiresAt:1200},sig=sign(null,canonical(r),a.privateKey);
 c('valid fresh',authenticateFresh(r,bytes,sig,policy,1100));
 c('future issued',!authenticateFresh(r,bytes,sig,policy,999));
 c('expiry boundary',!authenticateFresh(r,bytes,sig,policy,1200));
 c('age policy',!authenticateFresh(r,bytes,sig,{...policy,maxAge:50},1100));
 c('revoked key',!authenticateFresh(r,bytes,sig,{...policy,revoked:new Set(['fixture:k1'])},1100));
 c('unknown key',!authenticateFresh(r,bytes,sig,{...policy,keys:new Map()},1100));
 c('wrong key',!authenticateFresh(r,bytes,sig,{...policy,keys:new Map([['fixture:k1',b.publicKey]])},1100));
 c('signed expiration tamper',!authenticateFresh({...r,expiresAt:1250},bytes,sig,policy,1100));
 c('signed issuance tamper',!authenticateFresh({...r,issuedAt:1050},bytes,sig,policy,1100));
 c('payload tamper',!authenticateFresh(r,Buffer.from('changed'),sig,policy,1100));
 c('signature tamper',!authenticateFresh(r,bytes,Buffer.alloc(64),policy,1100));
 c('missing revocation policy',!authenticateFresh(r,bytes,sig,{...policy,revoked:null},1100));
 return {status:'PASS',checks};
}
export {canonical,authenticateFresh,selfTest};
