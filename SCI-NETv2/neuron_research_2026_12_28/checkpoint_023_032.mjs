// SCI-NETv2.7 bounded synthetic reference. HH RHS copied from pinned v2.6 blob d753fed24c52968fafc489a44ebcf98f7b254e87.
function hhRhs(s,I){
 const [v,m,h,n]=s,trap=(x,k)=>Math.abs(x/k)<1e-6?k*(1+x/(2*k)+(x/k)**2/12):-x/Math.expm1(-x/k);
 const r=[[.1*trap(v+40,10),4*Math.exp(-(v+65)/18)],[.07*Math.exp(-(v+65)/20),1/(1+Math.exp(-(v+35)/10))],[.01*trap(v+55,10),.125*Math.exp(-(v+65)/80)]];
 return [I-120*m**3*h*(v-50)-36*n**4*(v+77)-.3*(v+54.4),...r.map(([a,b],i)=>a*(1-s[i+1])-b*s[i+1])];
}
function bidirectional({feedback=1.5,dt=.01,duration=300}={}){
 if(!Number.isFinite(feedback)||feedback<0||feedback>3||![.02,.01,.005].includes(dt)||duration!==300)throw Error("invalid coupling");
 let s=[-65,.05293248525724958,.5961207535084603,.3176769140606974],v=-65,q=0,p=0,refr=0;
 const h=[],l=[];let maxFeedback=0;
 for(let k=0;k<Math.round(duration/dt);k++){
  const t=(k+1)*dt,old=s[0];q*=Math.exp(-dt/8);p*=Math.exp(-dt/10);
  const current=13.1945+feedback*Math.tanh(p);maxFeedback=Math.max(maxFeedback,current-13.1945);
  const add=(a,b,f)=>a.map((x,i)=>x+f*b[i]);
  const a=hhRhs(s,current),b=hhRhs(add(s,a,dt/2),current),c=hhRhs(add(s,b,dt/2),current),d=hhRhs(add(s,c,dt),current);
  s=s.map((x,i)=>x+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);
  if(s.some(x=>!Number.isFinite(x))||s.slice(1).some(x=>x<0||x>1))throw Error("HH state invalid");
  if(old<0&&s[0]>=0){h.push(t-dt+dt*(-old)/(s[0]-old));q+=25;}
  if(t<=refr)v=-65;else{const target=-65+13+30*Math.tanh(q/30);v=target+(v-target)*Math.exp(-dt/20);if(v>=-50){l.push(t);v=-65;refr=t+2;p+=1;}}
 }
 const tail=h.filter(x=>x>=100);
 return {hhSpikes:h.length,lifSpikes:l.length,rate:1000*(tail.length-1)/(tail.at(-1)-tail[0]),maxFeedback,firstHH:h[0],lastHH:h.at(-1)};
}

function layered({learn=true,weak=.01,prune=false,duration=400}={}){
 if(typeof learn!=="boolean"||typeof prune!=="boolean"||!Number.isFinite(weak)||weak<0||weak>.05||duration!==400)throw Error("invalid network");
 const dt=.5,n=3,v=Array(n).fill(-65),q=Array(n).fill(0),trace=Array(n).fill(0),refr=Array(n).fill(0),spikes=Array.from({length:n},()=>[]);
 const edges=[{pre:0,post:1,w:.5,plastic:true},{pre:1,post:2,w:.65,plastic:false},...(prune?[]:[{pre:0,post:2,w:weak,plastic:false}])];
 let pending=Array(n).fill(false),events=0,updates=0;const decay=Math.exp(-dt/20),syn=Math.exp(-dt/8);
 const history=[edges[0].w];
 for(let k=0;k<duration/dt;k++){
  const next=Array(n).fill(false);
  for(let i=0;i<n;i++){q[i]*=syn;trace[i]*=decay;}
  for(const e of edges)if(pending[e.pre]){q[e.post]+=30*e.w;events++;}
  for(let i=0;i<n;i++){
   if(refr[i]>0){refr[i]-=dt;continue;}
   const target=-65+[25,13,13][i]+30*Math.tanh(q[i]/30);
   v[i]=target+(v[i]-target)*decay;
   if(v[i]>=-50){next[i]=true;spikes[i].push((k+1)*dt);v[i]=-65;refr[i]=2;}
  }
  if(learn)for(const e of edges)if(e.plastic){
   const dw=(next[e.post]?.01*trace[e.pre]:0)-(next[e.pre]?.012*trace[e.post]:0);
   if(dw!==0){e.w=Math.min(1,Math.max(0,e.w+dw));updates++;history.push(e.w);}
  }
  for(let i=0;i<n;i++)if(next[i])trace[i]++;
  pending=next;
 }
 return {counts:spikes.map(x=>x.length),spikes,initial:.5,final:edges[0].w,edges:edges.length,events,updates,history};
}

function consolidation({rehearse=true,steps=60}={}){
 if(typeof rehearse!=="boolean"||!Number.isInteger(steps)||steps<1||steps>200)throw Error("invalid memory experiment");
 let short=1,long=0;
 for(let k=1;k<=steps;k++){short*=.9;long*=.995;if(rehearse&&k%5===0){short=1;long+=.1*(1-long);}}
 return {short,long};
}

function hierarchy(cue){
 const templates=[[1,1,-1,-1,1,1,-1,-1],[1,1,-1,-1,-1,-1,1,1],[-1,-1,1,1,1,1,-1,-1],[-1,-1,1,1,-1,-1,1,1]];
 if(!Array.isArray(cue)||cue.length!==8||cue.some(x=>![-1,0,1].includes(x)))throw Error("invalid cue");
 const distance=(p,lo,hi)=>p.slice(lo,hi).reduce((s,x,i)=>s+(cue[i+lo]!==0&&cue[i+lo]!==x?1:0),0);
 const parentScores=[distance(templates[0],0,4),distance(templates[2],0,4)];
 if(parentScores[0]===parentScores[1])return null;
 const parent=parentScores[0]<parentScores[1]?0:1;
 const a=2*parent,b=a+1,x=distance(templates[a],4,8),y=distance(templates[b],4,8);
 if(x===y)return null;return templates[x<y?a:b].slice();
}

function workingMemory(events){
 if(!Array.isArray(events)||events.length>200||events.some(e=>!["write","hold","clear"].includes(e.op)||(e.op==="write"&&(!Number.isFinite(e.value)||Math.abs(e.value)>1))))throw Error("invalid memory commands");
 let x=0;return events.map(e=>{x=e.op==="clear"?0:e.op==="write"?e.value:.98*x;return x;});
}

function homeostasis(gain=.4){
 if(!Number.isFinite(gain)||gain<=0||gain>=2)throw Error("gain outside contraction range");
 let theta=0;const errors=[];
 for(let i=0;i<24;i++){const error=1-theta-.4;errors.push(Math.abs(error));theta+=gain*error;}
 return {initialError:errors[0],finalError:Math.abs(1-theta-.4),errors};
}

function filtering(){
 let seed=232032;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const N=1000,alpha=.2;let y=0,raw=0,filtered=0,maxDifference=0;const xs=[];
 for(let i=0;i<N;i++){const target=Math.sin(i*.015),x=target+2*(rand()-.5);xs.push(x);y=alpha*x+(1-alpha)*y;
  let reference=0;for(let j=0;j<=i;j++)reference+=alpha*xs[j]*(1-alpha)**(i-j);
  maxDifference=Math.max(maxDifference,Math.abs(y-reference));raw+=(x-target)**2;filtered+=(y-target)**2;
 }
 return {samples:N,rawMSE:raw/N,filteredMSE:filtered/N,maxDifference};
}

function results(){
 const one=bidirectional({feedback:0}),two=bidirectional(),fine=bidirectional({dt:.005}),plastic=layered(),frozen=layered({learn:false}),compressed=layered({prune:true}),a=consolidation(),b=consolidation({rehearse:false}),f=filtering(),h=homeostasis(),wm=workingMemory([{op:"write",value:.8},{op:"hold"},{op:"hold"},{op:"clear"},{op:"hold"}]);
 return {one,two,fine,plastic:{counts:plastic.counts,final:plastic.final,updates:plastic.updates,events:plastic.events,edges:plastic.edges},frozen:{counts:frozen.counts,final:frozen.final,updates:frozen.updates},compressed:{counts:compressed.counts,events:compressed.events,edges:compressed.edges,identicalSpikes:JSON.stringify(compressed.spikes)===JSON.stringify(plastic.spikes)},consolidation:{rehearsal:a,control:b},hierarchy:{recall:hierarchy([1,0,-1,0,1,0,-1,0]),ambiguous:hierarchy([0,0,0,0,1,1,-1,-1])},working:wm,homeostasis:{initialError:h.initialError,finalError:h.finalError,monotone:h.errors.every((x,i)=>!i||x<=h.errors[i-1])},filter:f};
}

function regression(){
 const v=results(),checks=[];const ck=(n,c)=>{if(!c)throw Error("failed "+n);checks.push(n);};const reject=f=>{try{f();return false}catch{return true}};
 ck("feedback causal control",v.one.maxFeedback===0&&v.two.maxFeedback>0&&v.two.rate>v.one.rate);
 ck("feedback bounded",v.two.maxFeedback<=1.5&&v.fine.maxFeedback<=1.5);
 ck("coupling timestep comparison",Math.abs(v.fine.rate-v.two.rate)<.01&&v.fine.lifSpikes===v.two.lifSpikes);
 ck("online plasticity",v.plastic.updates>0&&v.plastic.final!==.5&&v.frozen.final===.5);
 ck("plasticity bounds",layered().history.every(w=>w>=0&&w<=1));
 ck("multilayer signal",v.plastic.counts.every(x=>x>0));
 ck("consolidation control",v.consolidation.rehearsal.long>0&&v.consolidation.control.long===0);
 ck("memory state bounds",Object.values(v.consolidation).every(x=>Object.values(x).every(y=>y>=0&&y<=1)));
 ck("hierarchical partial recall",v.hierarchy.recall.join(",")==="1,1,-1,-1,1,1,-1,-1");
 ck("hierarchical ambiguity abstains",v.hierarchy.ambiguous===null&&hierarchy([1,1,-1,-1,0,0,0,0])===null);
 ck("working memory decay",Math.abs(v.working[2]-.8*.98**2)<1e-14);
 ck("working memory reset",v.working[3]===0&&v.working[4]===0);
 ck("scalar controller contraction",v.homeostasis.monotone&&Math.abs(v.homeostasis.finalError-.6*.6**24)<1e-14);
 ck("unstable scalar gain rejected",reject(()=>homeostasis(2)));
 ck("seeded filter error reduction",v.filter.filteredMSE<v.filter.rawMSE);
 ck("filter convolution reference",v.filter.maxDifference<1e-12);
 ck("pruning reduces event deliveries",v.compressed.edges<v.plastic.edges&&v.compressed.events<v.plastic.events);
 ck("pruning preserves counts in fixture",v.compressed.counts.join(",")===v.plastic.counts.join(","));
 ck("pruning timing loss disclosed",v.compressed.identicalSpikes===false);
 ck("deterministic repeat",JSON.stringify(v)===JSON.stringify(results()));
 ck("invalid coupling rejected",reject(()=>bidirectional({feedback:4})));
 ck("invalid memory command rejected",reject(()=>workingMemory([{op:"write",value:NaN}])));
 return {checks,results:v};
}
export { bidirectional, layered, consolidation, hierarchy, workingMemory, homeostasis, filtering, results, regression };
