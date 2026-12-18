// JS-PHSE-052–060 / v0.7.0, JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL; not a reproduction of DOI 10.1103/x43y-61c1.
// Exact rational dimer/phase classification only; not general-chain interval certification.
// Extended Hubbard chain has exactly one up and one down electron; relaxation assumes Markov rates.
// SHA-256 checks bytes, not identity or provenance; bounded pure JS implementation for research.
// Grid uncertainty assumes supplied independent Gaussian noise; Lorentz dielectric uses illustrative oscillators.
// Endurance assumes constant independent failure hazard; no measured endurance or certification.
import {loss} from './integration.mjs';
function finite(x){if(!Number.isFinite(x))throw Error("Nonfinite input");return x;}

function exactDimer(J,g,K,scale=1000){
 for(const x of [J,g,K,scale])if(!Number.isSafeInteger(x)||x<0)throw Error("Use nonnegative safe integer coefficients");
 if(!J||!K||!scale)throw Error("Positive J,K,scale required");
 const j=BigInt(J),a=BigInt(g),k=BigInt(K),s=BigInt(scale),d=a*a-k*j;
 return {status:"EXACT_RATIONAL_DIMER",classification:d>0n?"DOUBLE_WELL":d===0n?"THRESHOLD":"SINGLE_WELL",discriminant:d.toString(),qGlobal:{numerator:a.toString(),denominator:k.toString()},secondaryBarrier:d>0n?{numerator:(d*d).toString(),denominator:(2n*k*s*a*a).toString()}:null};
}

function exactPhaseRange(J,K,gLow,gHigh){
 for(const x of [J,K,gLow,gHigh])if(!Number.isSafeInteger(x)||x<0)throw Error("Invalid integer range");
 if(!J||!K||gLow>gHigh)throw Error("Invalid range");
 const threshold=BigInt(J)*BigInt(K),lo=BigInt(gLow)**2n,hi=BigInt(gHigh)**2n;
 return {status:lo>threshold?"ALL_DOUBLE_WELL":hi<=threshold?"NO_SECOND_MINIMUM":"CROSSES_THRESHOLD",thresholdSquared:threshold.toString()};
}

function eig(H){
 const n=H.length,A=H.map(r=>r.slice()),V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
 for(let it=0;it<100*n*n;it++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j;}
 if(m<1e-13){const order=A.map((r,i)=>i).sort((i,j)=>A[i][i]-A[j][j]);return {values:order.map(i=>A[i][i]),vectors:order.map(i=>V.map(r=>r[i]))};}
 const b=A[p][q],tau=(A[q][q]-A[p][p])/(2*b),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;A[p][p]-=t*b;A[q][q]+=t*b;A[p][q]=A[q][p]=0;
 for(let k=0;k<n;k++){if(k!==p&&k!==q){const u=A[k][p],v=A[k][q];A[k][p]=A[p][k]=c*u-s*v;A[k][q]=A[q][k]=s*u+c*v;}const u=V[k][p],v=V[k][q];V[k][p]=c*u-s*v;V[k][q]=s*u+c*v;}
 }throw Error("Eigensolver failed");
}

function hubbardChain(o={}){
 const p={n:4,J:.12,U:.8,V:.05,...o};Object.values(p).forEach(finite);if(!Number.isInteger(p.n)||p.n<2||p.n>6||p.J<=0||p.U<0||p.V<0)throw Error("Invalid chain");
 const n=p.n,N=n*n,H=Array.from({length:N},()=>Array(N).fill(0));for(let i=0;i<n;i++)for(let j=0;j<n;j++){const k=i*n+j;H[k][k]=(i===j?p.U:0)+(Math.abs(i-j)===1?p.V:0);for(const d of [-1,1]){if(i+d>=0&&i+d<n)H[k][(i+d)*n+j]=-p.J;if(j+d>=0&&j+d<n)H[k][i*n+j+d]=-p.J;}}
 const {values,vectors}=eig(H),u=vectors[0],E=values[0];let doubleOccupancy=0,residual=0;
 for(let i=0;i<n;i++)doubleOccupancy+=u[i*n+i]**2;for(let i=0;i<N;i++)residual=Math.max(residual,Math.abs(H[i].reduce((a,x,j)=>a+x*u[j],0)-E*u[i]));
 return {status:"TWO_ELECTRON_FIXED_SPIN_SECTOR",p,dimension:N,E,doubleOccupancy,residual,norm:u.reduce((a,x)=>a+x*x,0),gap:values[1]-E};
}

function relaxation(o={}){
 const p={excited:.8,re:.2,im:.1,gap:.24,down:.04,up:.01,pure:.02,t:30,...o};Object.values(p).forEach(finite);
 if(p.excited<0||p.excited>1||p.re*p.re+p.im*p.im>p.excited*(1-p.excited)+1e-15||p.gap<=0||p.down<0||p.up<0||p.pure<0||p.t<0)throw Error("Invalid density or rates");
 const rate=p.down+p.up,eq=rate?p.up/rate:p.excited,excited=eq+(p.excited-eq)*Math.exp(-rate*p.t),decay=Math.exp(-(rate/2+p.pure)*p.t),phase=p.gap*p.t/.6582119569,re=decay*(p.re*Math.cos(phase)-p.im*Math.sin(phase)),im=decay*(p.re*Math.sin(phase)+p.im*Math.cos(phase));
 return {status:"TWO_LEVEL_MARKOV_MODEL",excited,equilibrium: eq,re,im,trace:1,determinant:excited*(1-excited)-re*re-im*im,energy_eV:p.gap*excited};
}

function thermalRates(gap,T,down){[gap,T,down].forEach(finite);if(gap<=0||T<=0||down<0)throw Error("Invalid bath");return {down,up:down*Math.exp(-gap/(8.617333262e-5*T))};}

function sha256(bytes){
 if(!Array.isArray(bytes)&&!(bytes instanceof Uint8Array))throw Error("Require bytes");if(bytes.length>1e6||Array.from(bytes).some(x=>!Number.isInteger(x)||x<0||x>255))throw Error("Invalid bytes");
 const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2],H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19],m=Array.from(bytes),len=m.length*8;
 m.push(128);while(m.length%64!==56)m.push(0);for(let i=7;i>=0;i--)m.push(Math.floor(len/2**(8*i))%256);
 const ro=(x,n)=>(x>>>n)|(x<<(32-n));
 for(let k=0;k<m.length;k+=64){const w=new Uint32Array(64);for(let i=0;i<16;i++){let j=k+4*i;w[i]=(m[j]<<24)|(m[j+1]<<16)|(m[j+2]<<8)|m[j+3];}for(let i=16;i<64;i++){const a=w[i-15],b=w[i-2];w[i]=(w[i-16]+(ro(a,7)^ro(a,18)^(a>>>3))+w[i-7]+(ro(b,17)^ro(b,19)^(b>>>10)))>>>0;}
 let [a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(ro(e,6)^ro(e,11)^ro(e,25))+((e&f)^(~e&g))+K[i]+w[i])>>>0,t2=((ro(a,2)^ro(a,13)^ro(a,22))+((a&b)^(a&c)^(b&c)))>>>0;h=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0;}[a,b,c,d,e,f,g,h].forEach((v,i)=>H[i]=(H[i]+v)>>>0);}
 return H.map(x=>x.toString(16).padStart(8,"0")).join("");
}

function ingest(bytes,expected,kind="SYNTHETIC"){if(!["SYNTHETIC","EXPERIMENTAL_UNVERIFIED"].includes(kind)||typeof expected!=="string"||!/^[a-f0-9]{64}$/.test(expected))throw Error("Invalid manifest");const actual=sha256(bytes);if(actual!==expected)throw Error("Hash mismatch");return {status:"BYTE_INTEGRITY_ONLY",kind,sha256:actual,bytes:bytes.length,authenticated:false};}

function uncertainty(loss,rows,Js,etas,sigma,delta=5.991){
 [sigma,delta].forEach(finite);if(sigma<=0||delta<0||!Array.isArray(rows)||rows.length<3||!Js.length||!etas.length||rows.length*Js.length*etas.length>2e6)throw Error("Invalid grid");
 const samples=[];for(const J of Js)for(const eta of etas){const chi2=rows.reduce((a,r)=>a+((finite(r.response)-loss(r.energy_eV,J,eta))/sigma)**2,0);samples.push({J,eta,chi2});}
 const best=samples.reduce((a,b)=>a.chi2<b.chi2?a:b),accepted=samples.filter(r=>r.chi2<=best.chi2+delta);return {status:"DISCRETE_ASSUMED_NOISE_REGION",best,accepted:accepted.length,Jrange:[Math.min(...accepted.map(r=>r.J)),Math.max(...accepted.map(r=>r.J))],etarange:[Math.min(...accepted.map(r=>r.eta)),Math.max(...accepted.map(r=>r.eta))]};
}

function dielectric(E,oscillators,epsInf=1){
 [E,epsInf].forEach(finite);if(epsInf<=0||!Array.isArray(oscillators)||oscillators.length>100)throw Error("Invalid dielectric");let re=epsInf,im=0;
 for(const {E0,strength,gamma} of oscillators){[E0,strength,gamma].forEach(finite);if(E0<=0||strength<0||gamma<=0)throw Error("Invalid passive oscillator");const a=E0*E0-E*E,b=gamma*E,d=a*a+b*b;re+=strength*a/d;im+=strength*b/d;}
 const mag=Math.hypot(re,im),n=Math.sqrt(Math.max(0,(mag+re)/2)),k=Math.sign(im)*Math.sqrt(Math.max(0,(mag-re)/2));return {re,im,n,k};
}

function endurance(cycles,pFail){if(!Number.isSafeInteger(cycles)||cycles<0||finite(pFail)<0||pFail>1)throw Error("Invalid cycles");return {status:"INDEPENDENT_CONSTANT_HAZARD_ASSUMPTION",survival:cycles===0?1:pFail===1?0:Math.exp(cycles*Math.log1p(-pFail))};}

function readiness(evidence={}){return {status:"RESEARCH_ONLY",numerical:evidence.numerical===true?"REPORTED_PASS":"UNKNOWN",datasetIntegrity:evidence.datasetIntegrity===true?"REPORTED_PASS":"UNKNOWN",experimentalCertified:false,deviceReady:false,noveltyEstablished:false};}

function selfTest(loss){
 const checks=[];function check(name,v,t=1e-10){if(!Number.isFinite(v)||Math.abs(v)>t)throw Error(name+": "+v+" > "+t);checks.push({name,value:v,limit:t});}
 const ex=exactDimer(120,200,80),bar=ex.secondaryBarrier;check("exact dimer classification",ex.classification==="DOUBLE_WELL"?0:1,0);check("exact rational barrier",Number(bar.numerator)/Number(bar.denominator)-.1444);check("exact cusp",exactDimer(4,2,1).classification==="THRESHOLD"?0:1,0);check("exact zero coupling",exactDimer(120,0,80).classification==="SINGLE_WELL"?0:1,0);
 check("phase below",exactPhaseRange(120,80,20,90).status==="NO_SECOND_MINIMUM"?0:1,0);check("phase above",exactPhaseRange(120,80,100,200).status==="ALL_DOUBLE_WELL"?0:1,0);check("phase straddles",exactPhaseRange(120,80,90,100).status==="CROSSES_THRESHOLD"?0:1,0);
 const free=hubbardChain({U:0,V:0}),h=hubbardChain(),d=hubbardChain({n:2,V:0});check("free chain analytic energy",free.E+4*.12*Math.cos(Math.PI/5));check("dimer analytic energy",d.E-(.8-Math.hypot(.8,.48))/2);check("chain residual",h.residual,1e-11);check("chain norm",h.norm-1);check("repulsion suppresses occupancy",h.doubleOccupancy<free.doubleOccupancy?0:1,0);check("spin sector dimension",h.dimension-16,0);
 const r=relaxation(),long=relaxation({t:1e5}),z=relaxation({t:0});check("trace",r.trace-1);check("density positivity",r.determinant>=0?0:1,0);check("stationary population",long.excited-.2);check("initial population",z.excited-.8);check("initial coherence",z.re-.2);check("thermal detailed balance",thermalRates(.1,300,.05).up/.05-Math.exp(-.1/(8.617333262e-5*300)));
 const empty="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",abc="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";
 check("SHA empty",sha256([])===empty?0:1,0);check("SHA abc",sha256([97,98,99])===abc?0:1,0);check("SHA multi-block",sha256(Array(1000).fill(97))==="41edece42d63e8d9bf515a9ba6932e1c20cbc9f5a5d134645adb5db1b9737ea3"?0:1,0);check("digest authenticity not claimed",ingest([97,98,99],abc).authenticated?1:0,0);
 const rows=Array.from({length:21},(_,i)=>{const energy_eV=.1+.01*i;return {energy_eV,response:loss(energy_eV,.12,.02)};}),fit=uncertainty(loss,rows,[.11,.12,.13],[.01,.02,.03],.01);check("grid best J",fit.best.J-.12);check("grid best eta",fit.best.eta-.02);check("grid residual",fit.best.chi2);check("grid region nonempty",fit.accepted>=1?0:1,0);
 const osc=[{E0:2,strength:1.2,gamma:.1}],opt=dielectric(2,osc),neg=dielectric(-2,osc);check("dielectric static",dielectric(0,osc).re-1.3);check("dielectric absorption",opt.im-6);check("dielectric real parity",opt.re-neg.re);check("dielectric imaginary parity",opt.im+neg.im);check("index square real",opt.n**2-opt.k**2-opt.re);check("index square imag",2*opt.n*opt.k-opt.im);check("positive-frequency passivity",Array.from({length:50},(_,i)=>dielectric(.1*i,osc).im).every(v=>v>=0)?0:1,0);
 const e=endurance(1000000,1e-7);check("zero cycles",endurance(0,1).survival-1);check("certain failure",endurance(1,1).survival,0);check("endurance monotonic",e.survival>endurance(2000000,1e-7).survival?0:1,0);check("no certification",readiness({numerical:true,datasetIntegrity:true}).deviceReady?1:0,0);
 for(const [n,fn] of [["negative K",()=>exactDimer(1,1,-1)],["invalid density",()=>relaxation({re:2})],["tampered bytes",()=>ingest([98],abc)],["negative oscillator",()=>dielectric(2,[{E0:2,strength:-1,gamma:.1}])],["invalid hazard",()=>endurance(10,1.1)]]){let ok=false;try{fn()}catch{ok=true}check("reject "+n,ok?0:1,0);}
 return {status:"PASS",checks,exact:ex,chain:h,relaxation:r,fit,dielectric:opt,endurance:e};
}
export {exactDimer,exactPhaseRange,hubbardChain,relaxation,thermalRates,sha256,ingest,uncertainty,dielectric,endurance,readiness,selfTest};
if(typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href)console.log(JSON.stringify(selfTest(loss),null,2));
