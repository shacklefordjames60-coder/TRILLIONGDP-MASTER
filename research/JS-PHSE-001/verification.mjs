// JS-PHSE-041–050 / v0.6.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Model-only research, not reproduction of DOI 10.1103/x43y-61c1.
// 041 fresh regression; 042 original chain grid scan; 043 analytic sufficient uniqueness bound evaluated in floating point, not interval certificate.
// 044 exact Hubbard two-site singlet; 045 exact pure dephasing, not material-specific dissipation.
// 046 metadata/digest matching (caller supplies independently computed SHA-256); no authenticity claim.
// 047 local log-parameter sensitivity; 048 real cross-module hypothetical optical calculation.
// 049 conditional Gaussian symbol error bound; 050 fail-closed readiness.
// Run node verification.mjs with Node 20+ from this directory.
import {selfTest as t1} from './phse.mjs';
import {selfTest as t2} from './coupled.mjs';
import {selfTest as t3} from './optical.mjs';
import {selfTest as t4,film} from './devices.mjs';
import {selfTest as t5,scan,loss,broadband} from './integration.mjs';
function finite(x){if(!Number.isFinite(x))throw Error("Nonfinite input");return x;}

function dimerLandscape(J,g,K){
 [J,g,K].forEach(finite);if(J<=0||g<0||K<=0)throw Error("Invalid dimer");
 const ratio=g*g/K,positive=g/K,globalEnergy=-J-ratio/2;
 // Exact real arithmetic: E(q)=-|J+g*q|+K*q*q/2.
 const second=ratio>J;
 return {status:"ANALYTIC_DIMER_MODEL",globalMinimum:positive,globalEnergy,secondaryMinimum:second?-positive:null,secondaryEnergy:second?J-ratio/2:null,secondaryBarrier:second?(ratio-J)**2/(2*ratio):null,globalBarrier:second?(ratio+J)**2/(2*ratio):null,classification:second?"ASYMMETRIC_DOUBLE_WELL":ratio===J?"CUSP_THRESHOLD":"SINGLE_MINIMUM"};
}

function parameterSweep(scan){
 const rows=[];for(const n of [2,4,8])for(const g of [.02,.04,.08,.12,.20]){const r=scan({n,g},400);rows.push({n,g,minima:r.minima.length,coordinates:r.minima.map(x=>x.q)});}return rows;
}

function landscapeBounds(n,J,g,K){
 [n,J,g,K].forEach(finite);if(!Number.isInteger(n)||n<2||J<=0||g<0||K<=0)throw Error("Invalid chain");
 const bound=2*g/K,theta=Math.PI/(n+1),gap0=2*J*(Math.cos(theta)-Math.cos(2*theta)),gapLower=gap0-4*g*bound;
 const curvatureLower=gapLower>0?K-8*g*g/gapLower:null;
 return {status:"ANALYTIC_SUFFICIENT_BOUND_FLOAT_EVALUATION",stationaryRegion:[-bound,bound],gapLower,curvatureLower,uniqueMinimumSufficient:curvatureLower!==null&&curvatureLower>0};
}

function hubbard(J,U){
 [J,U].forEach(finite);if(J<=0||U<0)throw Error("Invalid Hubbard dimer");
 const E=-8*J*J/(U+Math.hypot(U,4*J)),ratio=-E/(2*J),a=1/Math.hypot(1,ratio),b=ratio*a;
 return {status:"EXACT_TWO_SITE_HALF_FILLED_SINGLET_MODEL",groundEnergy_eV:E,tripletGap_eV:-E,doubleOccupancy:b*b,amplitudes:[a,b],residual:Math.hypot(-2*J*b-E*a,-2*J*a+U*b-E*b)};
}

function dephase(o={}){
 const p={population:.5,re:.5,im:0,gap:.24,gamma:.05,t:30,...o};Object.values(p).forEach(finite);if(p.population<0||p.population>1||p.gamma<0||p.t<0||p.re*p.re+p.im*p.im>p.population*(1-p.population)+1e-15)throw Error("Invalid density state");
 const phase=p.gap*p.t/.6582119569,d=Math.exp(-p.gamma*p.t),re=d*(p.re*Math.cos(phase)-p.im*Math.sin(phase)),im=d*(p.re*Math.sin(phase)+p.im*Math.cos(phase)),det=p.population*(1-p.population)-re*re-im*im;
 return {status:"EXACT_PURE_DEPHASING_MODEL",population:p.population,re,im,trace:1,determinant:det,purity:p.population**2+(1-p.population)**2+2*(re*re+im*im)};
}

function provenance(record,actualDigest){
 if(!record||typeof actualDigest!=="string"||!/^[a-f0-9]{64}$/.test(actualDigest)||!["SYNTHETIC","EXPERIMENTAL_UNVERIFIED"].includes(record.kind)||typeof record.source!=="string"||!record.source.trim()||!["eV"].includes(record.energyUnit)||typeof record.responseUnit!=="string"||!record.responseUnit.trim()||record.sha256!==actualDigest)throw Error("Provenance mismatch");
 return {status:"DIGEST_MATCH_NOT_AUTHENTICATED",kind:record.kind,source:record.source,sha256:actualDigest,experimentalCertified:false};
}

function identifiability(loss,energies,J,eta){
 if(!Array.isArray(energies)||energies.length<3||energies.some(e=>!Number.isFinite(e)||e<0)||finite(J)<=0||finite(eta)<=0)throw Error("Invalid sensitivity inputs");
 // Derivatives with respect to log J and log eta; Gram matrix of unweighted sensitivities.
 const h=1e-5;let a=0,b=0,c=0;
 for(const E of energies){const x=(loss(E,J*Math.exp(h),eta)-loss(E,J*Math.exp(-h),eta))/(2*h),y=(loss(E,J,eta*Math.exp(h))-loss(E,J,eta*Math.exp(-h)))/(2*h);a+=x*x;b+=x*y;c+=y*y;}
 const max=(a+c+Math.hypot(a-c,2*b))/2,min=max>0?Math.max(0,(a*c-b*b)/max):0;
 return {status:"LOCAL_SENSITIVITY_ONLY",minEigenvalue:min,maxEigenvalue:max,condition:min>0?Math.sqrt(max/min):null,locallyResolved:max>0&&min/max>1e-8};
}

function integratedFilm(film,broadband){
 const samples=Array.from({length:31},(_,i)=>({lambda_nm:400+10*i,weight:1}));
 const clear=broadband(film,()=>[{n:1.7,k:.005,d:200}],samples,1,1.5),dark=broadband(film,()=>[{n:1.7,k:.35,d:200}],samples,1,1.5);
 return {status:"HYPOTHETICAL_UNIFORM_VISIBLE_WEIGHT",clearT:clear.T,darkT:dark.T,contrast:clear.T-dark.T};
}

function memoryReliability(levels,sigma){
 if(!Array.isArray(levels)||levels.length<2||levels.length>256||finite(sigma)<=0||levels.some((x,i)=>!Number.isFinite(x)||x<0||x>1||(i&&x<=levels[i-1])))throw Error("Invalid memory levels");
 const minSpacing=Math.min(...levels.slice(1).map((x,i)=>x-levels[i])),margin=minSpacing/2;
 // Gaussian tail union bound using Chernoff: P(error) <= min(1,2 exp(-margin^2/(2 sigma^2))).
 return {status:"ASSUMED_GAUSSIAN_READ_NOISE_BOUND",margin,symbolErrorUpper:Math.min(1,2*Math.exp(-margin*margin/(2*sigma*sigma)))};
}

function certification(regression,provenanceRecord){
 return {status:regression.every(r=>r.status==="PASS")&&regression.length===6?"NUMERICAL_CHECKS_PASS":"HOLD",experimentalData:provenanceRecord?.kind??"NOT_INGESTED",experimentalCertified:false,deviceReady:false,physicalNoveltyEstablished:false};
}

function selfTest(api){
 const checks=[];function check(name,v,lim=1e-10){if(!Number.isFinite(v)||Math.abs(v)>lim)throw Error(name+": "+v+" > "+lim);checks.push({name,value:v,limit:lim});}
 const d=dimerLandscape(.12,.04,.08),b=dimerLandscape(.12,.2,.08);
 check("default dimer single",d.secondaryMinimum===null?0:1,0);check("strong dimer two wells",b.secondaryMinimum===null?1:0,0);check("analytic global coordinate",d.globalMinimum-.5);check("asymmetric energy difference",b.secondaryEnergy-b.globalEnergy-.24);check("secondary barrier positive",b.secondaryBarrier>0?0:1,0);
 const sweep=parameterSweep(api.scan);
 for(const r of sweep.filter(x=>x.n===2))check("dimer scan agrees g="+r.g,r.minima-(dimerLandscape(.12,r.g,.08).secondaryMinimum===null?1:2),0);
 const weak=landscapeBounds(8,.12,.001,.08),base=landscapeBounds(8,.12,.04,.08);
 check("weak bound unique",weak.uniqueMinimumSufficient?0:1,0);check("default bound inconclusive",base.uniqueMinimumSufficient?1:0,0);
 const free=hubbard(.12,0),inter=hubbard(.12,.8),strong=hubbard(.12,100);
 check("free Hubbard energy",free.groundEnergy_eV+.24);check("free occupancy",free.doubleOccupancy-.5);check("interacting residual",inter.residual);check("strong coupling limit",strong.groundEnergy_eV/(-4*.12*.12/100)-1,1e-5);check("repulsion reduces double occupancy",inter.doubleOccupancy<free.doubleOccupancy?0:1,0);
 const p=dephase(),unit=dephase({gamma:0}),zero=dephase({t:0});
 check("dephasing trace",p.trace-1);check("dephasing positivity",p.determinant>=0?0:1,0);check("unitary purity",unit.purity-1);check("initial purity",zero.purity-1);check("purity decreases",p.purity<zero.purity?0:1,0);check("coherence decay",Math.hypot(p.re,p.im)-.5*Math.exp(-.05*30));
 const digest="a".repeat(64),record={kind:"SYNTHETIC",source:"synthetic fixture",energyUnit:"eV",responseUnit:"model proxy",sha256:digest};check("provenance no certification",provenance(record,digest).experimentalCertified?1:0,0);
 const id=identifiability(api.loss,[.15,.18,.21,.24,.27,.3,.33],.12,.02),sing=identifiability(api.loss,[0,0,0],.12,.02);
 check("resolved synthetic sensitivities",id.locallyResolved?0:1,0);check("zero sensitivity rejected",sing.locallyResolved?1:0,0);
 const f=integratedFilm(api.film,api.broadband);check("actual module film clear-dark",f.contrast>0?0:1,0);check("film clear bounded",f.clearT<=1&&f.clearT>=0?0:1,0);check("film dark bounded",f.darkT<=1&&f.darkT>=0?0:1,0);
 const noise=memoryReliability([.1,.3,.6,.9],.02);check("noise bound valid",noise.symbolErrorUpper<=1&&noise.symbolErrorUpper>=0?0:1,0);check("noise bound monotone",noise.symbolErrorUpper<memoryReliability([.1,.3,.6,.9],.04).symbolErrorUpper?0:1,0);
 check("gate remains closed",certification([{status:"PASS"}],record).deviceReady?1:0,0);
 for(const [n,f] of [["digest mismatch",()=>provenance(record,"b".repeat(64))],["invalid density",()=>dephase({re:1})],["negative U",()=>hubbard(.1,-1)],["invalid memory levels",()=>memoryReliability([.1,.1],.02)]]){let rejected=false;try{f()}catch{rejected=true}check(n,rejected?0:1,0);}
 return {status:"PASS",checks,sweep,strongDimer:b,weakBound:weak,defaultBound:base,hubbard:inter,dephase:p,identifiability:id,film:f,noise};
}
function masterRegression(){const suites=[t1,t2,t3,t4,t5,()=>selfTest({scan,loss,broadband,film})];const results=suites.map((f,i)=>{try{const r=f();return {suite:i+1,status:r.status,count:r.checks.length};}catch(e){return {suite:i+1,status:'FAIL',error:String(e),count:0};}});return {results,total:results.reduce((s,r)=>s+r.count,0),...certification(results)};}
export {dimerLandscape,parameterSweep,landscapeBounds,hubbard,dephase,provenance,identifiability,integratedFilm,memoryReliability,certification,selfTest,masterRegression};
if(typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href){const r=masterRegression();console.log(JSON.stringify(r,null,2));if(r.status==='HOLD')process.exitCode=1;}
