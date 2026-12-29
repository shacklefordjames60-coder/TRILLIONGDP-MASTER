// SCI-NETv2.8 bounded synthetic research batch.
import { bidirectional } from './checkpoint_023_032.mjs';
import { simulate } from './spiking_network.mjs';
import { replaySTDP } from './temporal_learning.mjs';
function rng(seed){let s=seed>>>0;return ()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296;};}

function consolidationTrace(eligibility,{dt=.01,threshold=.5}={}){
 if(!Array.isArray(eligibility)||eligibility.length>2000||!eligibility.every(x=>Number.isFinite(x)&&x>=0&&x<=1)||!Number.isFinite(dt)||dt<=0||dt>.05||!Number.isFinite(threshold)||threshold<0||threshold>1)throw Error("invalid consolidation inputs");
 let stm=0,ltm=0,run=0,writes=0;const trajectory=[];
 for(const e of eligibility){
  stm=e+(stm-e)*Math.exp(-dt/.05);
  run=e>threshold?run+1:0;
  const gate=run>=3;
  // Explicit gated write: freeze LTM outside consolidation; 5-second tracking constant during writes.
  if(gate){ltm=stm+(ltm-stm)*Math.exp(-dt/5);writes++;}
  trajectory.push({stm,ltm,gate});
 }
 return {stm,ltm,writes,trajectory};
}

function attention(values,mask){
 if(!Array.isArray(values)||!values.length||values.length>32||!values.every(Number.isFinite)||!Array.isArray(mask)||mask.length!==values.length||!mask.every(x=>typeof x==="boolean"))throw Error("invalid attention");
 const selected=values.filter((_,i)=>mask[i]);return selected.length?selected.reduce((a,b)=>a+b,0)/selected.length:null;
}

function prototypes(){
 return Array.from({length:4},(_,k)=>Array.from({length:16},(_,i)=>((i>>k)&1)?1:-1));
}

function retrieve(cue,context=null){
 if(!Array.isArray(cue)||cue.length!==16||!cue.every(Number.isFinite)||!cue.some(x=>x!==0)||![null,0,1].includes(context))throw Error("invalid cue");
 const p=prototypes(),ids=context===null?[0,1,2,3]:context===0?[0,1]:[2,3];
 const score=ids.map(id=>({id,score:cue.reduce((s,x,i)=>s+x*p[id][i],0)})).sort((a,b)=>b.score-a.score);
 if(score[0].score-score[1].score<=1e-10)return null;
 return {id:score[0].id,pattern:p[score[0].id].slice()};
}

function cosine(a,b){const dot=a.reduce((s,x,i)=>s+x*b[i],0),na=a.reduce((s,x)=>s+x*x,0),nb=b.reduce((s,x)=>s+x*x,0);return dot/Math.sqrt(na*nb);}

function snrExperiment(){
 const random=rng(33042),p=prototypes(),out=[];
 for(const db of [0,-3,3]){
  let correct=0,cosinePass=0,contextCorrect=0,abstain=0,maxError=0;
  for(let id=0;id<4;id++)for(let j=0;j<100;j++){
   const n=Array.from({length:16},()=>Math.sqrt(-2*Math.log(random()))*Math.cos(2*Math.PI*random()));
   const power=n.reduce((s,x)=>s+x*x,0),scale=Math.sqrt(16/(power*10**(db/10))),noise=n.map(x=>x*scale),cue=p[id].map((x,i)=>x+noise[i]);
   maxError=Math.max(maxError,Math.abs(10*Math.log10(16/noise.reduce((s,x)=>s+x*x,0))-db));
   const a=retrieve(cue),b=retrieve(cue,Math.floor(id/2));
   if(a===null)abstain++;else{correct+=Number(a.id===id);cosinePass+=Number(cosine(a.pattern,p[id])>=.92);}
   contextCorrect+=Number(b?.id===id);
  }
  out.push({db,total:400,correct,cosinePass,contextCorrect,abstain,maxSNRerror:maxError});
 }
 return out;
}

function predictiveCoding(){
 const random=rng(42037);let mean=0,raw=0,adaptive=0,prior=0;
 for(let i=0;i<500;i++){
  const truth=i<250?.35:.7,observation=truth+.3*(2*random()-1),innovation=observation-mean;
  prior+=(mean-truth)**2;mean+=.15*innovation;
  raw+=(observation-truth)**2;adaptive+=(mean-truth)**2;
 }
 return {samples:500,rawMSE:raw/500,filteredMSE:adaptive/500,priorMSE:prior/500,finalEstimate:mean};
}

function train150({learn=true,cycles=150}={}){
 if(typeof learn!=="boolean"||!Number.isInteger(cycles)||cycles<1||cycles>150)throw Error("invalid experiment");
 const random=rng(150),history=[];let w=.2,clipped=0;
 for(let k=0;k<cycles;k++){
  const shift=Math.round((random()-.5)*10),drive=[25+2*(random()-.5),13+2*(random()-.5)];
  const r=simulate({kinds:["E","E"],drive,duration:200,pulses:[{node:0,start:20+shift,end:60+shift,amplitude:5}],edges:w>0?[{pre:0,post:1,w:30*w}]:[]});
  const after=learn?replaySTDP(r.spikes,[{pre:0,post:1,w}],200).weights[0].w:w;
  if(after===0||after===1)clipped++;
  history.push({cycle:k+1,before:w,after,pre:r.counts[0],post:r.counts[1]});w=after;
 }
 const probe=weight=>simulate({kinds:["E","E"],drive:[25,13],duration:400,edges:weight>0?[{pre:0,post:1,w:30*weight}]:[]}).counts;
 return {initial:.2,final:w,cycles,clipped,initialProbe:probe(.2),finalProbe:probe(w),history};
}

function evidenceLedger(entries){
 if(!Array.isArray(entries)||entries.length>64)throw Error("invalid ledger");
 const ids=new Set();return entries.map((e,i)=>{
  if(!/^SCI-\d{3}$/.test(e.id)||ids.has(e.id)||!["MODEL_SUPPORTED","PARTIAL","UNVERIFIED_SUBMITTED"].includes(e.status)||typeof e.scope!=="string"||!e.scope.length)throw Error("invalid evidence");
  ids.add(e.id);return {sequence:i+1,previousSequence:i,id:e.id,status:e.status,scope:e.scope,observedBiology:false,certified:false};
 });
}

function run(){
 const feedback0=bidirectional({feedback:0}),feedback=bidirectional({feedback:1.5});
 const mem=consolidationTrace([...Array(2).fill(.8),0,...Array(100).fill(.8),...Array(10).fill(0)]),noise=snrExperiment(),pred=predictiveCoding(),learn=train150(),frozen=train150({learn:false});
 const entries=[[33,"MODEL_SUPPORTED","Replayed pinned bidirectional HH/LIF reference"],[34,"MODEL_SUPPORTED","Gated continuous-time first-order memory state"],[35,"MODEL_SUPPORTED","Explicit masked signal selection, not learned attention"],[36,"MODEL_SUPPORTED","Context-constrained fixed prototype lookup"],[37,"MODEL_SUPPORTED","Scalar innovation-based estimator"],[38,"MODEL_SUPPORTED","Adaptive scalar correction and template reconstruction"],[39,"MODEL_SUPPORTED","Energy-normalized synthetic noise; not general fault tolerance"],[40,"PARTIAL","150 epoch simulation; no global stability proof"],[41,"PARTIAL","Structured in-memory evidence ledger, not durable tamper-proof storage"],[42,"PARTIAL","Orchestrated separate experiments, not one jointly coupled neural system"]].map(([n,status,scope])=>({id:"SCI-"+String(n).padStart(3,"0"),status,scope}));
 const ledger=evidenceLedger(entries),checks=[],ck=(n,x)=>{if(!x)throw Error("failed "+n);checks.push(n);},reject=f=>{try{f();return false}catch{return true}};
 ck("recurrent feedback",feedback.rate>feedback0.rate);
 ck("two windows do not consolidate",mem.trajectory.slice(0,3).every(x=>x.ltm===0));
 ck("third consecutive window writes",mem.trajectory[5].gate&&mem.trajectory[5].ltm>0);
 ck("no ungated LTM writes",mem.trajectory.every((x,i)=>x.gate||x.ltm===(i?mem.trajectory[i-1].ltm:0)));
 ck("STM decay after input",mem.trajectory.at(-1).stm<mem.trajectory.at(-11).stm);
 ck("memory bounds",mem.trajectory.every(x=>x.stm>=0&&x.stm<=1&&x.ltm>=0&&x.ltm<=1));
 ck("attention ignores masked distractor",attention([1,1000,3],[true,false,true])===2);
 ck("attention abstains on empty mask",attention([1],[false])===null);
 ck("context changes candidate set",retrieve(prototypes()[2],1).id===2);
 ck("clean template recall",prototypes().every((x,i)=>retrieve(x).id===i));
 ck("0 dB energy normalization",noise.every(x=>x.maxSNRerror<1e-12));
 ck("noise sample accounting",noise.every(x=>x.total===400&&x.correct<=x.total&&x.correct===x.cosinePass));
 ck("adaptive error reduction",pred.filteredMSE<pred.rawMSE);
 ck("150 cycles completed",learn.history.length===150&&frozen.history.length===150);
 ck("bounded learning",learn.history.every(x=>x.after>=0&&x.after<=1));
 ck("epoch continuity",learn.history.every((x,i)=>x.before===(i?learn.history[i-1].after:learn.initial)));
 ck("frozen control unchanged",frozen.final===frozen.initial&&frozen.history.every(x=>x.after===.2));
 ck("matched initial probe",JSON.stringify(learn.initialProbe)===JSON.stringify(frozen.initialProbe));
 ck("deterministic noise replay",JSON.stringify(noise)===JSON.stringify(snrExperiment()));
 ck("ledger sequence",ledger.every((x,i)=>x.sequence===i+1&&x.previousSequence===i));
 ck("ledger refuses certification",reject(()=>evidenceLedger([{id:"SCI-042",status:"CERTIFIED",scope:"test"}])));
 ck("ledger duplicate rejection",reject(()=>evidenceLedger([entries[0],entries[0]])));
 ck("no observed biology claim",ledger.every(x=>!x.observedBiology&&!x.certified));
 ck("cycle cap",reject(()=>train150({cycles:151})));
 return {checks,ledger,feedback:{oneWay:feedback0,twoWay:feedback},memory:{stm:mem.stm,ltm:mem.ltm,writes:mem.writes},noise,predictive:pred,learning:{initial:learn.initial,final:learn.final,cycles:learn.cycles,clipped:learn.clipped,initialProbe:learn.initialProbe,finalProbe:learn.finalProbe,history:learn.history.filter(x=>[1,25,50,75,100,125,150].includes(x.cycle))},control:{initial:frozen.initial,final:frozen.final,finalProbe:frozen.finalProbe}};
}
export { consolidationTrace, attention, retrieve, snrExperiment, predictiveCoding, train150, evidenceLedger, run };
