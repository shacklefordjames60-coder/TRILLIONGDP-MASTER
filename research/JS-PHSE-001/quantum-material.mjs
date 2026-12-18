// JS-PHSE-061–070 / v0.8.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. 061 coupled harmonic proxy, not microscopic electron-phonon Hamiltonian.
// 062 Ramsey sensitivity per fixed trial (not per total acquisition time). 063 resonant RWA Gaussian area, fluence in model units.
// 064 sampled dwell detection, not physical hidden-phase confirmation. 065 assumed polynomial triple well.
// 066 discrete equilibrium occupancies, not phase diagram. 067 static two-level nonlinear response.
// 068 sampled DFT, no experimental trace; 069 diagonal intensity transmission for linear polarization.
// 070 gated report of separate illustrative submodels; no calibrated state-to-optics linkage.
function fin(...xs){if(xs.some(x=>!Number.isFinite(x)))throw Error("Nonfinite input");}

function normalModes(a,b,c){fin(a,b,c);if(a<=0||b<=0||c*c>=a*b)throw Error("Unstable harmonic model");const d=Math.hypot(a-b,2*c),hi=(a+b+d)/2,lo=(a*b-c*c)/hi;return {status:"MASS_NORMALIZED_COUPLED_OSCILLATOR_PROXY",omega:[Math.sqrt(lo),Math.sqrt(hi)],squared:[lo,hi]};}

function coherenceOpt(gamma,tMax){fin(gamma,tMax);if(gamma<0||tMax<=0)throw Error("Invalid coherence parameters");const t=gamma===0?tMax:Math.min(tMax,1/gamma);return {status:"RAMSEY_SENSITIVITY_PROXY",t,visibility:Math.exp(-gamma*t),score:t*t*Math.exp(-2*gamma*t)};}

function pulseSweep(sigmas,angle=Math.PI,peakLimit=Infinity){
 if(!Array.isArray(sigmas)||!sigmas.length||sigmas.length>1000||!Number.isFinite(angle)||angle<=0||!(peakLimit>0))throw Error("Invalid pulse sweep");
 const candidates=sigmas.map(s=>{fin(s);if(s<=0)throw Error("Invalid sigma");const peak=angle/(Math.sqrt(2*Math.PI)*s);return {sigma_fs:s,peak_per_fs:peak,fluenceProxy:peak*peak*s*Math.sqrt(Math.PI),population:Math.sin(angle/2)**2,feasible:peak<=peakLimit};});const best=candidates.filter(x=>x.feasible).reduce((a,b)=>!a||b.fluenceProxy<a.fluenceProxy?b:a,null);
 return {status:"RESONANT_RWA_IDEAL_PULSE_AREA",candidates,best};
}

function detect(rows,threshold,dwell){
 fin(threshold,dwell);if(dwell<0||!Array.isArray(rows)||rows.length<2||rows.length>100000)throw Error("Invalid detection");let since=null,events=[];
 rows.forEach((r,i)=>{fin(r.t,r.q);if(i&&r.t<=rows[i-1].t)throw Error("Invalid time");if(r.q>=threshold){if(since===null)since=r.t;if(r.t-since>=dwell&&!events.some(e=>e.start===since))events.push({start:since,confirmed:r.t});}else since=null;});
 return {status:"SAMPLED_THRESHOLD_EVENTS_NOT_PHASE_PROOF",events};
}

function tripleWell(q,A=1){fin(q,A);if(A<=0)throw Error("Invalid scale");return A*q*q*(q*q-1)**2;}

function thermalOccupancy(energies,T){fin(T);if(T<=0||!Array.isArray(energies)||!energies.length||energies.length>10000)throw Error("Invalid states");energies.forEach(x=>fin(x));const m=Math.min(...energies),w=energies.map(E=>Math.exp(-(E-m)/(8.617333262e-5*T))),z=w.reduce((a,b)=>a+b,0);return {status:"DISCRETE_BOLTZMANN_MODEL",probabilities:w.map(x=>x/z)};}

function nonlinear(J,F){fin(J,F);if(J<=0)throw Error("Invalid hopping");return {status:"STATIC_TWO_LEVEL_RESPONSE",polarization:F/(4*Math.hypot(J,F/2)),linear:1/(4*J),cubic:-1/(32*J**3)};}

function reconstruct(samples,dt){
 fin(dt);if(dt<=0||!Array.isArray(samples)||samples.length<4||samples.length>4096)throw Error("Invalid trace");samples.forEach(x=>fin(x));const n=samples.length,bins=[];
 for(let k=0;k<=Math.floor(n/2);k++){let re=0,im=0;for(let j=0;j<n;j++){const p=2*Math.PI*k*j/n;re+=samples[j]*Math.cos(p);im-=samples[j]*Math.sin(p);}const factor=k===0||(n%2===0&&k===n/2)?1:2;bins.push({frequency_per_fs:k/(n*dt),amplitude:factor*Math.hypot(re,im)/n});}
 return {status:"SAMPLED_DFT_NOT_EXPERIMENTAL",bins};
}

function polarTransmission(theta,Tx,Ty){fin(theta,Tx,Ty);if(Tx<0||Tx>1||Ty<0||Ty>1)throw Error("Invalid transmission");return Tx*Math.cos(theta)**2+Ty*Math.sin(theta)**2;}

function twin(p={}){
 const modes=normalModes(p.a??1,p.b??2,p.c??.2),thermal=thermalOccupancy(p.energies??[0,.05,.1],p.T??300),optical=polarTransmission(p.theta??0,p.Tx??.9,p.Ty??.2);
 return {status:"ILLUSTRATIVE_UNCOUPLED_SUBMODELS",modes,thermal,optical,gates:{stateToOptics:false,experimentalCertified:false,deviceReady:false}};
}

function selfTest(){const checks=[];function c(n,v,l=1e-10){if(!Number.isFinite(v)||Math.abs(v)>l)throw Error(n+": "+v);checks.push({name:n,value:v,limit:l});}
 const m=normalModes(1,2,.2);c("mode trace",m.squared[0]+m.squared[1]-3);c("mode determinant",m.squared[0]*m.squared[1]-1.96);c("uncoupled frequency",normalModes(1,4,0).omega[1]-2);
 const coh=coherenceOpt(.05,100);c("Ramsey optimum",coh.t-20);c("Ramsey visibility",coh.visibility-Math.exp(-1));c("finite duration",coherenceOpt(0,30).t-30);c("bounded optimum",coherenceOpt(.05,10).t-10);
 const p=pulseSweep([1,2,4],Math.PI,1);c("pulse target population",p.best.population-1);c("lowest sampled fluence",p.best.sigma_fs-4);c("peak bound",p.candidates[0].feasible?1:0,0);c("no feasible pulse",pulseSweep([1],Math.PI,.1).best===null?0:1,0);
 const e=detect([{t:0,q:0},{t:1,q:1},{t:2,q:1},{t:3,q:0},{t:4,q:1},{t:5,q:0}],.5,1);c("persistent event count",e.events.length-1,0);c("dwell event time",e.events[0].confirmed-2);
 for(const q of [-1,0,1])c("triple well "+q,tripleWell(q));c("triple well barrier",tripleWell(1/Math.sqrt(3))-4/27);
 const t=thermalOccupancy([0,.05,.1],300);c("thermal normalization",t.probabilities.reduce((a,b)=>a+b,0)-1);c("thermal ratio",t.probabilities[1]/t.probabilities[0]-Math.exp(-.05/(8.617333262e-5*300)));c("equal energies",thermalOccupancy([1,1],300).probabilities[0]-.5);
 const J=.12,F=1e-4,n=nonlinear(J,F);c("odd polarization",n.polarization+nonlinear(J,-F).polarization);c("linear response",n.polarization/F-n.linear,1e-6);c("cubic response",(n.polarization-n.linear*F)/F**3-n.cubic,1e-5);
 const N=64,dt=.5,trace=Array.from({length:N},(_,i)=>.7*Math.cos(2*Math.PI*5*i/N)),s=reconstruct(trace,dt),peak=s.bins.reduce((a,b)=>a.amplitude>b.amplitude?a:b);c("DFT frequency",peak.frequency_per_fs-5/(N*dt));c("DFT amplitude",peak.amplitude-.7);c("DFT DC",s.bins[0].amplitude);c("DFT Nyquist",reconstruct(Array.from({length:N},(_,i)=>i%2?-1:1),dt).bins.at(-1).amplitude-1);
 c("polar x",polarTransmission(0,.9,.2)-.9);c("polar y",polarTransmission(Math.PI/2,.9,.2)-.2);c("polar 45",polarTransmission(Math.PI/4,.9,.2)-.55);c("isotropic",polarTransmission(.3,.7,.7)-.7);c("twin gated",twin().gates.deviceReady?1:0,0);
 for(const [name,f] of [["unstable mode",()=>normalModes(1,1,2)],["negative rate",()=>coherenceOpt(-1,10)],["zero temp",()=>thermalOccupancy([0],0)],["bad polarization",()=>polarTransmission(0,2,1)],["duplicate time",()=>detect([{t:0,q:1},{t:0,q:1}],.5,0)]]){let ok=false;try{f()}catch{ok=true}c("reject "+name,ok?0:1,0);}
 return {status:"PASS",checks,modes:m,coherence:coh,pulse:p.best,thermal:t,spectrumPeak:peak,twin:twin()};}
export {normalModes,coherenceOpt,pulseSweep,detect,tripleWell,thermalOccupancy,nonlinear,reconstruct,polarTransmission,twin,selfTest};
