// JS-PHSE-031–040 / v0.5.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Inspired by DOI 10.1103/x43y-61c1, not reproduction.
// 031: original open bond-coupled single-particle model at A=0, adiabatic energy, numerical grid search, NOT exhaustive certification. Search bound derives from ||dH/dq|| <= 2g.
// 032: assumed Arrhenius barrier/attempt rate, not measured retention.
// 033: driven two-site specialization, no validated switching; eV, fs, dimensionless q.
// 034/035: CSV and analytic dimer spectral grid fit; synthetic evidence only.
// 036: spectrum integration with injected film function from devices.mjs, supplied optical constants; test uses stub, not actual cross-module execution.
// 037: shortwave optical power, not heat gain or thermal transport.
// 038: ideal multilevel readout; 039: ideal optoelectronic regeneration, not all-optical cascade.
// 040: integration report blocks device readiness. No state-to-optics material calibration.
// Run node integration.mjs (Node 20+).
function finite(x){if(!Number.isFinite(x))throw Error("Nonfinite input");return x;}

function config(o={}){const p={n:8,J:.12,g:.04,K:.08,...o};Object.values(p).forEach(finite);if(!Number.isInteger(p.n)||p.n<2||p.n>32||p.J<=0||p.g<0||p.K<=0)throw Error("Invalid bond model");return p;}

function ground(q,p){
 finite(q);const A=Array.from({length:p.n},()=>Array(p.n).fill(0));for(let i=0;i<p.n-1;i++)A[i][i+1]=A[i+1][i]=-(p.J+p.g*(i%2===0?1:-1)*q);
 for(let it=0;it<100*p.n*p.n;it++){let m=0,j=0,k=1;for(let x=0;x<p.n;x++)for(let y=x+1;y<p.n;y++)if(Math.abs(A[x][y])>m){m=Math.abs(A[x][y]);j=x;k=y;}
 if(m<=1e-13)return Math.min(...A.map((r,i)=>r[i]));const b=A[j][k],tau=(A[k][k]-A[j][j])/(2*b),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
 A[j][j]-=t*b;A[k][k]+=t*b;A[j][k]=A[k][j]=0;for(let i=0;i<p.n;i++)if(i!==j&&i!==k){const u=A[i][j],v=A[i][k];A[i][j]=A[j][i]=c*u-s*v;A[i][k]=A[k][i]=s*u+c*v;}}
 throw Error("Eigensolver failed");
}

function energy(q,p){return ground(q,p)+p.K*q*q/2;}

function scan(o={},steps=400){
 const p=config(o);if(!Number.isInteger(steps)||steps<20||steps>4000)throw Error("Invalid grid");const bound=2*p.g/p.K+.1,rows=Array.from({length:steps+1},(_,i)=>{const q=-bound+2*bound*i/steps;return {q,E:energy(q,p)};}),extrema=[];
 for(let i=1;i<steps;i++){const l=rows[i-1],m=rows[i],r=rows[i+1],min=m.E<l.E&&m.E<r.E,max=m.E>l.E&&m.E>r.E;if(!min&&!max)continue;let a=l.q,b=r.q;for(let j=0;j<50;j++){const u=(2*a+b)/3,v=(a+2*b)/3;if((energy(u,p)<energy(v,p))===min)b=v;else a=u;}const q=(a+b)/2;extrema.push({kind:min?"MINIMUM":"MAXIMUM",q,E:energy(q,p)});}
 return {status:"GRID_SEARCH_NOT_CERTIFIED",p,bound,steps,extrema,minima:extrema.filter(x=>x.kind==="MINIMUM")};
}

function retention(B,T,attempt){[B,T,attempt].forEach(finite);if(B<0||T<=0||attempt<=0)throw Error("Invalid thermal inputs");const logSeconds=B/(8.617333262e-5*T)-Math.log(attempt);return {status:"ASSUMED_ARRHENIUS",logSeconds,seconds:logSeconds>709?null:Math.exp(logSeconds)};}

function dynamicDimer(o={}){
 const p={J:.12,g:.04,K:.08,M:8,A0:.5,omega:1.5,sigma:2.55,center:12,T:40,dt:.05,...o};Object.values(p).forEach(finite);
 if(p.J<=0||p.g<0||p.K<=0||p.M<=0||p.sigma<=0||p.dt<=0||p.T<=0||p.T/p.dt>20000)throw Error("Invalid drive");
 const hb=.6582119569,N=Math.ceil(p.T/p.dt),h=p.T/N;let y=[Math.SQRT1_2,0,Math.SQRT1_2,0,p.g/p.K,0,0];
 function ev(z,t){const [a,b,c,d,q,v,w]=z,u=t-p.center,env=p.A0*Math.exp(-.5*(u/p.sigma)**2),A=env*Math.sin(p.omega*u),Adot=env*(p.omega*Math.cos(p.omega*u)-u/p.sigma**2*Math.sin(p.omega*u)),C=Math.cos(A),S=Math.sin(A),j=p.J+p.g*q,re=a*c+b*d,im=a*d-b*c,B=2*(C*re-S*im),E=-j*B+p.K*q*q/2+p.M*v*v/2;return {f:[-j*(S*c+C*d)/hb,j*(C*c-S*d)/hb,-j*(-S*a+C*b)/hb,j*(C*a+S*b)/hb,v,(p.g*B-p.K*q)/p.M,2*j*(S*re+C*im)*Adot],row:{t,q,norm:a*a+b*b+c*c+d*d,E,work:w,balance:E-w}};}
 const rows=[ev(y,0).row];for(let i=0;i<N;i++){const t=i*h,f=(z,u)=>ev(z,u).f,a=f(y,t),b=f(y.map((v,k)=>v+h*a[k]/2),t+h/2),c=f(y.map((v,k)=>v+h*b[k]/2),t+h/2),d=f(y.map((v,k)=>v+h*c[k]),t+h);y=y.map((v,k)=>v+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);y.forEach(finite);rows.push(ev(y,t+h).row);}
 return {status:"DRIVEN_DIMER_NO_RETENTION_CLAIM",rows,final:y};
}

function parseSpectrum(csv){if(typeof csv!=="string"||csv.length>1e6)throw Error("Invalid CSV");const lines=csv.trim().split(/\r?\n/);if(lines.shift()?.trim()!=="energy_eV,response")throw Error("Invalid header");const r=lines.map(l=>{const a=l.split(",").map(s=>s.trim());if(a.length!==2||a.some(s=>s===""))throw Error("Invalid row");return {energy_eV:finite(Number(a[0])),response:finite(Number(a[1]))};});if(r.length<3||r.length>20000||r.some((x,i)=>x.energy_eV<0||(i&&x.energy_eV<=r[i-1].energy_eV)))throw Error("Invalid energy grid");return r;}

function loss(E,J,eta){[E,J,eta].forEach(finite);if(E<0||J<=0||eta<=0)throw Error("Invalid response parameters");const d=2*J;return E*E*eta*d/(((d-E)**2+eta**2)*((d+E)**2+eta**2));}

function fit(rows,Js,etas){if(!Array.isArray(rows)||rows.length<3||!Array.isArray(Js)||!Array.isArray(etas)||!Js.length||!etas.length||rows.length*Js.length*etas.length>2e6)throw Error("Invalid fit grid");let best=null;for(const J of Js)for(const eta of etas){const mse=rows.reduce((a,r)=>a+(finite(r.response)-loss(r.energy_eV,J,eta))**2,0)/rows.length;if(!best||mse<best.mse)best={J,eta,mse};}return {status:"GRID_FIT_NOT_MATERIAL_CERTIFIED",...best};}

function weighted(rows){if(!Array.isArray(rows)||rows.length<2||rows.length>20000)throw Error("Invalid spectrum");let a=0,b=0;for(let i=0;i<rows.length;i++){const r=rows[i];[r.lambda_nm,r.weight,r.T].forEach(finite);if(r.lambda_nm<=0||r.weight<0||r.T<0||r.T>1||(i&&r.lambda_nm<=rows[i-1].lambda_nm))throw Error("Invalid spectral row");if(i){const l=rows[i-1],h=r.lambda_nm-l.lambda_nm;a+=h*(l.weight*l.T+r.weight*r.T)/2;b+=h*(l.weight+r.weight)/2;}}if(b<=0)throw Error("Zero spectral weight");return a/b;}

function broadband(film,layersAt,samples,n0=1,ns=1){if(typeof film!=="function"||typeof layersAt!=="function")throw Error("Require solver and constants");const rows=samples.map(s=>({...s,T:film(s.lambda_nm,layersAt(s.lambda_nm),n0,ns).T}));return {status:"SUPPLIED_CONSTANTS_ONLY",rows,T:weighted(rows)};}

function solar(rows,I){if(finite(I)<0||rows.some(r=>Math.abs(r.R+r.T+r.A-1)>1e-9))throw Error("Invalid energy balance");const result={};for(const k of ["R","T","A"])result[k]=I*weighted(rows.map(r=>({...r,T:r[k]})));return {status:"SHORTWAVE_OPTICAL_ONLY",...result};}

function multibit(levels,signal,error=0){if(!Array.isArray(levels)||levels.length<2||levels.length>256||(levels.length&(levels.length-1)))throw Error("Invalid levels");levels.forEach((x,i)=>{if(finite(x)<0||x>1||(i&&x<=levels[i-1]))throw Error("Invalid level");});if(finite(signal)<0||signal>1||finite(error)<0)throw Error("Invalid readout");let code=0;for(let i=1;i<levels.length;i++)if(Math.abs(signal-levels[i])<Math.abs(signal-levels[code]))code=i;const margin=Math.min(...levels.slice(1).map((x,i)=>Math.abs(signal-(x+levels[i])/2)));return {bits:Math.log2(levels.length),code:margin>error?code:null,margin,confident:margin>error};}

function cascade(inputs,eff=.9,threshold=.4){if(!Array.isArray(inputs)||inputs.length<2||inputs.length>100||inputs.some(x=>x!==0&&x!==1)||finite(eff)<=0||eff>1||finite(threshold)<=0||threshold>=1)throw Error("Invalid cascade");let bit=inputs[0],stages=[];if(eff<=threshold)return {status:"INSUFFICIENT_MARGIN",output:null,stages};for(const b of inputs.slice(1)){const signal=eff*Math.sin(Math.PI*(bit-b)/2)**2;bit=signal>threshold?1:0;stages.push({signal,regeneratedBit:bit});}return {status:"IDEAL_OPTOELECTRONIC_REGENERATION",output:bit,stages};}

function report(o={}){const landscape=scan(o.bond??{}),drive=dynamicDimer(o.drive??{});return {status:"SIMULATED_NOT_EXPERIMENTAL",landscape,drive:{initial:drive.rows[0],final:drive.rows.at(-1)},gates:{experimentalData:"NOT_INGESTED",opticalConstants:"NOT_CALIBRATED",stateToOptics:"NOT_ESTABLISHED",retention:"NOT_VALIDATED",deviceReady:false}};}

function selfTest(){const checks=[];function check(name,v,lim=1e-10){if(!Number.isFinite(v)||Math.abs(v)>lim)throw Error(name+": "+v+" > "+lim);checks.push({name,value:v,limit:lim});}
 const p=config({n:2}),u=config({g:0});check("analytic dimer",ground(.2,p)+Math.abs(p.J+p.g*.2));check("uniform chain",ground(0,u)+2*u.J*Math.cos(Math.PI/(u.n+1)));const d=scan({n:2}),L=scan(),F=scan({},800);check("dimer minimum count",d.minima.length-1,0);check("dimer minimum q",d.minima[0].q-.5,1e-6);check("scan minimum count refinement",L.minima.length-F.minima.length,0);check("scan coordinate refinement",L.minima[0].q-F.minima[0].q,1e-5);
 check("zero barrier",retention(0,300,1e12).seconds-1e-12,1e-24);check("thermal monotonicity",retention(.1,300,1e12).seconds>retention(.05,300,1e12).seconds?0:1,0);
 const drive=dynamicDimer(),off=dynamicDimer({A0:0}),offFine=dynamicDimer({A0:0,dt:.025}),err=r=>Math.max(...r.rows.map(x=>Math.abs(x.q-.5))),e0=err(off),e1=err(offFine);
 check("undriven equilibrium coarse",e0,1e-8);check("undriven equilibrium fine",e1,1e-9);check("equilibrium refinement ratio",e1/e0,.2);check("driven norm",Math.max(...drive.rows.map(r=>Math.abs(r.norm-1))),1e-7);check("driven energy-work",Math.max(...drive.rows.map(r=>Math.abs(r.balance-drive.rows[0].balance))),1e-7);
 const csv="energy_eV,response\n"+Array.from({length:21},(_,i)=>{const E=.1+i*.01;return E+","+loss(E,.12,.02);}).join("\n"),rows=parseSpectrum(csv),f=fit(rows,[.1,.12,.14],[.01,.02,.03]);check("synthetic fit J",f.J-.12);check("synthetic fit eta",f.eta-.02);check("synthetic fit residual",f.mse);check("synthetic holdout",loss(.255,f.J,f.eta)-loss(.255,.12,.02));
 const s=[{lambda_nm:400,weight:1,T:.2,R:.3,A:.5},{lambda_nm:500,weight:1,T:.4,R:.3,A:.3},{lambda_nm:600,weight:1,T:.6,R:.3,A:.1}];check("weighted transmission",weighted(s)-.4);check("injected solver contract",broadband(()=>({T:.5}),()=>[],s).T-.5);const S=solar(s,1000);check("solar power balance",S.R+S.T+S.A-1000,1e-9);
 for(let i=0;i<4;i++){const l=[.1,.3,.6,.9],r=multibit(l,l[i],.05);check("two bit decode "+i,r.code-i,0);check("two bit margin "+i,r.confident?0:1,0);}check("ambiguous read blocked",multibit([.1,.3,.6,.9],.2,.01).code===null?0:1,0);
 for(let i=0;i<8;i++){const b=[i&1,(i>>1)&1,(i>>2)&1];check("regenerated parity "+i,cascade(b).output-(b[0]^b[1]^b[2]),0);}
 check("insufficient margin",cascade([1,0],.3).output===null?0:1,0);check("readiness fail closed",report().gates.deviceReady?1:0,0);
 for(const [name,fn] of [["CSV order",()=>parseSpectrum("energy_eV,response\n1,2\n0,3\n2,4")],["CSV missing",()=>parseSpectrum("energy_eV,response\n0,\n1,2\n2,3")],["temperature",()=>retention(.1,-1,1)],["zero weight",()=>weighted(s.map(r=>({...r,weight:0})))],["solar nonconservation",()=>solar(s.map(r=>({...r,A:0})),1000)]]){let ok=false;try{fn()}catch{ok=true}check("reject "+name,ok?0:1,0);}
 return {status:"PASS",checks,landscape:L,refined:F,driveFinal:drive.rows.at(-1),fit:f,solar:S};
}
export {scan,retention,dynamicDimer,parseSpectrum,loss,fit,weighted,broadband,solar,multibit,cascade,report,selfTest};
if(typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href) console.log(JSON.stringify(selfTest(),null,2));
