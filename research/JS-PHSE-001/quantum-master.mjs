// JS-PHSE-141–148/150 v1.6.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Known AR1 covariance grid fit; normal-mean coverage fixture;
// single-chain MH; conditional Lipschitz grid bound; four-site extended Hubbard;
// ideal independent Pauli binomial MLE; finite two-resonance shape search; heuristic residual labels.
// No measured data, certified interval arithmetic, or laboratory validation.
function finite(...x){if(x.some(v=>!Number.isFinite(v)))throw Error("Nonfinite input")}

function vector(x,min=1){if(!Array.isArray(x)||x.length<min||x.length>10000)throw Error("Invalid vector");x.forEach(v=>finite(v))}

function covarianceFit(times,y,sigma,rho,k,rises,decays,design){
 vector(times,8);vector(y,8);vector(rises);vector(decays);finite(sigma,rho);
 if(times.length!==y.length||sigma<=0||Math.abs(rho)>=1||times[1]<=times[0]||times.some((t,i)=>i&&Math.abs(t-times[i-1]-(times[1]-times[0]))>1e-8)||rises.concat(decays).some(v=>v<=0)||typeof design!=="function"||!Array.isArray(k)||times.length*k.length*rises.length*decays.length>2e7)throw Error("Invalid fit");
 const w=a=>a.map((v,i)=>i?(v-rho*a[i-1])/(sigma*Math.sqrt(1-rho*rho)):v/sigma),z=w(y);let best=null;
 for(const rise of rises)for(const decay of decays){const x=w(design(times,rise,decay,k,"riseDecay")),xx=x.reduce((s,v)=>s+v*v,0);if(!(xx>0))continue;const a=x.reduce((s,v,i)=>s+v*z[i],0)/xx,chi2=x.reduce((s,v,i)=>s+(z[i]-a*v)**2,0);if(!best||chi2<best.chi2)best={rise,decay,a,chi2};}
 if(!best)throw Error("Unidentifiable");return {status:"KNOWN_AR1_FINITE_NONLINEAR_GRID",...best};
}

function random(seed){if(!Number.isSafeInteger(seed))throw Error("Invalid seed");let s=seed>>>0;const uniform=()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return (s+.5)/4294967296};return {uniform,normal:()=>Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform())}}

function coverage(B,n,seed=19){if(!Number.isInteger(B)||B<100||B>100000||!Number.isInteger(n)||n<2||B*n>2e6)throw Error("Invalid budget");const r=random(seed),half=1.959963984540054/Math.sqrt(n);let inside=0;for(let j=0;j<B;j++){let sum=0;for(let i=0;i<n;i++)sum+=r.normal();if(Math.abs(sum/n)<=half)inside++;}return {status:"KNOWN_NORMAL_MEAN_COVERAGE_FIXTURE",B,n,inside,coverage:inside/B,mcSE:Math.sqrt((inside/B)*(1-inside/B)/B)}}

function metropolis(logDensity,initial,step,n=30000,burn=3000,seed=11){finite(initial,step);if(typeof logDensity!=="function"||step<=0||!Number.isInteger(n)||n<100||n>200000||!Number.isInteger(burn)||burn<0||burn>=n-10)throw Error("Invalid chain");const r=random(seed),draw=[];let x=initial,l=logDensity(x),accepted=0;finite(l);for(let i=0;i<n;i++){const p=x+step*r.normal(),lp=logDensity(p);if(Number.isNaN(lp)||lp===Infinity)throw Error("Invalid density");if(Math.log(r.uniform())<lp-l){x=p;l=lp;accepted++;}if(i>=burn)draw.push(x);}const mean=draw.reduce((s,v)=>s+v,0)/draw.length,variance=draw.reduce((s,v)=>s+(v-mean)**2,0)/draw.length;return {status:"SINGLE_CHAIN_MH_DIAGNOSTIC_ONLY",mean,variance,acceptance:accepted/n,samples:draw.length}}

function globalGrid(fn,lo,hi,N,L){finite(lo,hi,N,L);if(typeof fn!=="function"||lo>=hi||!Number.isInteger(N)||N<2||N>100000||L<0)throw Error("Invalid grid");let best=null;const step=(hi-lo)/N;for(let i=0;i<=N;i++){const x=i===N?hi:lo+i*step,y=fn(x);finite(y);if(!best||y<best.y)best={x,y};}return {status:"CONDITIONAL_LIPSCHITZ_BOUND_FLOAT",best,lower:best.y-L*step/2,upper:best.y,step}}

function extendedHubbard(J,U,V){
 finite(J,U,V);if(J<=0||U<0||V<0)throw Error("Invalid model");
 const n=4,pc=x=>{let k=0;while(x){x&=x-1;k++}return k},masks=Array.from({length:16},(_,i)=>i).filter(i=>pc(i)===2),states=masks.flatMap(u=>masks.map(d=>u|(d<<4))),index=new Map(states.map((s,i)=>[s,i])),N=states.length,H=Array.from({length:N},()=>Array(N).fill(0));
 for(let i=0;i<N;i++){const s=states[i],occ=j=>((s>>j)&1)+((s>>(j+4))&1);H[i][i]=U*pc((s&15)&(s>>4))+V*(occ(0)*occ(1)+occ(1)*occ(2)+occ(2)*occ(3));for(const sh of [0,4])for(let j=0;j<3;j++){const a=1<<(sh+j),b=a<<1;if(Boolean(s&a)!==Boolean(s&b))H[index.get(s^a^b)][i]-=J}}
 const shift=Math.max(...H.map((r,i)=>r[i]+r.reduce((a,b,j)=>a+(j===i?0:Math.abs(b)),0)))+J;let v=Array(N).fill(1/Math.sqrt(N)),E=0,res=Infinity,it=0;
 for(;it<50000;it++){const Hv=H.map(r=>r.reduce((s,x,j)=>s+x*v[j],0));E=v.reduce((s,x,j)=>s+x*Hv[j],0);res=Math.hypot(...Hv.map((x,j)=>x-E*v[j]));if(res<1e-11)break;const w=Hv.map((x,j)=>shift*v[j]-x),norm=Math.hypot(...w);v=w.map(x=>x/norm);}
 if(res>=1e-11)throw Error("Power iteration not converged");return {status:"FOUR_SITE_EXTENDED_HUBBARD_NUMERICAL",dimension:N,energy:E,residual:res,iterations:it};
}

function tomographyMLE(counts){
 if(!Array.isArray(counts)||counts.length!==3||counts.some(c=>!Array.isArray(c)||c.length!==2||c.some(v=>!Number.isSafeInteger(v)||v<0||v>1e9)||c[0]+c[1]===0))throw Error("Invalid counts");
 const raw=counts.map(([p,m])=>(p-m)/(p+m));
 if(Math.hypot(...raw)<=1)return {status:"BINOMIAL_PAULI_MLE",bloch:raw,constrained:false,norm:Math.hypot(...raw)};
 const coordinate=(j,lambda)=>{const [p,m]=counts[j],grad=x=>p/(1+x)-m/(1-x)-2*lambda*x;let lo=-1+1e-14,hi=1-1e-14;if(grad(lo)<=0)return -1;if(grad(hi)>=0)return 1;for(let i=0;i<80;i++){const mid=(lo+hi)/2;if(grad(mid)>0)lo=mid;else hi=mid;}return (lo+hi)/2;};
 let lo=0,hi=1;const at=l=>[0,1,2].map(j=>coordinate(j,l));while(Math.hypot(...at(hi))>1){hi*=2;if(hi>1e15)throw Error("Constraint failure");}
 for(let i=0;i<80;i++){const m=(lo+hi)/2;if(Math.hypot(...at(m))>1)lo=m;else hi=m;}
 const bloch=at(hi);return {status:"BINOMIAL_PAULI_MLE",bloch,constrained:true,norm:Math.hypot(...bloch)};
}

function resonanceFit(model,multiFit,rows,first,second,background){
 if(!Array.isArray(first)||!Array.isArray(second)||!first.length||!second.length||first.length*second.length>2500)throw Error("Invalid candidates");
 let best=null,count=0;for(const a of first)for(const b of second){if(!(a.E0<b.E0))continue;const result=multiFit(model,rows,[a,b],background);count++;if(!best||result.sse<best.sse)best={oscillators:[{...a,f:result.f[0]},{...b,f:result.f[1]}],sse:result.sse};}
 if(!best)throw Error("No ordered candidates");return {status:"FINITE_RESONANCE_SHAPE_SEARCH",count,...best};
}

function classify(residual,threshold=4){vector(residual,3);finite(threshold);if(threshold<=0)throw Error("Invalid threshold");const flags=residual.flatMap((v,i)=>Math.abs(v)>threshold?[i]:[]),runs=[];for(const i of flags){const last=runs.at(-1);if(last&&i===last.at(-1)+1)last.push(i);else runs.push([i]);}return {status:"HEURISTIC_STANDARDIZED_RESIDUAL_LABELS",flags,label:!flags.length?"NONE":runs.some(r=>r.length>=3)?"PERSISTENT_EXCURSION":runs.every(r=>r.length===1)?"ISOLATED_SPIKES":"SHORT_CLUSTER"}}

function gate(){return {status:"HOLD_EXPERIMENTAL_REVIEW",experimentalCertified:false,productionReady:false}}

function selfTest(api){
 const checks=[];function c(name,v,l=1e-10){if(!Number.isFinite(v)||Math.abs(v)>l)throw Error(name+": "+v);checks.push(name)}
 const times=Array.from({length:81},(_,i)=>-40+i*4),k=api.irf(4,4),signal=api.design(times,30,180,k,"riseDecay").map(x=>.7*x),f=covarianceFit(times,signal,.01,.6,k,[20,30,40],[120,180,240],api.design);
 c("cov rise",f.rise-30);c("cov decay",f.decay-180);c("cov amplitude",f.a-.7);c("cov residual",f.chi2);
 const cov=coverage(4000,16);c("coverage near nominal",cov.coverage-.95,.02);c("coverage SE",cov.mcSE>0?0:1,0);c("coverage repeat",coverage(4000,16).inside-cov.inside,0);
 const mh=metropolis(x=>-x*x/2,0,1.5);c("MH mean",mh.mean,.08);c("MH variance",mh.variance-1,.12);c("MH acceptance",mh.acceptance>.2&&mh.acceptance<.8?0:1,0);
 const gg=globalGrid(x=>Math.sin(x),-4,4,1000,1);c("global bound lower",gg.lower<=-1?0:1,0);c("global bound upper",gg.upper>=-1?0:1,0);c("global gap",gg.upper-gg.lower-.004);
 const h0=extendedHubbard(.12,0,0),h1=extendedHubbard(.12,.8,0),h2=extendedHubbard(.12,.8,.15);c("Hubbard free",h0.energy+.5366563145999493);c("Hubbard previous",h1.energy+.15724667640879314);c("Hubbard V monotonic",h2.energy>=h1.energy?0:1,0);c("Hubbard residual",h2.residual,1e-10);
 const t=tomographyMLE([[70,30],[50,50],[60,40]]),p=tomographyMLE([[95,5],[95,5],[50,50]]);c("MLE unconstrained",t.bloch[0]-.4);c("MLE physical",p.norm-1);c("MLE symmetry",p.bloch[0]-Math.SQRT1_2);c("MLE constrained",p.constrained?0:1,0);
 const osc=[{E0:1.4,gamma:.1,f:.8},{E0:2.1,gamma:.2,f:1.7}],rows=Array.from({length:41},(_,i)=>{const E=1+.04*i,r=api.lorentz(E,1.5,osc);return {E,re:r.re,im:r.im}}),grid=(e,g)=>e.flatMap(E0=>g.map(gamma=>({E0,gamma}))),fit=resonanceFit(api.lorentz,api.multiFit,rows,grid([1.3,1.4,1.5],[.1,.15]),grid([2,2.1,2.2],[.15,.2]),1.5);
 c("resonance first",fit.oscillators[0].E0-1.4);c("resonance second",fit.oscillators[1].E0-2.1);c("damping first",fit.oscillators[0].gamma-.1);c("damping second",fit.oscillators[1].gamma-.2);c("strength first",fit.oscillators[0].f-.8);c("strength second",fit.oscillators[1].f-1.7);c("resonance residual",fit.sse);
 c("isolated",classify([0,5,0]).label==="ISOLATED_SPIKES"?0:1,0);c("persistent",classify([0,5,6,7,0]).label==="PERSISTENT_EXCURSION"?0:1,0);c("short cluster",classify([0,5,6,0]).label==="SHORT_CLUSTER"?0:1,0);c("clean",classify([0,1,0]).label==="NONE"?0:1,0);c("gate closed",gate().productionReady?1:0,0);
 for(const [name,fn] of [["bad covariance",()=>covarianceFit(times,signal,.01,1,k,[30],[180],api.design)],["bad chain",()=>metropolis(x=>-x*x,0,-1)],["bad V",()=>extendedHubbard(.1,.2,-1)],["bad counts",()=>tomographyMLE([[0,0],[1,2],[1,2]])],["bad bound",()=>globalGrid(x=>x,1,0,10,1)]]){let ok=false;try{fn()}catch{ok=true}c("reject "+name,ok?0:1,0)}
 return {status:"PASS",checks,fit:f,coverage:cov,mh,global:gg,hubbard:h2,tomography:p,resonance:fit};
}
export {covarianceFit,coverage,metropolis,globalGrid,extendedHubbard,tomographyMLE,resonanceFit,classify,gate,selfTest};
