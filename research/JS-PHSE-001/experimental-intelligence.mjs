// JS-PHSE-121–128/130 v1.4.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Stationary AR(1) innovations and whitening, discrete prior masses,
// IID mean bootstrap (not correlated-data coverage), local adaptive search, single-particle bond expectation,
// ideal qubit Pauli tomography, single Lorentz oscillator synthetic fit, median absolute deviation screening.
// No measured data, microscopic material reconstruction, global optimum proof, or certification.
function finite(...v){if(v.some(x=>!Number.isFinite(x)))throw Error("Nonfinite input")}

function vector(x,min=1){if(!Array.isArray(x)||x.length<min||x.length>10000)throw Error("Invalid vector");x.forEach(v=>finite(v));}

function ar1(innovations,sigma,rho){vector(innovations);finite(sigma,rho);if(sigma<=0||Math.abs(rho)>=1)throw Error("Invalid AR1");const y=[sigma*innovations[0]],a=sigma*Math.sqrt(1-rho*rho);for(let i=1;i<innovations.length;i++)y.push(rho*y[i-1]+a*innovations[i]);return y}

function whiten(residual,sigma,rho){vector(residual);finite(sigma,rho);if(sigma<=0||Math.abs(rho)>=1)throw Error("Invalid AR1");return residual.map((x,i)=>i?(x-rho*residual[i-1])/(sigma*Math.sqrt(1-rho*rho)):x/sigma)}

function posterior(rows){if(!Array.isArray(rows)||!rows.length||rows.length>10000)throw Error("Invalid posterior grid");rows.forEach(r=>{finite(r.x,r.chi2,r.prior);if(r.chi2<0||r.prior<=0)throw Error("Invalid mass")});const log=rows.map(r=>Math.log(r.prior)-r.chi2/2),m=Math.max(...log),w=log.map(x=>Math.exp(x-m)),sum=w.reduce((a,b)=>a+b,0),mass=rows.map((r,i)=>({...r,p:w[i]/sum})).sort((a,b)=>a.x-b.x);
 const q=p=>{let s=0;for(const r of mass){s+=r.p;if(s>=p)return r.x}return mass.at(-1).x};return {status:"DISCRETE_POSTERIOR_CONDITIONAL_ON_PRIOR",mass,mean:mass.reduce((s,r)=>s+r.x*r.p,0),interval:[q(.025),q(.975)]}}

function rng(seed){if(!Number.isSafeInteger(seed))throw Error("Invalid seed");let s=seed>>>0;return ()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return (s+.5)/4294967296}}

function bootstrapMean(values,B=1000,seed=42){vector(values,2);if(!Number.isSafeInteger(B)||B<100||B>10000||B*values.length>2e6)throw Error("Invalid bootstrap budget");const u=rng(seed),draw=[];for(let j=0;j<B;j++){let s=0;for(let i=0;i<values.length;i++)s+=values[Math.floor(u()*values.length)];draw.push(s/values.length)}draw.sort((a,b)=>a-b);return {status:"IID_PERCENTILE_BOOTSTRAP_MEAN_ONLY",B,mean:values.reduce((a,b)=>a+b,0)/values.length,interval:[draw[Math.floor(.025*(B-1))],draw[Math.ceil(.975*(B-1))]]}}

function refine(fn,lo,hi,points=21,rounds=4){finite(lo,hi,points,rounds);if(typeof fn!=="function"||lo>=hi||!Number.isSafeInteger(points)||points<3||points>201||!Number.isSafeInteger(rounds)||rounds<1||rounds>10)throw Error("Invalid search");let best=null,history=[];for(let j=0;j<rounds;j++){const h=(hi-lo)/(points-1),rows=Array.from({length:points},(_,i)=>{const x=i===points-1?hi:lo+i*h,y=fn(x);finite(y);return {x,y}});const k=rows.reduce((best,r,i)=>r.y<rows[best].y?i:best,0);best=rows[k];history.push({lo,hi,step:h,best});lo=rows[Math.max(0,k-1)].x;hi=rows[Math.min(points-1,k+1)].x;}return {status:"LOCAL_ADAPTIVE_GRID_NOT_GLOBAL_CERTIFICATE",best,history}}

function bondOrder(re,im){vector(re,2);vector(im,2);if(re.length!==im.length)throw Error("Shape mismatch");const norm=re.reduce((s,x,i)=>s+x*x+im[i]*im[i],0);if(Math.abs(norm-1)>1e-8)throw Error("Require normalized state");const bonds=re.slice(1).map((x,i)=>2*(re[i]*x+im[i]*im[i+1]));return {status:"SINGLE_PARTICLE_BOND_EXPECTATION",bonds,staggered:bonds.reduce((s,v,i)=>s+(i%2?-1:1)*v,0)}}

function tomography(x,y,z){finite(x,y,z);const r=Math.hypot(x,y,z);if(r>1+1e-12)throw Error("Nonphysical Bloch vector");return {status:"IDEAL_QUBIT_PAULI_RECONSTRUCTION",rho:{p0:(1+z)/2,p1:(1-z)/2,re:x/2,im:-y/2},eigenvalues:[(1-r)/2,(1+r)/2],purity:(1+r*r)/2}}

function dielectricFit(model,rows,energies,widths,background=1){if(typeof model!=="function"||!Array.isArray(rows)||rows.length<3||rows.length>1000||!Array.isArray(energies)||!energies.length||!Array.isArray(widths)||!widths.length||rows.length*energies.length*widths.length>2e6)throw Error("Invalid fit");finite(background);if(background<=0)throw Error("Invalid background");rows.forEach(r=>{finite(r.E,r.re,r.im);if(r.E<0)throw Error("Invalid photon energy")});let best=null;for(const E0 of energies)for(const gamma of widths){finite(E0,gamma);if(E0<=0||gamma<=0)throw Error("Invalid oscillator grid");const v=rows.map(r=>model(r.E,background,[{E0,gamma,f:1}]));let xx=0,xy=0;for(let i=0;i<v.length;i++){const a=v[i].re-background,b=v[i].im;xx+=a*a+b*b;xy+=a*(rows[i].re-background)+b*rows[i].im}if(xx===0)continue;const f=Math.max(0,xy/xx),sse=rows.reduce((s,r)=>{const p=model(r.E,background,[{E0,gamma,f}]);return s+(p.re-r.re)**2+(p.im-r.im)**2},0);if(!best||sse<best.sse)best={E0,gamma,f,sse}}if(!best)throw Error("No fit");return {status:"SINGLE_OSCILLATOR_GRID_SYNTHETIC",...best}}

function median(x){vector(x);const a=x.slice().sort((a,b)=>a-b),m=Math.floor(a.length/2);return a.length%2?a[m]:(a[m-1]+a[m])/2}

function outliers(x,threshold=3.5){vector(x,3);finite(threshold);if(threshold<=0)throw Error("Invalid threshold");const center=median(x),mad=median(x.map(v=>Math.abs(v-center)));if(mad===0)return {status:"INDETERMINATE_ZERO_MAD",center,mad,flags:[]};return {status:"ROBUST_SCREEN_NOT_AUTOMATIC_REMOVAL",center,mad,flags:x.flatMap((v,i)=>Math.abs(.6744897501960817*(v-center)/mad)>threshold?[i]:[])}}

function gate(){return {status:"HOLD_EXPERIMENTAL_REVIEW",experimentalCertified:false,productionReady:false,noveltyEstablished:false}}

function selfTest(model){const checks=[];function c(name,v,l=1e-10){if(!Number.isFinite(v)||Math.abs(v)>l)throw Error(name+": "+v);checks.push({name,value:v,limit:l})}
const z=[1,-2,.5,3,-1],a=ar1(z,.2,.7),w=whiten(a,.2,.7);c("AR1 whitening inverse",Math.max(...w.map((v,i)=>Math.abs(v-z[i]))));c("independent noise",ar1(z,.2,0)[1]+.4);c("AR1 initial",a[0]-.2);
const p=posterior([{x:0,chi2:0,prior:1},{x:1,chi2:0,prior:3}]);c("posterior mass",p.mass.reduce((s,r)=>s+r.p,0)-1);c("prior odds",p.mean-.75);c("stable log likelihood",posterior([{x:1,chi2:10000,prior:1},{x:2,chi2:10000,prior:1}]).mean-1.5);
const b=bootstrapMean([1,2,3,4,5],1000,42);c("bootstrap mean",b.mean-3);c("bootstrap deterministic",b.interval[0]-bootstrapMean([1,2,3,4,5],1000,42).interval[0]);c("bootstrap constant",bootstrapMean([2,2,2],100,1).interval[1]-2);c("bootstrap region",b.interval[0]<3&&b.interval[1]>3?0:1,0);
const r=refine(x=>(x-1.23456)**2,0,3,21,5);c("refined minimum",r.best.x-1.23456,2e-5);c("grid refinement",r.history.at(-1).step<r.history[0].step?0:1,0);
const s=Math.SQRT1_2;c("bond symmetric",bondOrder([s,s],[0,0]).staggered-1);c("bond antisymmetric",bondOrder([s,-s],[0,0]).staggered+1);c("bond phase quadrature",bondOrder([s,0],[0,s]).staggered);
const t=tomography(.3,.4,.5);c("density trace",t.rho.p0+t.rho.p1-1);c("density purity",t.purity-.75);c("density imaginary sign",t.rho.im+.2);c("density positivity",t.eigenvalues[0]>=0?0:1,0);c("pure state",tomography(1,0,0).purity-1);c("mixed state",tomography(0,0,0).purity-.5);
const rows=Array.from({length:31},(_,i)=>{const E=1+i*.05,p=model(E,1.5,[{E0:1.8,gamma:.15,f:2}]);return {E,re:p.re,im:p.im}}),d=dielectricFit(model,rows,[1.6,1.8,2],[.1,.15,.2],1.5);c("dielectric resonance",d.E0-1.8);c("dielectric damping",d.gamma-.15);c("dielectric strength",d.f-2);c("dielectric residual",d.sse);
const o=outliers([-.2,-.1,0,.1,.2,10]);c("outlier flagged",o.flags.length-1,0);c("outlier index",o.flags[0]-5,0);c("degenerate MAD",outliers([1,1,1,5]).status==="INDETERMINATE_ZERO_MAD"?0:1,0);c("gate closed",gate().experimentalCertified?1:0,0);
for(const [name,fn] of [["invalid correlation",()=>ar1(z,.2,1)],["negative prior",()=>posterior([{x:0,chi2:0,prior:-1}])],["invalid state norm",()=>bondOrder([1,1],[0,0])],["invalid Bloch vector",()=>tomography(1,1,0)],["invalid bootstrap",()=>bootstrapMean([1],100)],["negative threshold",()=>outliers([1,2,3],-1)]]){let ok=false;try{fn()}catch{ok=true}c("reject "+name,ok?0:1,0)}
return {status:"PASS",checks,bootstrap:b,refinement:r.best,dielectric:d,posterior:p,tomography:t}}
export {ar1,whiten,posterior,bootstrapMean,refine,bondOrder,tomography,dielectricFit,outliers,gate,selfTest};
