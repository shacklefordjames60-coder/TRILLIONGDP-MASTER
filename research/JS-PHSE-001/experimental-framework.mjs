// JS-PHSE-101–110 / v1.2.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Published phonon wavenumbers are approximate reference targets, not raw traces.
// 101/102/104 synthetic transient ingestion and phenomenological rise/decay fit; no measured BOW or lifetime.
// 103 effective dimer force reference, NOT first-principles calculation.
// 105 passive oscillator surrogate, NOT experimentally fitted dielectric.
// 106 ideal interferometer; 107 coupon power screening, NOT hardware design or safety approval.
// 108/109/110 evidence requirements; all experimental and production gates remain closed.
function finite(...x){if(x.some(v=>!Number.isFinite(v)))throw Error("Nonfinite input")}

function phonon(w){finite(w);if(w<=0)throw Error("Invalid wavenumber");return {wavenumber_cm:w,energy_eV:1.2398419843320026e-4*w,period_fs:1e15/(299792458*100*w)}}

function trace(t,rise,decay,amplitude=1){finite(t,rise,decay,amplitude);if(rise<=0||decay<=0)throw Error("Invalid timescale");return t<0?0:amplitude*(-Math.expm1(-t/rise))*Math.exp(-t/decay)}

function parseTrace(csv){if(typeof csv!=="string"||csv.length>1e6)throw Error("Invalid CSV");const l=csv.trim().split(/\r?\n/);if(l.shift()!=="time_fs,signal,sigma")throw Error("Invalid header");const rows=l.map(s=>{const v=s.split(",").map(x=>x.trim());if(v.length!==3||v.some(x=>!x))throw Error("Invalid row");const [t,y,sigma]=v.map(Number);finite(t,y,sigma);if(sigma<=0)throw Error("Invalid uncertainty");return {t,y,sigma}});if(rows.length<6||rows.length>10000||rows.some((r,i)=>i&&r.t<=rows[i-1].t))throw Error("Invalid time grid");return rows}

function fitTrace(rows,rises,decays){
 if(!Array.isArray(rows)||rows.length<6||!Array.isArray(rises)||!Array.isArray(decays)||!rises.length||!decays.length||rows.length*rises.length*decays.length>2e6)throw Error("Invalid fit size");
 rows.forEach((r,i)=>{finite(r.t,r.y,r.sigma);if(r.sigma<=0||(i&&r.t<=rows[i-1].t))throw Error("Invalid sample")});rises.concat(decays).forEach(x=>{finite(x);if(x<=0)throw Error("Invalid grid")});
 let best=null;
 for(const rise of rises)for(const decay of decays){let xx=0,xy=0;for(const r of rows){const x=trace(r.t,rise,decay)/r.sigma;xx+=x*x;xy+=x*r.y/r.sigma}if(xx===0)continue;const amp=xy/xx,chi2=rows.reduce((s,r)=>s+((r.y-trace(r.t,rise,decay,amp))/r.sigma)**2,0);if(!best||chi2<best.chi2)best={rise_fs:rise,decay_fs:decay,amplitude:amp,chi2}}
 if(!best)throw Error("Unidentifiable amplitude");return {status:"GRID_FIT_NOT_EXPERIMENTALLY_CERTIFIED",...best,gridBoundary:best.rise_fs===Math.min(...rises)||best.rise_fs===Math.max(...rises)||best.decay_fs===Math.min(...decays)||best.decay_fs===Math.max(...decays)}
}

function bondDimer(q,J,g,K){finite(q,J,g,K);if(J<=0||g<0||K<=0)throw Error("Invalid model");const b=J+g*q;return {energy_eV:K*q*q/2-Math.abs(b),force_eV:b===0?null:g*Math.sign(b)-K*q,status:"ADIABATIC_EFFECTIVE_DIMER_NOT_FIRST_PRINCIPLES"}}

function lorentz(E,background,oscillators){finite(E,background);if(E<0||background<=0||!Array.isArray(oscillators)||!oscillators.length||oscillators.length>128)throw Error("Invalid dielectric");let re=background,im=0;for(const o of oscillators){finite(o.E0,o.f,o.gamma);if(o.E0<=0||o.f<0||o.gamma<=0)throw Error("Invalid oscillator");const a=o.E0**2-E**2,b=o.gamma*E,d=a*a+b*b;re+=o.f*a/d;im+=o.f*b/d}const n=Math.sqrt(Math.max(0,(Math.hypot(re,im)+re)/2)),k=n>0?im/(2*n):Math.sqrt(Math.max(0,-re));return {re,im,n,k,status:"PASSIVE_OSCILLATOR_PROXY"}}

function interferometer(theta,phase,transmission=1){finite(theta,phase,transmission);if(transmission<0||transmission>1)throw Error("Invalid loss");const cross=transmission*Math.sin(2*theta)**2*Math.sin(phase/2)**2;return {cross,bar:transmission-cross,loss:1-transmission,status:"IDEAL_TWO_COUPLER_CIRCUIT"}}

function thermalCoupon(area,I,R,T,A,limitAbsorbed){finite(area,I,R,T,A,limitAbsorbed);if(area<=0||I<0||limitAbsorbed<0||[R,T,A].some(v=>v<0||v>1)||Math.abs(R+T+A-1)>1e-9)throw Error("Invalid coupon");const absorbed_W=area*I*A;return {absorbed_W,transmitted_W:area*I*T,reflected_W:area*I*R,screen:absorbed_W<=limitAbsorbed?"WITHIN_ASSUMED_LIMIT":"EXCEEDS_ASSUMED_LIMIT",hardwareReady:false}}

function gate(evidence={}){const required=["rawTraces","instrumentResponse","sampleMetadata","uncertainties","holdout","independentLab","safetyReview","claimChart"];return {status:"HOLD_EXPERIMENTAL_VALIDATION",missing:required.filter(k=>evidence[k]!==true),experimentalCertified:false,productionReady:false,noveltyEstablished:false}}

function selfTest(){const checks=[];function c(name,v,limit=1e-10){if(!Number.isFinite(v)||Math.abs(v)>limit)throw Error(name+": "+v);checks.push({name,value:v,limit})}
const a=phonon(500),b=phonon(600);c("500 energy",a.energy_eV-.06199209921660013);c("600 energy",b.energy_eV-.07439051905992016);c("period ratio",a.period_fs/b.period_fs-1.2);c("pre-pump zero",trace(-1,30,180));c("onset zero",trace(0,30,180));c("late decay",trace(1e5,30,180),1e-12);
const csv="time_fs,signal,sigma\n"+Array.from({length:61},(_,i)=>{const t=-20+i*5;return t+","+trace(t,30,180,.7)+",0.01"}).join("\n"),rows=parseTrace(csv),train=rows.filter((_,i)=>i%3!==0),hold=rows.filter((_,i)=>i%3===0),fit=fitTrace(train,[15,20,30,40,60],[90,120,180,240,360]);c("synthetic rise",fit.rise_fs-30);c("synthetic decay",fit.decay_fs-180);c("synthetic amplitude",fit.amplitude-.7);c("synthetic chi squared",fit.chi2);c("synthetic held-out residual",Math.max(...hold.map(r=>Math.abs(r.y-trace(r.t,fit.rise_fs,fit.decay_fs,fit.amplitude)))));c("interior fit",fit.gridBoundary?1:0,0);
const d=bondDimer(.2,.12,.04,.08),h=1e-5;c("force derivative",d.force_eV+(bondDimer(.2+h,.12,.04,.08).energy_eV-bondDimer(.2-h,.12,.04,.08).energy_eV)/(2*h));c("dimer cusp unresolved",bondDimer(-1,.12,.12,.08).force_eV===null?0:1,0);
const o=[{E0:2,f:3,gamma:.1},{E0:3,f:1,gamma:.2}],l=lorentz(2,1,o);c("passive imaginary",l.im>0?0:1,0);c("index real recovery",l.n*l.n-l.k*l.k-l.re);c("index loss recovery",2*l.n*l.k-l.im);c("static loss",lorentz(0,1,o).im);
for(const phase of [0,Math.PI/2,Math.PI]){const p=interferometer(Math.PI/4,phase,.8);c("power balance "+phase,p.cross+p.bar+p.loss-1);c("ideal transfer "+phase,p.cross-.8*Math.sin(phase/2)**2)}
const coupon=thermalCoupon(.01,800,.1,.2,.7,4);c("coupon power",coupon.absorbed_W+coupon.transmitted_W+coupon.reflected_W-8);c("coupon screen",coupon.screen==="EXCEEDS_ASSUMED_LIMIT"?0:1,0);c("all gates remain closed",gate(Object.fromEntries(["rawTraces","instrumentResponse","sampleMetadata","uncertainties","holdout","independentLab","safetyReview","claimChart"].map(k=>[k,true]))).productionReady?1:0,0);c("no evidence count",gate().missing.length-8,0);
for(const [name,f] of [["invalid wavenumber",()=>phonon(0)],["invalid uncertainty",()=>parseTrace(csv.replace(",0.01",",0"))],["invalid decay",()=>trace(1,1,0)],["negative oscillator",()=>lorentz(2,1,[{E0:2,f:-1,gamma:.1}])],["invalid coupon",()=>thermalCoupon(.01,800,.1,.2,.2,4)]]){let ok=false;try{f()}catch{ok=true}c("reject "+name,ok?0:1,0)}
return {status:"PASS",checks,phonons:[a,b],fit,train:train.length,holdout:hold.length,coupon,gates:gate()}}
export {phonon,trace,parseTrace,fitTrace,bondDimer,lorentz,interferometer,thermalCoupon,gate,selfTest};
