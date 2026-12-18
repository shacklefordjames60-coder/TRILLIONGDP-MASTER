// JS-PHSE-016 / JS-PHSE-001 v0.2.0 research module
// JShackleford Photonic Hidden-State Engine; James Marcelle Shackelford / Trillion GDP Consulting.
// Inspired by DOI 10.1103/x43y-61c1; NOT a reproduction of the paper.
// Single-particle open tight-binding chain with a classical collective staggered bond coordinate q.
// H_ab=-(J+g*(-1)^a*q)*exp(iA); E=expectation(H)+K*q^2/2+M*v^2/2.
// M*q''=-dE/dq, and work'=expectation(dH/dA)*A'. q dimensionless; time fs; energy eV; M eV fs^2.
// Explicit RK4 with no renormalization; no damping, many-body correlations, material fit or polarization.
// Parameters illustrative. No evidence of metastability, physical switching, or commercial performance.
// Run: node coupled.mjs ; import {simulate,selfTest} for programmatic use.
const HBAR=0.6582119569;
function config(overrides={}){
 const p={n:8,J:0.12,g:0.04,K:0.08,M:8,A0:0.5,center:12,sigma:2.55,omega:1.5,q0:0.02,v0:0,dt:0.05,T:40,...overrides};
 for(const [k,v] of Object.entries(p))if(!Number.isFinite(v))throw Error("Nonfinite "+k);
 if(!Number.isInteger(p.n)||p.n<2||p.n>64||p.n%2||p.K<=0||p.M<=0||p.sigma<=0||p.dt<=0||p.T<=0||p.T/p.dt>20000)throw Error("Invalid configuration");
 return p;
}

function pulse(t,p){
 const d=t-p.center,e=p.A0*Math.exp(-0.5*(d/p.sigma)**2);
 return [e*Math.sin(p.omega*d),e*(p.omega*Math.cos(p.omega*d)-d/p.sigma**2*Math.sin(p.omega*d))];
}

function evaluate(y,t,p){
 const l=2*p.n,q=y[l],v=y[l+1],work=y[l+2],[A,Adot]=pulse(t,p),c=Math.cos(A),s=Math.sin(A);
 const dy=new Array(l+3).fill(0);
 let Eel=0,B=0,norm=0,position=0,dEdA=0;
 for(let i=0;i<p.n;i++){const prob=y[2*i]**2+y[2*i+1]**2;norm+=prob;position+=(i-(p.n-1)/2)*prob;}
 for(let i=0;i<p.n-1;i++){
  const a=2*i,b=a+2,sign=i%2===0?1:-1,J=p.J+p.g*sign*q;
  const re=y[a]*y[b]+y[a+1]*y[b+1],im=y[a]*y[b+1]-y[a+1]*y[b];
  const bond=2*(c*re-s*im);
  B+=sign*bond; Eel-=J*bond; dEdA+=2*J*(s*re+c*im);
  // i*hbar*dpsi/dt = H*psi, H_ab=-J*exp(iA), H_ba=conjugate
  dy[a]+=-J*(s*y[b]+c*y[b+1])/HBAR;
  dy[a+1]+=J*(c*y[b]-s*y[b+1])/HBAR;
  dy[b]+=-J*(-s*y[a]+c*y[a+1])/HBAR;
  dy[b+1]+=J*(c*y[a]+s*y[a+1])/HBAR;
 }
 const force=p.g*B-p.K*q;
 dy[l]=v;dy[l+1]=force/p.M;dy[l+2]=dEdA*Adot;
 const E=Eel+0.5*p.K*q*q+0.5*p.M*v*v;
 return {dy,obs:{t,norm,q,v,position_sites:position,bondOrder:B/(p.n-1),force,Eel,E,work,balance:E-work}};
}

function step(y,t,h,p){
 const f=(z,u)=>evaluate(z,u,p).dy,a=f(y,t),b=f(y.map((v,i)=>v+h*a[i]/2),t+h/2),c=f(y.map((v,i)=>v+h*b[i]/2),t+h/2),d=f(y.map((v,i)=>v+h*c[i]),t+h);
 return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
}

function simulate(overrides={}){
 const p=config(overrides),l=2*p.n,m=Math.ceil(p.T/p.dt),h=p.T/m;
 let y=new Array(l+3).fill(0);y[p.n-2]=Math.SQRT1_2;y[p.n]=Math.SQRT1_2;y[l]=p.q0;y[l+1]=p.v0;
 const rows=[evaluate(y,0,p).obs];
 for(let i=0;i<m;i++){y=step(y,i*h,h,p);if(!y.every(Number.isFinite))throw Error("Nonfinite trajectory");rows.push(evaluate(y,(i+1)*h,p).obs);}
 return {status:"SIMULATED_NOT_EXPERIMENTAL",parameters:p,rows,finalState:y};
}

function selfTest(){
 const checks=[];function check(name,value,limit){if(!Number.isFinite(value)||value>limit)throw Error(name+": "+value+" > "+limit);checks.push({name,value,limit});}
 const max=(a,f)=>a.reduce((m,r)=>Math.max(m,Math.abs(f(r))),0),dist=(a,b)=>Math.hypot(...a.map((v,i)=>v-b[i]));
 const d=simulate(),u=simulate({A0:0}),z=simulate({g:0,q0:0.1,v0:0.02}),f=d.rows.at(-1);
 check("initial norm",Math.abs(d.rows[0].norm-1),1e-14);
 check("driven norm conservation",max(d.rows,r=>r.norm-1),1e-7);
 check("undriven norm conservation",max(u.rows,r=>r.norm-1),1e-7);
 check("undriven total energy conservation",max(u.rows,r=>r.E-u.rows[0].E),1e-8);
 check("driven energy-work balance",max(d.rows,r=>r.balance-d.rows[0].balance),1e-7);
 check("zero pump work",max(u.rows,r=>r.work),0);
 const w=Math.sqrt(z.parameters.K/z.parameters.M);
 check("decoupled analytical oscillator",max(z.rows,r=>r.q-0.1*Math.cos(w*r.t)-0.02/w*Math.sin(w*r.t)),1e-8);
 const p=d.parameters,y=d.finalState.slice(),i=2*p.n,eps=1e-5;
 const yp=y.slice(),ym=y.slice();yp[i]+=eps;ym[i]-=eps;
 const grad=(evaluate(yp,p.T,p).obs.E-evaluate(ym,p.T,p).obs.E)/(2*eps);
 check("force negative energy gradient",Math.abs(grad+evaluate(y,p.T,p).obs.force),1e-9);
 const a=simulate({dt:0.2}),b=simulate({dt:0.1}),e1=dist(a.finalState,b.finalState),e2=dist(b.finalState,d.finalState);
 check("RK4 inverse refinement ratio",e2/e1,0.12);
 check("fine-medium state difference",e2,1e-5);
 check("final time",Math.abs(f.t-p.T),1e-12);
 check("feedback differs from decoupled lattice",Math.abs(d.rows.at(-1).q-simulate({g:0}).rows.at(-1).q)>1e-4?0:1,0);
 for(const bad of [{M:0},{K:-1},{n:3},{dt:0},{A0:Infinity}]){let rejected=false;try{simulate(bad)}catch{rejected=true}check("invalid "+Object.keys(bad)[0]+" rejected",rejected?0:1,0);}
 return {status:"PASS",checks,refinement:{coarseMedium:e1,mediumFine:e2},final:f};
}
export {simulate,selfTest};
if(typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href) console.log(JSON.stringify(selfTest(),null,2));
