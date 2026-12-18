// JS-PHSE-022–030 / JS-PHSE-001 v0.4.0 research prototypes
// Attribution: JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. These are independent illustrative submodels, not a calibrated integrated MOF device.
// 022: alternative adiabatic onsite-coupled dimer E(q)=K*q^2/2-sqrt(J^2+(g*q)^2)-F*q.
// This is NOT the bond-coupled Hamiltonian of coupled.mjs. Symmetric bistability does not establish a metastable polar material.
// 023/029: quasistatic force hysteresis; modeled work is NOT optical switching energy, no time or retention predictions.
// 024/027: coherent normal-incidence passive multilayer optics, complex index n+ik, wavelength/thickness in nm.
// 025: ideal two-level transmission readout, no write/read dynamics or retention model.
// 026: affine calibration primitive tested on synthetic samples only, not experimental calibration.
// 028: illustrative direct-edge optical semiconductor proxy, not a calibrated digital twin.
// 030: ideal interferometer XOR truth table, not fabricated logic or a full computing system.
// Run node devices.mjs. No dependencies. Inspired by DOI 10.1103/x43y-61c1, not a reproduction.
function finite(x,name){if(!Number.isFinite(x))throw Error("Invalid "+name);return x;}

function params(o={}){
 const p={J:0.12,g:0.20,K:0.15,...o};for(const [k,v] of Object.entries(p))finite(v,k);
 if(p.J<=0||p.g<0||p.K<=0)throw Error("Invalid dimer");
 return p;
}

function potential(q,p,F=0){return p.K*q*q/2-Math.hypot(p.J,p.g*q)-F*q;}

function gradient(q,p,F=0){return p.K*q-p.g*p.g*q/Math.hypot(p.J,p.g*q)-F;}

function curvature(q,p){return p.K-p.g*p.g*p.J*p.J/Math.hypot(p.J,p.g*q)**3;}

function landscape(o={}){
 const p=params(o),{J,g,K}=p,r=g*g/(K*J);
 if(r<=1)return {classification:r===1?"CRITICAL_SINGLE_MINIMUM":"SINGLE_MINIMUM",p,minimum:0,barrier_eV:null,spinodalForce_eV:null};
 const q=Math.sqrt((g*g/K)**2-J*J)/g,qs=Math.sqrt((g*g*J*J/K)**(2/3)-J*J)/g;
 return {classification:"SYMMETRIC_BISTABILITY_MODEL",p,minima:[-q,q],barrier_eV:potential(0,p)-potential(q,p),spinodalForce_eV:-gradient(qs,p),spinodalCoordinate:qs};
}

function equilibrium(F,sign,o={}){
 const L=landscape(o),p=L.p;finite(F,"force");if(sign!==1&&sign!==-1)throw Error("Invalid branch");
 const bound=(p.g+Math.abs(F))/p.K+1;
 let lo=-bound,hi=bound;
 if(L.minima){const s=L.spinodalCoordinate;if(sign===1&&F>=-L.spinodalForce_eV){lo=s;}else if(sign===-1&&F<=L.spinodalForce_eV){hi=-s;}else if(F>0){lo=s;}else{hi=-s;}}
 if(gradient(lo,p,F)>1e-12||gradient(hi,p,F)<-1e-12)throw Error("Root not bracketed");
 for(let i=0;i<90;i++){const mid=(lo+hi)/2;if(gradient(mid,p,F)>0)hi=mid;else lo=mid;}
 const q=(lo+hi)/2;return {F,q,energy_eV:potential(q,p,F),curvature:curvature(q,p),branch:q>=0?1:-1};
}

function cycle(amplitude,o={},steps=400){
 finite(amplitude,"amplitude");if(amplitude<=0||!Number.isInteger(steps)||steps<4||steps>10000)throw Error("Invalid cycle");
 const L=landscape(o);if(!L.minima)throw Error("No double well");
 let sign=-1,work=0,prev=null,rows=[];
 for(let k=0;k<=2*steps;k++){
  const F=k<=steps?-amplitude+2*amplitude*k/steps:amplitude-2*amplitude*(k-steps)/steps;
  const r=equilibrium(F,sign,o);sign=r.branch;if(prev)work-=(prev.q+r.q)*(F-prev.F)/2;rows.push(r);prev=r;
 }
 return {status:"QUASISTATIC_MODEL_ONLY",rows,work_eV:work,returnsToStart:Math.abs(rows[0].q-rows.at(-1).q)<1e-10,switches:rows.slice(1).filter((r,i)=>r.branch!==rows[i].branch).length};
}

function switchingSweep(o={}){
 const L=landscape(o);if(!L.minima)return {status:"NO_BISTABILITY",candidates:[]};
 const candidates=[0.8,1.02,1.1,1.25,1.5,2].map(f=>{const amplitude=f*L.spinodalForce_eV,c=cycle(amplitude,o);return {amplitude,work_eV:c.work_eV,switches:c.switches,reversibleCycle:c.returnsToStart};});
 const viable=candidates.filter(c=>c.switches===2&&c.reversibleCycle);
 return {status:"QUASISTATIC_MODEL_ONLY",candidates,best:viable.reduce((a,b)=>!a||b.work_eV<a.work_eV?b:a,null)};
}

function cadd(a,b){return [a[0]+b[0],a[1]+b[1]];}

function csub(a,b){return [a[0]-b[0],a[1]-b[1]];}

function cmul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];}

function cdiv(a,b){const d=b[0]**2+b[1]**2;if(d===0)throw Error("Singular optical interface");return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d];}

function power(a){return a[0]**2+a[1]**2;}

function film(lambda,layers=[],n0=1,ns=1){
 for(const [k,v] of Object.entries({lambda,n0,ns}))if(finite(v,k)<=0)throw Error("Nonpositive "+k);
 if(!Array.isArray(layers)||layers.length>100)throw Error("Invalid layers");
 const n=[[n0,0],...layers.map(l=>{if(finite(l.n,"n")<=0||finite(l.k,"k")<0||finite(l.d,"d")<0)throw Error("Invalid passive layer");return [l.n,l.k];}),[ns,0]];
 const iface=(a,b)=>[cdiv(csub(a,b),cadd(a,b)),cdiv(cmul([2,0],a),cadd(a,b))];
 let [r,t]=iface(n.at(-2),n.at(-1));
 for(let j=layers.length-1;j>=0;j--){
  const l=layers[j],a=2*Math.PI*l.n*l.d/lambda,b=2*Math.PI*l.k*l.d/lambda,phase=[Math.exp(-b)*Math.cos(a),Math.exp(-b)*Math.sin(a)],phase2=cmul(phase,phase),[ri,ti]=iface(n[j],n[j+1]),den=cadd([1,0],cmul(ri,cmul(r,phase2)));
  t=cdiv(cmul(ti,cmul(phase,t)),den);r=cdiv(cadd(ri,cmul(r,phase2)),den);
 }
 const R=power(r),T=ns/n0*power(t),A=1-R-T;
 return {lambda_nm:lambda,R,T,A};
}

function tint(lambda=550,d=200){
 const clear=film(lambda,[{n:1.7,k:0.005,d}],1,1.5),dark=film(lambda,[{n:1.7,k:0.35,d}],1,1.5);
 return {status:"HYPOTHETICAL_OPTICAL_CONSTANTS",clear,dark,contrast:clear.T-dark.T};
}

function memory(bit,lambda=550,d=200){
 if(bit!==0&&bit!==1)throw Error("Invalid bit");
 const t=tint(lambda,d),threshold=(t.clear.T+t.dark.T)/2,signal=bit?t.dark.T:t.clear.T;
 if(t.contrast<=0)throw Error("No readable contrast");
 return {bit,signal,threshold,decoded:signal<threshold?1:0,margin:Math.abs(signal-threshold)};
}

function calibrate(samples){
 if(!Array.isArray(samples)||samples.length<3||samples.length>10000)throw Error("Need calibration samples");
 const n=samples.length;for(const s of samples){finite(s.x,"x");finite(s.y,"y");}
 const mx=samples.reduce((a,s)=>a+s.x,0)/n,my=samples.reduce((a,s)=>a+s.y,0)/n;
 let xx=0,xy=0;for(const s of samples){xx+=(s.x-mx)**2;xy+=(s.x-mx)*(s.y-my);}
 if(xx<=0)throw Error("Unidentifiable calibration");
 const slope=xy/xx,intercept=my-slope*mx;
 return {slope,intercept,rmse:Math.sqrt(samples.reduce((a,s)=>a+(s.y-intercept-slope*s.x)**2,0)/n)};
}

function semiconductor(o={}){
 const p={gap_eV:1.5,edgeScale_per_nm:0.002,backgroundIndex:2,thickness_nm:200,lambda_nm:550,...o};for(const [k,v] of Object.entries(p))finite(v,k);
 if(p.gap_eV<=0||p.edgeScale_per_nm<0||p.backgroundIndex<=0||p.thickness_nm<0||p.lambda_nm<=0)throw Error("Invalid semiconductor proxy");
 const E=1239.841984/p.lambda_nm,alpha=p.edgeScale_per_nm*Math.sqrt(Math.max(0,E-p.gap_eV)),k=alpha*p.lambda_nm/(4*Math.PI);
 return {status:"ILLUSTRATIVE_DIRECT_EDGE_PROXY",photonEnergy_eV:E,alpha_per_nm:alpha,k,...film(p.lambda_nm,[{n:p.backgroundIndex,k,d:p.thickness_nm}])};
}

function xor(a,b,eff=1){
 if(![0,1].includes(a)||![0,1].includes(b)||!Number.isFinite(eff)||eff<0||eff>1)throw Error("Invalid photonic logic");
 const phase=Math.PI*(a-b),cross=eff*Math.sin(phase/2)**2,bar=eff*Math.cos(phase/2)**2;
 return {a,b,cross,bar,loss:1-eff,decoded:eff===0?null:cross>bar?1:0};
}

function selfTest(){
 const checks=[];function check(name,value,limit=1e-10){if(!Number.isFinite(value)||Math.abs(value)>limit)throw Error(name+": "+value+" > "+limit);checks.push({name,value,limit});}
 const L=landscape(),p=L.p,q=L.minima[1];
 check("stationary wells",gradient(q,p));check("stationary center",gradient(0,p));check("well curvature",curvature(q,p)>0?0:1,0);check("center instability",curvature(0,p)<0?0:1,0);
 check("symmetric wells",potential(q,p)-potential(-q,p));check("positive barrier",L.barrier_eV>0?0:1,0);
 check("spinodal curvature",curvature(L.spinodalCoordinate,p));check("spinodal force",gradient(L.spinodalCoordinate,p,-L.spinodalForce_eV));
 check("single well control",landscape({g:0.01}).classification==="SINGLE_MINIMUM"?0:1,0);
 check("critical control",landscape({J:1,g:1,K:1}).classification==="CRITICAL_SINGLE_MINIMUM"?0:1,0);
 const low=cycle(0.8*L.spinodalForce_eV),high=cycle(1.25*L.spinodalForce_eV),fine=cycle(1.25*L.spinodalForce_eV,{},1600);
 check("subthreshold no switching",low.switches,0);check("superthreshold two switches",high.switches-2,0);check("cycle state restoration",high.returnsToStart?0:1,0);check("positive hysteretic work",high.work_eV>0?0:1,0);check("cycle grid sensitivity",high.work_eV-fine.work_eV,0.002);
 const opt=switchingSweep();check("sweep viable",opt.best?.switches===2?0:1,0);
 const bare=film(550,[],1,1.5);check("Fresnel R",bare.R-0.04);check("Fresnel T",bare.T-0.96);
 const zero=film(550,[{n:2,k:0,d:0}],1,1.5);check("zero thickness equivalence",zero.T-bare.T);
 const ar=film(550,[{n:Math.sqrt(1.5),k:0,d:550/(4*Math.sqrt(1.5))}],1,1.5);check("quarter-wave antireflection",ar.R);
 const multi=film(550,[{n:2,k:0,d:100},{n:1.3,k:0,d:200}],1,1.5);check("lossless multilayer conservation",multi.R+multi.T-1);
 const absorptive=film(550,[{n:1.7,k:0.3,d:200},{n:2,k:0.1,d:100}],1,1.5);check("passive multilayer",absorptive.A>=0&&absorptive.T>=0&&absorptive.R>=0?0:1,0);
 const opaque=film(550,[{n:2,k:2,d:1e6}]);check("opaque layer stable",opaque.T,1e-12);
 const t=tint();check("hypothetical tint contrast",t.contrast>0?0:1,0);
 for(const bit of [0,1]){const m=memory(bit);check("memory read "+bit,m.decoded-bit,0);check("memory margin "+bit,m.margin>0?0:1,0);}
 const fit=calibrate([0,1,2,3].map(x=>({x,y:0.2+0.7*x})));check("synthetic slope",fit.slope-0.7);check("synthetic intercept",fit.intercept-0.2);check("synthetic holdout",fit.intercept+fit.slope*4-3);
 check("below-gap absorption",semiconductor({lambda_nm:1000}).alpha_per_nm,0);check("above-gap absorption",semiconductor().alpha_per_nm>0?0:1,0);
 for(const a of [0,1])for(const b of [0,1]){const r=xor(a,b,0.9);check("XOR "+a+b,r.decoded-(a^b),0);check("logic power "+a+b,r.cross+r.bar+r.loss-1);}
 check("zero efficiency unreadable",xor(1,0,0).decoded===null?0:1,0);
 for(const [name,f] of [["gain layer",()=>film(550,[{n:1,k:-1,d:1}])],["invalid dimer",()=>landscape({K:0})],["singular fit",()=>calibrate([{x:1,y:1},{x:1,y:2},{x:1,y:3}])]]){let ok=false;try{f()}catch{ok=true}check("reject "+name,ok?0:1,0);}
 return {status:"PASS",checks,landscape:L,sweep:opt,tint:t,semiconductor:semiconductor(),cycle:{coarseWork:high.work_eV,fineWork:fine.work_eV}};
}
export {landscape,equilibrium,cycle,switchingSweep,film,tint,memory,calibrate,semiconductor,xor,selfTest};
if(typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href) console.log(JSON.stringify(selfTest(),null,2));
