// JS-PHSE-111–118/120 v1.3.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Uniform-grid Gaussian IRF, deterministic synthetic noise,
// finite candidate grid and approximate discrete profile regions, not calibrated confidence intervals.
// BIC assumes independent known Gaussian errors. No global identifiability proof.
// STFT and weight ratio are signal proxies, not bond-order or polarization evidence.
// Rabi formula assumes coherent resonant two-level dynamics and fixed linear dipole.
// Gate is intentionally closed even with supplied booleans.
function finite(...v){if(v.some(x=>!Number.isFinite(x)))throw Error("Nonfinite input")}

function irf(sigma,dt){finite(sigma,dt);if(sigma<0||dt<=0||sigma/dt>1000)throw Error("Invalid instrument response");if(!sigma)return [1];const m=Math.ceil(5*sigma/dt),w=Array.from({length:2*m+1},(_,i)=>Math.exp(-.5*((i-m)*dt/sigma)**2)),s=w.reduce((a,b)=>a+b,0);return w.map(x=>x/s)}

function convolve(y,k){if(!Array.isArray(y)||!y.length||y.length>10000||!Array.isArray(k)||!k.length||k.length%2!==1||y.length*k.length>2e7)throw Error("Invalid convolution");y.forEach(x=>finite(x));k.forEach(x=>finite(x));const m=(k.length-1)/2;return y.map((_,i)=>k.reduce((s,w,j)=>s+w*(y[i+m-j]??0),0))}

function noise(n,sigma,seed=12345){finite(n,sigma,seed);if(!Number.isInteger(n)||n<0||n>100000||sigma<0||!Number.isSafeInteger(seed))throw Error("Invalid noise");let state=seed>>>0;const u=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return (state+.5)/4294967296};return Array.from({length:n},()=>sigma*Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u()))}

function transient(t,r,d,family="riseDecay"){if(t<0)return 0;return family==="riseDecay"?-Math.expm1(-t/r)*Math.exp(-t/d):Math.exp(-t/d)}

function design(times,r,d,k,family){const m=(k.length-1)/2,dt=times[1]-times[0],extended=Array.from({length:times.length+2*m},(_,i)=>transient(times[0]+(i-m)*dt,r,d,family));return convolve(extended,k).slice(m,m+times.length)}

function fit(times,y,sigma,k,rises,decays,family="riseDecay",indices=null){
 if(!Array.isArray(times)||!Array.isArray(y)||times.length!==y.length||times.length<8||times.length>1000||!Array.isArray(rises)||!Array.isArray(decays)||!rises.length||!decays.length||!["riseDecay","decayOnly"].includes(family))throw Error("Invalid fit");
 finite(sigma);if(sigma<=0||times.length*k.length*rises.length*decays.length>2e7)throw Error("Fit budget");
 times.forEach((t,i)=>{finite(t,y[i]);if(i&&Math.abs(t-times[i-1]-(times[1]-times[0]))>1e-8)throw Error("Nonuniform time grid")});if(times[1]<=times[0])throw Error("Time order");
 rises.concat(decays).forEach(x=>{finite(x);if(x<=0)throw Error("Invalid grid")});
 const idx=indices??times.map((_,i)=>i);if(idx.length<5||new Set(idx).size!==idx.length||idx.some(i=>!Number.isInteger(i)||i<0||i>=times.length))throw Error("Invalid training indices");
 const grid=[];let best=null;
 for(const r of (family==="decayOnly"?[rises[0]]:rises))for(const d of decays){
 const x=design(times,r,d,k,family);let xx=0,xy=0;for(const i of idx){xx+=x[i]**2;xy+=x[i]*y[i]}if(xx===0)continue;
 const a=xy/xx,chi2=idx.reduce((s,i)=>s+((y[i]-a*x[i])/sigma)**2,0),row={r,d,a,chi2};grid.push(row);if(!best||chi2<best.chi2)best=row}
 if(!best)throw Error("Unidentifiable fit");const p=family==="riseDecay"?3:2;return {status:"FINITE_GRID_SYNTHETIC",family,best,grid,bic:best.chi2+p*Math.log(idx.length),prediction:design(times,best.r,best.d,k,family).map(x=>x*best.a)}
}

function profile(f,delta=3.841458820694124){
 finite(delta);if(delta<0||!f?.grid?.length)throw Error("Invalid profile");const accepted=f.grid.filter(r=>r.chi2<=f.best.chi2+delta),bounds=key=>[Math.min(...accepted.map(x=>x[key])),Math.max(...accepted.map(x=>x[key]))];const r=bounds("r"),d=bounds("d"),edge=key=>[Math.min(...f.grid.map(x=>x[key])),Math.max(...f.grid.map(x=>x[key]))];return {status:"DISCRETE_PROFILE_REGION_NOT_CERTIFIED_CI",r,d,accepted:accepted.length,edgeLimited:r.some((x,i)=>x===edge("r")[i])||d.some((x,i)=>x===edge("d")[i])}}

function stft(y,dt,window,hop){finite(dt,window,hop);if(!Array.isArray(y)||y.length>8192||dt<=0||!Number.isInteger(window)||window<8||window>512||!Number.isInteger(hop)||hop<1||window>y.length)throw Error("Invalid STFT");y.forEach(x=>finite(x));const w=Array.from({length:window},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/window)),norm=w.reduce((a,b)=>a+b,0),frames=[];for(let start=0;start+window<=y.length;start+=hop){const bins=[];for(let k=0;k<=Math.floor(window/2);k++){let re=0,im=0;for(let j=0;j<window;j++){const p=2*Math.PI*j*k/window;re+=y[start+j]*w[j]*Math.cos(p);im-=y[start+j]*w[j]*Math.sin(p)}bins.push({frequency:k/(window*dt),amplitude:Math.hypot(re,im)*(k===0||(window%2===0&&k===window/2)?1:2)/norm})}frames.push({center_fs:(start+(window-1)/2)*dt,bins})}return frames}

function transfer(low,high,threshold){finite(low,high,threshold);if(low<0||high<0||threshold<0||threshold>1||low+high===0)throw Error("Invalid spectral weights");const fraction=high/(low+high);return {fraction,flag:fraction>=threshold,status:"SPECTRAL_PROXY_NOT_PHASE_IDENTIFICATION"}}

function rabi(theta,area){finite(theta,area);return Math.sin(area*Math.cos(theta)/2)**2}

function calibrationGate({signature=false,rawData=false,irfMeasured=false}={}){return {status:"HOLD_EXPERIMENTAL_REVIEW",signatureVerified:signature===true,rawDataPresent:rawData===true,instrumentMeasured:irfMeasured===true,experimentalCertified:false,productionReady:false}}

function selfTest(){const checks=[];function c(name,v,l=1e-10){if(!Number.isFinite(v)||Math.abs(v)>l)throw Error(name+": "+v);checks.push({name,value:v,limit:l})}
 const k=irf(4,2);c("kernel normalized",k.reduce((a,b)=>a+b,0)-1);c("kernel symmetry",Math.max(...k.map((x,i)=>Math.abs(x-k[k.length-1-i]))));c("delta identity",convolve([1,2,3],irf(0,2))[1]-2);const imp=Array(81).fill(0);imp[40]=1;const z=convolve(imp,k);c("impulse area",z.reduce((a,b)=>a+b,0)-1);c("impulse center",z.indexOf(Math.max(...z))-40,0);
 const n=noise(1000,.02,7);c("noise reproducible",Math.max(...n.map((v,i)=>Math.abs(v-noise(1000,.02,7)[i]))));c("noise zero",Math.max(...noise(20,0)));c("noise mean",n.reduce((a,b)=>a+b,0)/n.length,.003);c("noise RMS",Math.sqrt(n.reduce((a,b)=>a+b*b,0)/n.length)-.02,.003);
 const t=Array.from({length:101},(_,i)=>-40+4*i),ker=irf(4,4),clean=design(t,30,180,ker,"riseDecay").map(x=>.7*x),eps=noise(t.length,.01,42),y=clean.map((x,i)=>x+eps[i]),rs=[15,20,25,30,35,40,45],ds=[100,120,150,180,210,240,270],idx=t.map((_,i)=>i).filter(i=>i%4!==0),hold=t.map((_,i)=>i).filter(i=>i%4===0);
 const exact=fit(t,clean,.01,ker,rs,ds);c("exact rise",exact.best.r-30);c("exact decay",exact.best.d-180);c("exact amplitude",exact.best.a-.7);
 const f=fit(t,y,.01,ker,rs,ds,"riseDecay",idx),alt=fit(t,y,.01,ker,rs,ds,"decayOnly",idx),region=profile(f),rmse=Math.sqrt(hold.reduce((a,i)=>a+(f.prediction[i]-y[i])**2,0)/hold.length);c("noisy rise",f.best.r-30,10);c("noisy decay",f.best.d-180,30);c("holdout rmse",rmse,.025);c("model preference",f.bic<alt.bic?0:1,0);c("profile includes best",region.r[0]<=f.best.r&&region.r[1]>=f.best.r&&region.d[0]<=f.best.d&&region.d[1]>=f.best.d?0:1,0);c("profile nonempty",region.accepted>0?0:1,0);
 const samples=Array.from({length:128},(_,i)=>.8*Math.cos(2*Math.PI*8*i/64)),frames=stft(samples,1,64,32);c("STFT frame count",frames.length-3,0);for(const [i,a] of frames.entries()){const peak=a.bins.reduce((x,y)=>x.amplitude>y.amplitude?x:y);c("STFT frequency "+i,peak.frequency-.125);c("STFT amplitude "+i,peak.amplitude-.8)}
 c("transfer ratio",transfer(2,3,.5).fraction-.6);c("transfer flag",transfer(2,3,.5).flag?0:1,0);c("transfer below",transfer(3,2,.5).flag?1:0,0);
 c("parallel pi pulse",rabi(0,Math.PI)-1);c("orthogonal pulse",rabi(Math.PI/2,Math.PI));c("zero pulse",rabi(0,0));c("certification closed",calibrationGate({signature:true,rawData:true,irfMeasured:true}).experimentalCertified?1:0,0);
 for(const [name,fn] of [["negative IRF",()=>irf(-1,1)],["even convolution",()=>convolve([1],[1,1])],["bad noise",()=>noise(2,-1)],["zero spectral weight",()=>transfer(0,0,.5)],["bad STFT",()=>stft([1,2],1,8,1)],["negative sigma",()=>fit(t,y,-1,ker,rs,ds)]]){let ok=false;try{fn()}catch{ok=true}c("reject "+name,ok?0:1,0)}
 return {status:"PASS",checks,fit:f.best,region,holdoutRMSE:rmse,bic:f.bic,alternativeBIC:alt.bic,train:idx.length,holdout:hold.length}
}
export {irf,convolve,noise,design,fit,profile,stft,transfer,rabi,calibrationGate,selfTest};
