// JS-PHSE-119 / v1.3.0 — JShackleford / Trillion GDP Consulting.
// Node native Ed25519 verification against an externally supplied trusted key map.
// No private key material persisted. Test keys generated ephemerally, never trusted in production.
import {createHash,createPublicKey,generateKeyPairSync,sign,verify} from 'node:crypto';
function canonical(record){
 const {id,kind,digest,authority}=record;
 if(typeof id!=='string'||!/^[A-Za-z0-9._-]{1,80}$/.test(id)||!['SYNTHETIC','EXPERIMENTAL_UNVERIFIED'].includes(kind)||typeof digest!=='string'||!/^[a-f0-9]{64}$/.test(digest)||typeof authority!=='string'||!/^[A-Za-z0-9._-]{1,80}$/.test(authority))throw Error('Invalid evidence metadata');
 return Buffer.from(JSON.stringify({domain:'JS-PHSE-119-v1',id,kind,digest,authority}));
}
function authenticate(record,bytes,signature,trust){
 try{
 if(!(bytes instanceof Uint8Array)||bytes.length>1000000||!(signature instanceof Uint8Array)||signature.length!==64||!(trust instanceof Map)||!trust.has(record.authority))return false;
 if(createHash('sha256').update(bytes).digest('hex')!==record.digest)return false;
 const key=trust.get(record.authority);
 if(key.type!=='public'||key.asymmetricKeyType!=='ed25519')return false;
 return verify(null,canonical(record),key,signature);
 }catch{return false;}
}
function selfTest(){
 const checks=[];function c(name,v){if(!v)throw Error(name);checks.push(name);}
 const bytes=Buffer.from('synthetic evidence only'),a=generateKeyPairSync('ed25519'),b=generateKeyPairSync('ed25519'),trust=new Map([['fixture',a.publicKey]]);
 const record={id:'SIM-001',kind:'SYNTHETIC',digest:createHash('sha256').update(bytes).digest('hex'),authority:'fixture'},signature=sign(null,canonical(record),a.privateKey);
 c('valid fixture',authenticate(record,bytes,signature,trust));
 c('payload tamper',!authenticate(record,Buffer.from('changed'),signature,trust));
 c('metadata tamper',!authenticate({...record,id:'changed'},bytes,signature,trust));
 c('class tamper',!authenticate({...record,kind:'EXPERIMENTAL_UNVERIFIED'},bytes,signature,trust));
 c('untrusted authority',!authenticate(record,bytes,signature,new Map()));
 c('wrong public key',!authenticate(record,bytes,signature,new Map([['fixture',b.publicKey]])));
 const bad=Buffer.from(signature);bad[0]^=1;
 c('signature tamper',!authenticate(record,bytes,bad,trust));
 c('malformed signature',!authenticate(record,bytes,Buffer.alloc(1),trust));
 c('private key rejected',!authenticate(record,bytes,signature,new Map([['fixture',a.privateKey]])));
 return {status:'PASS',checks};
}
export {canonical,authenticate,selfTest};
