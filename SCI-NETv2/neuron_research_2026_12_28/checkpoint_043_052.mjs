// SCI-NETv2.9: bounded synthetic research, not production.
import { simulate } from './spiking_network.mjs';
import { replaySTDP } from './temporal_learning.mjs';
function rng(seed){let s=seed>>>0;return ()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296;};}

function learning(mode="regularized",seed=150){
 if(!["baseline","regularized","frozen"].includes(mode)||!Number.isSafeInteger(seed))throw Error("invalid learning mode");
 const random=rng(seed);let w=.2,atUpper=0,atBoundary=0,min=w,max=w,history=[];
 for(let k=0;k<150;k++){
  const shift=Math.round((random()-.5)*10),drive=[25+2*(random()-.5),13+2*(random()-.5)];
  const r=simulate({kinds:["E","E"],drive,duration:200,pulses:[{node:0,start:20+shift,end:60+shift,amplitude:5}],edges:w>0?[{pre:0,post:1,w:30*w}]:[]});
  const raw=mode==="frozen"?w:replaySTDP(r.spikes,[{pre:0,post:1,w}],200).weights[0].w;
  if(raw===0||raw===1)atBoundary++;
  if(mode==="regularized")w=Math.max(0,Math.min(.85,w+.6*(raw-w)-.035*(w-.25)));else w=raw;
  if(w===1)atUpper++;min=Math.min(min,w);max=Math.max(max,w);
  history.push(w);
 }
 const probe=simulate({kinds:["E","E"],drive:[25,13],duration:400,edges:w>0?[{pre:0,post:1,w:30*w}]:[]});
 return {mode,seed,final:w,min,max,atUpper,rawBoundary:atBoundary,probe:probe.counts,history:[0,24,49,74,99,124,149].map(i=>({cycle:i+1,w:history[i]}))};
}

function projectBudget(weights,budget){
 if(!Array.isArray(weights)||weights.length>256||!weights.every(x=>Number.isFinite(x)&&x>=0&&x<=1)||!Number.isFinite(budget)||budget<0)throw Error("invalid budget");
 const sum=weights.reduce((a,b)=>a+b,0);const f=sum>budget?budget/sum:1;return weights.map(x=>x*f);
}

function contraction(){
 const W=[[.3,-.1,.1],[.2,.2,-.1],[-.1,.1,.3]],b=[.2,-.1,.3];
 const q=Math.max(...W.map(r=>r.reduce((s,x)=>s+Math.abs(x),0)));
 const step=x=>W.map((r,i)=>Math.tanh(b[i]+r.reduce((s,w,j)=>s+w*x[j],0)));
 let a=[1,-1,.5],c=[-1,1,-.5],dist=[];
 for(let i=0;i<=20;i++){dist.push(Math.max(...a.map((x,j)=>Math.abs(x-c[j]))));a=step(a);c=step(c);}
 return {q,dist,final:dist.at(-1),bounded:dist.every((x,i)=>i===0||x<=q*dist[i-1]+1e-14)};
}

function patterns(n=32,k=16){
 if(![16,32,64].includes(n)||!Number.isInteger(k)||k<2||k>n)throw Error("invalid codebook");
 return Array.from({length:k},(_,j)=>Array.from({length:n},(_,i)=>{let a=i&j,p=0;while(a){p^=1;a&=a-1;}return p?-1:1;}));
}

function decode(cue,book){
 if(!Array.isArray(cue)||!cue.every(Number.isFinite)||!cue.some(x=>x!==0)||!Array.isArray(book)||book.length<2||book.length>64||book.some(p=>p.length!==cue.length||p.some(x=>x!==1&&x!==-1)))throw Error("invalid codebook cue");
 const scores=book.map((p,i)=>({i,s:p.reduce((a,x,j)=>a+x*cue[j],0)})).sort((a,b)=>b.s-a.s);
 return scores[0].s-scores[1].s<=1e-10?null:scores[0].i;
}

function multiscale(){
 const book=patterns(32,16),target=book[7],dt=.01;let stm=Array(32).fill(0),ltm=Array(32).fill(0),run=0,writes=0,ungated=0;
 for(let k=0;k<160;k++){
  const active=k<100,e=active?.8:0;run=e>.5?run+1:0;
  stm=stm.map((x,i)=>x*Math.exp(-dt/.05)+(active?target[i]:0)*(1-Math.exp(-dt/.05)));
  const previous=ltm.slice();
  if(run>=3){ltm=ltm.map((x,i)=>x*Math.exp(-dt/5)+stm[i]*(1-Math.exp(-dt/5)));writes++;}
  else if(previous.some((x,i)=>x!==ltm[i]))ungated++;
 }
 return {writes,ungated,stmNorm:Math.hypot(...stm),ltmNorm:Math.hypot(...ltm),retrieved:decode(ltm,book),target:7};
}

function noiseSuite(){
 const random=rng(4352),book=patterns(32,16),results=[];
 for(const kind of ["gaussian","uniform","impulse"])for(const db of [-6,-3,0,3]){
  let correct=0,abstain=0,maxError=0;
  for(let id=0;id<book.length;id++)for(let trial=0;trial<25;trial++){
   let noise=Array.from({length:32},()=>kind==="gaussian"?Math.sqrt(-2*Math.log(random()))*Math.cos(2*Math.PI*random()):kind==="uniform"?2*random()-1:random()<.15?(random()<.5?-1:1):0);
   if(noise.every(x=>x===0))noise[Math.floor(random()*32)]=1;
   const factor=Math.sqrt(32/(noise.reduce((s,x)=>s+x*x,0)*10**(db/10)));noise=noise.map(x=>x*factor);
   const cue=book[id].map((x,i)=>x+noise[i]),p=decode(cue,book);
   correct+=Number(p===id);abstain+=Number(p===null);
   maxError=Math.max(maxError,Math.abs(10*Math.log10(32/noise.reduce((s,x)=>s+x*x,0))-db));
  }
  results.push({kind,db,correct,total:400,abstain,maxError});
 }
 return results;
}

function sha256ascii(s){
 if(typeof s!=="string"||s.length>100000||/[^\x00-\x7f]/.test(s))throw Error("ASCII input required");
 const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
 const H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19],bytes=Array.from(s,x=>x.charCodeAt(0)),bits=s.length*8;
 bytes.push(128);while(bytes.length%64!==56)bytes.push(0);bytes.push(0,0,0,0,(bits>>>24)&255,(bits>>>16)&255,(bits>>>8)&255,bits&255);
 const rr=(x,n)=>(x>>>n)|(x<<(32-n));
 for(let off=0;off<bytes.length;off+=64){
  const w=Array(64).fill(0);
  for(let i=0;i<16;i++)w[i]=(bytes[off+4*i]<<24)|(bytes[off+4*i+1]<<16)|(bytes[off+4*i+2]<<8)|bytes[off+4*i+3];
  for(let i=16;i<64;i++){const x=w[i-15],y=w[i-2];w[i]=(w[i-16]+(rr(x,7)^rr(x,18)^(x>>>3))+w[i-7]+(rr(y,17)^rr(y,19)^(y>>>10)))|0;}
  let [a,b,c,d,e,f,g,h]=H;
  for(let i=0;i<64;i++){const t1=(h+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[i]+w[i])|0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))|0;[a,b,c,d,e,f,g,h]=[(t1+t2)|0,a,b,c,(d+t1)|0,e,f,g];}
  [a,b,c,d,e,f,g,h].forEach((x,i)=>H[i]=(H[i]+x)|0);
 }
 return H.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");
}

function chain(entries){
 if(!Array.isArray(entries)||entries.length>64)throw Error("invalid entries");
 let prev="0".repeat(64);const seen=new Set();
 return entries.map((e,i)=>{
  if(!/^SCI-\d{3}$/.test(e.id)||seen.has(e.id)||!["MODEL_SUPPORTED","PARTIAL"].includes(e.status)||typeof e.scope!=="string"||!e.scope.length||e.scope.length>1000||/[^\x20-\x7e]/.test(e.scope))throw Error("invalid entry");
  seen.add(e.id);const body={seq:i+1,prev,id:e.id,status:e.status,scope:e.scope,observedBiology:false,certified:false};const hash=sha256ascii(JSON.stringify(body));prev=hash;return {...body,hash};
 });
}

function verifyChain(records,expectedHead,expectedCount){
 try{
  if(!Array.isArray(records)||records.length!==expectedCount||!Number.isInteger(expectedCount)||expectedCount<1||!/^[0-9a-f]{64}$/.test(expectedHead))return false;
  const rebuilt=chain(records);return rebuilt.at(-1).hash===expectedHead&&rebuilt.every((x,i)=>Object.keys(records[i]).length===Object.keys(x).length&&Object.keys(x).every(k=>records[i][k]===x[k]));
 }catch{return false;}
}

function exactInvariant(){
 // Check integer-scaled recurrence with a convex mixture, no floating-point tolerance.
 // x'=(a*x+(100-a)*y)/100; numerator must lie in [0,10000] for x,y in [0,100].
 let cases=0;for(let a=0;a<=100;a++)for(let x=0;x<=100;x++)for(let y=0;y<=100;y++){const n=a*x+(100-a)*y;if(n<0||n>10000)throw Error("convex bound");cases++;}
 return {cases,domain:"integer hundredths; all a,x,y in [0,100]",proof:"nonnegative coefficients sum to 100, hence convex combination in [0,100]"};
}

function resource(){
 return [4,8,16,32].map(n=>{const r=simulate({kinds:Array(n).fill("E"),drive:Array(n).fill(25),edges:Array.from({length:n},(_,i)=>({pre:i,post:(i+1)%n,w:8})),duration:400});return {n,updates:r.neuronUpdates,events:r.events,spikes:r.counts.reduce((a,b)=>a+b,0)};});
}

function run(){
 const seeds=[150,151,152,153,154],learningResults=seeds.map(seed=>({seed,baseline:learning("baseline",seed),regularized:learning("regularized",seed),frozen:learning("frozen",seed)})),budget=projectBudget([.6,.8,.4],1),stability=contraction(),memory=multiscale(),noise=noiseSuite(),invariant=exactInvariant(),resources=resource();
 const entries=[[43,"MODEL_SUPPORTED","Soft regularization and hard cap on one plastic weight"],[44,"MODEL_SUPPORTED","Nonnegative proportional budget projection"],[45,"MODEL_SUPPORTED","Contractive tanh rate map with fixed matrix only"],[46,"MODEL_SUPPORTED","Gated vector memory and prototype readout"],[47,"MODEL_SUPPORTED","16 orthogonal templates of length 32; not learned capacity"],[48,"MODEL_SUPPORTED","Seeded Gaussian uniform impulse perturbations"],[49,"PARTIAL","SHA-256 linked records with externally supplied expected head; no durable storage or signature"],[50,"PARTIAL","Exact finite convex invariant and analytic inequality; no proof assistant or Circom"],[51,"PARTIAL","Operation counts not wall time memory or hardware energy"],[52,"PARTIAL","Unified research runner with separate subsystems"]].map(([n,status,scope])=>({id:"SCI-"+String(n).padStart(3,"0"),status,scope}));
 const ledger=chain(entries),head=ledger.at(-1).hash,checks=[],ck=(n,c)=>{if(!c)throw Error("failed "+n);checks.push(n);};
 const reject=f=>{try{f();return false}catch{return true}};
 ck("baseline saturation reproduced",learningResults[0].baseline.atUpper===35);
 ck("regularized hard cap",learningResults.every(x=>x.regularized.max<=.85&&x.regularized.atUpper===0));
 ck("frozen control",learningResults.every(x=>x.frozen.final===.2));
 ck("budget respected",budget.reduce((a,b)=>a+b,0)<=1+1e-14);
 ck("budget preserves proportions",Math.abs(budget[0]/budget[1]-.75)<1e-14);
 ck("zero budget",projectBudget([0,.5],0).every(x=>x===0));
 ck("recurrent contraction",stability.q<1&&stability.bounded);
 ck("memory retrieval",memory.retrieved===memory.target&&memory.writes===98&&memory.ungated===0);
 ck("memory persists longer than short state",memory.ltmNorm>memory.stmNorm);
 ck("orthogonal codebook",patterns().every((p,i,a)=>a.every((q,j)=>p.reduce((s,x,k)=>s+x*q[k],0)===(i===j?32:0))));
 ck("all clean codewords",patterns().every((p,i,a)=>decode(p,a)===i));
 ck("noise power exact",noise.every(x=>x.maxError<1e-12));
 ck("noise trials accounted",noise.length===12&&noise.every(x=>x.total===400&&x.correct+x.abstain<=400));
 ck("sha empty",sha256ascii("")==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
 ck("sha abc",sha256ascii("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
 ck("sha multiblock",sha256ascii("abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq")==="248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1");
 ck("chain verifies",verifyChain(ledger,head,10));
 ck("tamper rejection",!verifyChain(ledger.map((x,i)=>i===2?{...x,scope:"changed"}:x),head,10));
 ck("truncation rejection",!verifyChain(ledger.slice(0,-1),head,10));
 ck("reordered chain rejection",!verifyChain([ledger[1],ledger[0],...ledger.slice(2)],head,10));
 ck("rewritten chain anchor rejection",!verifyChain(chain(entries.map((x,i)=>i===2?{...x,scope:"changed"}:x)),head,10));
 ck("certification rejected",reject(()=>chain([{id:"SCI-050",status:"CERTIFIED",scope:"test"}])));
 ck("integer invariant exhaustive",invariant.cases===1030301);
 ck("resource scaling",resources.every(x=>x.updates===800*x.n));
 return {checks,learningResults,budget,stability,memory,noise,invariant,resources,ledger,head};
}
export { learning, projectBudget, contraction, patterns, decode, multiscale, noiseSuite, sha256ascii, chain, verifyChain, exactInvariant, resource, run };
