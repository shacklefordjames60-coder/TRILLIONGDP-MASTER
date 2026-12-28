// SCI-NETv2.3: deterministic bounded research reference; no hardware or deployment.
function simulate({kinds,edges=[],drive=[],pulses=[],dt=.5,duration=400,adapt=false}={}) {
  const finite=Number.isFinite, n=kinds?.length;
  if(!Number.isInteger(n)||n<1||n>32||!kinds.every(k=>k==="E"||k==="I")) throw Error("invalid neuron types");
  if(!finite(dt)||dt<.1||dt>1||!finite(duration)||duration<=0||duration>2000||Math.abs(duration/dt-Math.round(duration/dt))>1e-8) throw Error("invalid time grid");
  const steps=Math.round(duration/dt);
  const node=i=>Number.isInteger(i)&&i>=0&&i<n;
  if(drive.length!==n||!drive.every(x=>finite(x)&&Math.abs(x)<=50)||typeof adapt!=="boolean") throw Error("invalid drive or adaptation");
  if(edges.length>256||pulses.length>128) throw Error("size limit");
  const seen=new Set(),out=Array.from({length:n},()=>[]);
  for(const {pre,post,w} of edges) {
    if(!node(pre)||!node(post)||!finite(w)||Math.abs(w)>30||w===0||(kinds[pre]==="E"?w<0:w>0)||seen.has(`${pre}:${post}`)) throw Error("invalid signed synapse");
    seen.add(`${pre}:${post}`);out[pre].push({post,w});
  }
  for(const {node:i,start,end,amplitude} of pulses) if(!node(i)||!finite(start)||!finite(end)||!finite(amplitude)||start<0||end<=start||end>duration||Math.abs(amplitude)>50||Math.abs(start/dt-Math.round(start/dt))>1e-8||Math.abs(end/dt-Math.round(end/dt))>1e-8) throw Error("invalid pulse");
  const v=Array(n).fill(-65),theta=Array(n).fill(-50),a=Array(n).fill(0),rate=Array(n).fill(0),trace=Array(n).fill(0),exc=Array(n).fill(0),inh=Array(n).fill(0),refrac=Array(n).fill(0),spikes=Array.from({length:n},()=>[]);
  let pending=Array(n).fill(false),events=0,maxTrace=0;
  const es=Math.exp(-dt/8),em=Math.exp(-dt/20),ea=Math.exp(-dt/100),er=Math.exp(-dt/200),et=Math.exp(-dt/50);
  for(let k=0;k<steps;k++){
    const t=k*dt,external=drive.slice(),next=Array(n).fill(false);
    for(const p of pulses) if(t>=p.start-1e-9&&t<p.end-1e-9) external[p.node]+=p.amplitude;
    for(let i=0;i<n;i++){exc[i]*=es;inh[i]*=es;}
    for(let i=0;i<n;i++) if(pending[i]) for(const e of out[i]){if(e.w>0)exc[e.post]+=e.w;else inh[e.post]+=e.w;events++;}
    for(let i=0;i<n;i++){
      if(Math.abs(external[i])>50) throw Error("combined drive outside reference bounds");
      a[i]*=ea;rate[i]*=er;trace[i]*=et;
      const d=30*Math.tanh(exc[i]/30)+30*Math.tanh(inh[i]/30);
      const target=-65+external[i]+d-a[i];
      if(refrac[i]>0){v[i]=-65;refrac[i]=Math.max(0,refrac[i]-dt);}
      else{
        v[i]=target+(v[i]-target)*em;
        if(v[i]>=theta[i]){next[i]=true;spikes[i].push((k+1)*dt);v[i]=-65;refrac[i]=2;rate[i]+=5;trace[i]+=1;if(adapt)a[i]+=3;}
      }
      if(adapt)theta[i]=Math.max(-55,Math.min(-40,theta[i]+dt*.0005*(rate[i]-20)));
      if(![v[i],theta[i],trace[i],a[i],exc[i],inh[i],rate[i]].every(finite))throw Error("nonfinite state");
      maxTrace=Math.max(maxTrace,trace[i]);
    }
    pending=next;
  }
  return {spikes,counts:spikes.map(s=>s.length),trace,threshold:theta,voltage:v,events,neuronUpdates:n*steps,maxTrace,dt,duration};
}
function scenarios(){
 const base={kinds:["E","E","I"],drive:[25,13,12],edges:[{pre:0,post:1,w:18},{pre:0,post:2,w:20}],duration:400};
 const excitation=simulate(base);
 const inhibition=simulate({...base,edges:[...base.edges,{pre:2,post:1,w:-20}]});
 const adaptive=simulate({...base,edges:[...base.edges,{pre:2,post:1,w:-20}],adapt:true});
 const early=simulate({kinds:["E"],drive:[0],pulses:[{node:0,start:20,end:100,amplitude:35}],duration:300});
 const late=simulate({kinds:["E"],drive:[0],pulses:[{node:0,start:160,end:240,amplitude:35}],duration:300});
 return {excitation,inhibition,adaptive,early,late};
}
export { simulate, scenarios };
