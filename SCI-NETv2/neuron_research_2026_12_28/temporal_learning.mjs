// SCI-NETv2.4: offline synthetic spike-train research reference.
function validateTrains(trains,duration){
  if(!Array.isArray(trains)||trains.length<1||trains.length>32||!Number.isFinite(duration)||duration<=0||duration>2000)throw Error("invalid train dimensions");
  for(const s of trains)if(!Array.isArray(s)||s.length>512||s.some((t,i)=>!Number.isFinite(t)||t<0||t>duration||(i>0&&t<=s[i-1])))throw Error("invalid spike train");
}

function replaySTDP(trains,edges,duration=400){
  validateTrains(trains,duration);
  if(!Array.isArray(edges)||edges.length>256)throw Error("invalid edge count");
  const n=trains.length,seen=new Set();
  const weights=edges.map(e=>{
    if(!Number.isInteger(e.pre)||!Number.isInteger(e.post)||e.pre<0||e.post<0||e.pre>=n||e.post>=n||e.pre===e.post||!Number.isFinite(e.w)||e.w<0||e.w>1||seen.has(`${e.pre}:${e.post}`))throw Error("invalid plastic excitatory edge");
    seen.add(`${e.pre}:${e.post}`);return {...e};
  });
  const events=trains.flatMap((s,i)=>s.map(t=>[t,i])).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  const trace=Array(n).fill(0);let prev=0,updates=0;
  for(let k=0;k<events.length;){
    const t=events[k][0],f=Math.exp(-(t-prev)/20);for(let i=0;i<n;i++)trace[i]*=f;
    const active=new Set();while(k<events.length&&events[k][0]===t)active.add(events[k++][1]);
    for(const e of weights){
      const delta=(active.has(e.post)?.01*trace[e.pre]:0)-(active.has(e.pre)?.012*trace[e.post]:0);
      if(delta!==0){e.w=Math.max(0,Math.min(1,e.w+delta));updates++;}
    }
    for(const i of active)trace[i]+=1;prev=t;
  }
  return {weights,updates,eventCount:events.length};
}

function prunePreview(edges,threshold=.05){
  if(!Array.isArray(edges)||edges.length>256||!Number.isFinite(threshold)||threshold<0||threshold>1||edges.some(e=>!Number.isFinite(e.w)||e.w<0||e.w>1))throw Error("invalid pruning parameters");
  return {kept:edges.filter(e=>e.w>=threshold).map(e=>({...e})),removed:edges.filter(e=>e.w<threshold).map(e=>({...e}))};
}

function features(trains,duration,mode="temporal"){
  validateTrains(trains,duration);
  if(mode!=="temporal"&&mode!=="count")throw Error("invalid feature mode");
  return trains.flatMap(s=>mode==="count"?[s.length]:[s.length,...[20,80].map(tau=>s.reduce((a,t)=>a+Math.exp(-(duration-t)/tau),0))]);
}

function fitCentroids(samples,duration,mode="temporal"){
  if(!Array.isArray(samples)||samples.length<2||samples.length>512)throw Error("invalid sample count");
  const grouped=[[],[]];
  for(const s of samples){if(s.label!==0&&s.label!==1)throw Error("invalid label");grouped[s.label].push(features(s.spikes,duration,mode));}
  if(grouped.some(g=>g.length===0))throw Error("both classes required");
  const dim=grouped[0][0].length;
  if(grouped.flat().some(v=>v.length!==dim))throw Error("dimension mismatch");
  return {duration,mode,centroids:grouped.map(g=>Array.from({length:dim},(_,i)=>g.reduce((a,v)=>a+v[i],0)/g.length))};
}

function predict(model,trains){
  const v=features(trains,model.duration,model.mode);
  if(model.centroids.length!==2||model.centroids.some(c=>c.length!==v.length||!c.every(Number.isFinite)))throw Error("invalid readout");
  const d=model.centroids.map(c=>c.reduce((s,x,i)=>s+(x-v[i])**2,0));
  return d[1]<d[0]?1:0;
}

function fixture(label,shift,jitter){
  const early=[35,50,65,80].map((t,i)=>t+shift+jitter*(i%2?1:-1));
  const late=[125,140,155,170].map((t,i)=>t+shift-jitter*(i%2?1:-1));
  return {label,spikes:label===0?[early,late]:[late,early]};
}

function benchmark(){
  const training=[0,1].flatMap(y=>Array.from({length:12},(_,i)=>fixture(y,i-6,i%3-1)));
  const heldout=[0,1].flatMap(y=>Array.from({length:20},(_,i)=>fixture(y,i<10?-20+i:8+i-10,3+i%4)));
  const temporal=fitCentroids(training,220),count=fitCentroids(training,220,"count");
  const assess=m=>{const confusion=[[0,0],[0,0]];for(const s of heldout)confusion[s.label][predict(m,s.spikes)]++;return {correct:confusion[0][0]+confusion[1][1],total:heldout.length,confusion};};
  const edge=[{pre:0,post:1,w:.5}];
  return {training:training.length,heldout:heldout.length,temporal:assess(temporal),countBaseline:assess(count),causal:replaySTDP([[10],[20]],edge).weights[0].w,antiCausal:replaySTDP([[20],[10]],edge).weights[0].w,simultaneous:replaySTDP([[10],[10]],edge).weights[0].w};
}
export { replaySTDP, prunePreview, features, fitCentroids, predict, fixture, benchmark };
