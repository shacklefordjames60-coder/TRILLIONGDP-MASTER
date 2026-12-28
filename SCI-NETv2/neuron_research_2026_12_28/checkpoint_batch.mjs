// SCI-NETv2.6: bounded synthetic research experiments.
import { simulate } from './spiking_network.mjs';
function hhRhs(s,I){
 const [v,m,h,n]=s,trap=(x,k)=>Math.abs(x/k)<1e-6?k*(1+x/(2*k)+(x/k)**2/12):-x/Math.expm1(-x/k);
 const r=[[.1*trap(v+40,10),4*Math.exp(-(v+65)/18)],[.07*Math.exp(-(v+65)/20),1/(1+Math.exp(-(v+35)/10))],[.01*trap(v+55,10),.125*Math.exp(-(v+65)/80)]];
 return [I-120*m**3*h*(v-50)-36*n**4*(v+77)-.3*(v+54.4),...r.map(([a,b],i)=>a*(1-s[i+1])-b*s[i+1])];
}

function hybrid({dt=.01,method="rk4",current=13.1945,coupled=true,duration=300}={}){
 if(![.02,.01,.005].includes(dt)||!["rk2","rk4"].includes(method)||!Number.isFinite(current)||current<0||current>20||typeof coupled!=="boolean"||!Number.isInteger(duration)||duration<100||duration>600)throw Error("invalid hybrid configuration");
 let s=[-65,.05293248525724958,.5961207535084603,.3176769140606974],v=-65,q=0,until=0;
 const hh=[],lif=[];let maxGateError=0;
 const add=(a,b,f)=>a.map((x,i)=>x+f*b[i]);
 for(let k=0;k<Math.round(duration/dt);k++){
  const t=(k+1)*dt,old=s[0],a=hhRhs(s,current),b=hhRhs(add(s,a,dt/2),current);
  if(method==="rk2")s=add(s,b,dt);
  else {const c=hhRhs(add(s,b,dt/2),current),d=hhRhs(add(s,c,dt),current);s=s.map((x,i)=>x+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
  if(s.some(x=>!Number.isFinite(x))||s.slice(1).some(x=>x<0||x>1))throw Error("invalid HH state");
  q*=Math.exp(-dt/8);
  if(old<0&&s[0]>=0){hh.push(t-dt+dt*(-old)/(s[0]-old));if(coupled)q+=25;}
  if(t<=until)v=-65;
  else {const target=-65+13+30*Math.tanh(q/30);v=target+(v-target)*Math.exp(-dt/20);if(v>=-50){lif.push(t);v=-65;until=t+2;}}
 }
 const tail=hh.filter(t=>t>=100),rate=tail.length>1?1000*(tail.length-1)/(tail.at(-1)-tail[0]):null;
 return {dt,method,coupled,hhSpikes:hh.length,lifSpikes:lif.length,rateHz:rate,hhTimes:hh,lifTimes:lif};
}

function memoryWeights(patterns){
 if(!Array.isArray(patterns)||!patterns.length||patterns.length>8)throw Error("invalid patterns");
 const n=patterns[0].length;if(n<2||n>32||patterns.some(p=>p.length!==n||p.some(x=>x!==1&&x!==-1)))throw Error("invalid pattern");
 return Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:patterns.reduce((s,p)=>s+p[i]*p[j],0)));
}

function recall(W,cue,{clamp=false,sweeps=16}={}){
 const n=cue.length;if(n<2||n>32||W.length!==n||W.some((r,i)=>r.length!==n||r.some((x,j)=>!Number.isSafeInteger(x)||Math.abs(x)>8||x!==W[j][i]||(i===j&&x!==0)))||cue.some(x=>![-1,0,1].includes(x))||!Number.isInteger(sweeps)||sweeps<1||sweeps>32)throw Error("invalid memory");
 const state=cue.map(x=>x===0?1:x);
 const energy=()=>-W.reduce((s,r,i)=>s+r.reduce((a,w,j)=>a+w*state[i]*state[j],0),0)/2;
 const energies=[energy()];let stable=false;
 for(let k=0;k<sweeps;k++){
  let changes=0;for(let i=0;i<n;i++){if(clamp&&cue[i]!==0)continue;const h=W[i].reduce((s,w,j)=>s+w*state[j],0),x=h===0?state[i]:Math.sign(h);if(x!==state[i]){state[i]=x;changes++;energies.push(energy());}}
  if(!changes){stable=true;break;}
 }
 return {state,energies,stable};
}

function memoryBenchmark(){
 const patterns=[Array.from({length:16},(_,i)=>i%2?1:-1),Array.from({length:16},(_,i)=>i%4<2?1:-1)],W=memoryWeights(patterns);
 let seed=20261228;const random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const sample=k=>{const a=Array.from({length:16},(_,i)=>i);for(let j=15;j>0;j--){const i=Math.floor(random()*(j+1));[a[i],a[j]]=[a[j],a[i]];}return a.slice(0,k);};
 const outcomes=[];let monotonic=true,stable=true;
 for(const type of ["flip","mask"])for(const k of [0,2,4,6,8]){
  let correct=0,total=0;for(const p of patterns)for(let j=0;j<100;j++){
   const cue=p.slice();for(const i of sample(k))cue[i]=type==="mask"?0:-cue[i];
   const r=recall(W,cue,{clamp:type==="mask"});correct+=r.state.every((x,i)=>x===p[i])?1:0;total++;
   monotonic&&=r.energies.every((x,i)=>!i||x<=r.energies[i-1]);stable&&=r.stable;
  }outcomes.push({type,corrupted:k,correct,total});
 }
 return {outcomes,monotonic,stable};
}

function exactCheck(){
 const w=[85n,-60n,70n,45n,-50n],bias=2000n;
 const cases=[-51n,-55n].map(x=>[98n,x,74n,101n,-84n].reduce((s,v,i)=>s+v*w[i],bias));
 // For e^-x, the alternating Taylor remainder has the sign of the next term
 // for these truncations. Evaluate exactly with common denominator n!*10000^n.
 const partial=(z,n)=>{let fact=1n;for(let k=2n;k<=BigInt(n);k++)fact*=k;const den=fact*10000n**BigInt(n);let sum=0n,f=1n;for(let k=0;k<=n;k++){if(k>0)f*=BigInt(k);sum+=(k%2?-1n:1n)*z**BigInt(k)*(den/(f*10000n**BigInt(k)));}return [sum,den];};
 const lo=partial(cases[0],29),hi=partial(cases[0],30),scale=100000000n,lower=93885999n,upper=93886001n;
 const bound=hi[1]*scale>=lower*(hi[0]+hi[1])&&lo[1]*scale<=upper*(lo[0]+lo[1])&&lo[0]>0n&&hi[0]*lo[1]>=lo[0]*hi[1];
 return {scaledSums:cases.map(String),sigmoidLower:.93885999,sigmoidUpper:.93886001,exactBound:bound};
}

function scaleBenchmark(){
 return [4,8,16,32].map(n=>{const r=simulate({kinds:Array(n).fill("E"),drive:Array(n).fill(25),edges:Array.from({length:n},(_,i)=>({pre:i,post:(i+1)%n,w:8})),duration:400});return {neurons:n,edges:n,updates:r.neuronUpdates,events:r.events,spikes:r.counts.reduce((a,b)=>a+b,0)};});
}

function evidenceRecord(id,status,metric){
 if(!/^SCI-\d{3}$/.test(id)||!["MODEL_SUPPORTED","PARTIAL","PENDING"].includes(status)||typeof metric!=="string"||!metric.length)throw Error("invalid claim");
 return {id,status,metric,observedBiology:false,formalCertified:false};
}

function runBatch(){
 const a=hybrid({dt:.02,method:"rk2"}),b=hybrid({dt:.01}),c=hybrid({dt:.005}),control=hybrid({coupled:false}),mem=memoryBenchmark(),exact=exactCheck(),scale=scaleBenchmark(),checks=[];
 const ck=(n,v)=>{if(!v)throw Error("failed "+n);checks.push(n);};
 const rejects=f=>{try{f();return false}catch{return true}};
 ck("HH to LIF coupling",b.lifSpikes>0&&control.lifSpikes===0);
 ck("HH unchanged by one-way coupling",JSON.stringify(b.hhTimes)===JSON.stringify(control.hhTimes));
 ck("RK2/RK4 rate agreement",Math.abs(a.rateHz-c.rateHz)<.1);
 ck("RK4 timestep refinement",Math.abs(b.rateHz-c.rateHz)<.02);
 ck("coupled LIF count refinement",Math.abs(b.lifSpikes-c.lifSpikes)<=1);
 ck("memory clean recall",mem.outcomes.filter(x=>x.corrupted===0).every(x=>x.correct===x.total));
 ck("memory two-bit recovery",mem.outcomes.find(x=>x.type==="flip"&&x.corrupted===2).correct===200);
 ck("partial recall",mem.outcomes.find(x=>x.type==="mask"&&x.corrupted===4).correct===200);
 ck("nonincreasing recurrent energy",mem.monotonic);
 ck("fixed-point convergence observed",mem.stable);
 ck("seeded repeatability",JSON.stringify(mem)===JSON.stringify(memoryBenchmark()));
 ck("exact separated sums",exact.scaledSums.join(",")==="27315,27555");
 ck("rational sigmoid enclosure",exact.exactBound);
 ck("32 neuron scaling",scale.at(-1).updates===25600&&scale.every(x=>x.events>0));
 ck("claim gate rejects certification",rejects(()=>evidenceRecord("SCI-022","CERTIFIED","x")));
 ck("claim gate denies biological observation",!evidenceRecord("SCI-013","MODEL_SUPPORTED","synthetic").observedBiology);
 ck("invalid solver rejected",rejects(()=>hybrid({dt:.1})));
 const summary=x=>({dt:x.dt,method:x.method,rateHz:x.rateHz,hhSpikes:x.hhSpikes,lifSpikes:x.lifSpikes});
 return {checks,hybrid:[summary(a),summary(b),summary(c),summary(control)],memory:mem,exact,scale};
}
export { hybrid, memoryWeights, recall, memoryBenchmark, exactCheck, evidenceRecord, runBatch };
