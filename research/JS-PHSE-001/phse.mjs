// JS-PHSE-001 v0.1.0 — JShackleford Photonic Hidden-State Engine
// Research attribution: James Marcelle Shackelford / Trillion GDP Consulting.
// Inspired by Banu et al., Physical Review Letters (2026), DOI 10.1103/x43y-61c1.
// Institutional source: https://www.isct.ac.jp/en/news/mgy32nipxgp2
// SIMULATION ONLY. Open finite single-particle tight-binding chain, prescribed
// Gaussian pump / bond modulation / staggered on-site response; no self-consistent
// lattice dynamics, many-body interactions, experimental fit, metastability proof,
// reflectance, conductivity, or physical polarization. Position is in lattice sites.
// All energies in eV, times in fs, omega in rad/fs; parameters illustrative only.
// No external dependencies. Run: node phse.mjs
// For time-series data: import {simulate} from './phse.mjs'; simulate().rows
// Integrator: explicit RK4, no renormalization; monitor norm and timestep convergence.
const HBAR=0.6582119569;
function parameters(overrides={}) {
  const p={n:8,t0:0.12,delta:0.025,phaseAmplitude:0.4,pulseCenter:12,pulseSigma:2.55,omega:1.5,latticeAmplitude:0.015,latticeDelay:18,latticeRise:4,dt:0.05,duration:40,...overrides};
  for(const [k,v] of Object.entries(p)) if(!Number.isFinite(v)) throw new Error("Nonfinite "+k);
  if(!Number.isInteger(p.n)||p.n<2||p.n>64||p.n%2||p.dt<=0||p.duration<=0||p.duration/p.dt>100000||p.pulseSigma<=0||p.latticeRise<=0) throw new Error("Invalid grid or material parameters");
  return p;
}

function fields(t,p) {
  const x=(t-p.pulseCenter)/p.pulseSigma;
  const envelope=Math.exp(-x*x/2);
  return {phase:p.phaseAmplitude*envelope*Math.sin(p.omega*(t-p.pulseCenter)),delta:p.delta*envelope,lattice:p.latticeAmplitude*(1+Math.tanh((t-p.latticeDelay)/p.latticeRise))/2};
}

function applyH(y,t,p) {
  const f=fields(t,p), out=new Array(y.length).fill(0);
  for(let i=0;i<p.n;i++) {
    const v=(i%2===0?1:-1)*f.lattice;
    out[2*i]+=v*y[2*i];out[2*i+1]+=v*y[2*i+1];
  }
  for(let i=0;i<p.n-1;i++) {
    const a=-(p.t0+(i%2===0?1:-1)*f.delta)*Math.cos(f.phase);
    const b=-(p.t0+(i%2===0?1:-1)*f.delta)*Math.sin(f.phase);
    const j=2*i,k=j+2;
    out[j]+=a*y[k]-b*y[k+1];out[j+1]+=b*y[k]+a*y[k+1];
    out[k]+=a*y[j]+b*y[j+1];out[k+1]+=-b*y[j]+a*y[j+1];
  }
  return out;
}

function rhs(y,t,p) {
  const h=applyH(y,t,p);
  return h.map((_,i)=>i%2===0?h[i+1]/HBAR:-h[i-1]/HBAR);
}

function rk4(y,t,h,p) {
  const a=rhs(y,t,p),b=rhs(y.map((v,i)=>v+h*a[i]/2),t+h/2,p);
  const c=rhs(y.map((v,i)=>v+h*b[i]/2),t+h/2,p);
  const d=rhs(y.map((v,i)=>v+h*c[i]),t+h,p);
  return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
}

function observables(y,t,p) {
  const f=fields(t,p),hy=applyH(y,t,p);
  let norm=0,position=0,energy=0,bondOrder=0;
  for(let i=0;i<p.n;i++){
    const j=2*i,prob=y[j]**2+y[j+1]**2;
    norm+=prob;position+=(i-(p.n-1)/2)*prob;
    energy+=y[j]*hy[j]+y[j+1]*hy[j+1];
    if(i<p.n-1){
      const re=y[j]*y[j+2]+y[j+1]*y[j+3],im=y[j]*y[j+3]-y[j+1]*y[j+2];
      bondOrder+=(i%2===0?1:-1)*2*(Math.cos(f.phase)*re-Math.sin(f.phase)*im)/(p.n-1);
    }
  }
  return {t,norm,energy_eV:energy,position_sites:position,bondOrder,imposedBondModulation_eV:f.delta,imposedSiteModulation_eV:f.lattice};
}

function simulate(overrides={}) {
  const p=parameters(overrides), nsteps=Math.ceil(p.duration/p.dt), h=p.duration/nsteps;
  let y=new Array(2*p.n).fill(0);
  y[p.n-2]=Math.SQRT1_2;y[p.n]=Math.SQRT1_2;
  const rows=[observables(y,0,p)];
  for(let i=0;i<nsteps;i++){y=rk4(y,i*h,h,p);rows.push(observables(y,(i+1)*h,p));}
  return {status:"SIMULATED_NOT_EXPERIMENTAL",parameters:p,rows,finalState:y};
}

function selfTest(){
  const checks=[];
  function check(name,value,limit){if(!Number.isFinite(value)||value>limit)throw new Error(name+": "+value+" > "+limit);checks.push({name,value,limit});}
  const a=simulate(),base=simulate({delta:0,phaseAmplitude:0,latticeAmplitude:0}),still=simulate({t0:0,delta:0,latticeAmplitude:0});
  const max=(rows,fn)=>Math.max(...rows.map(fn));
  const dist=(x,y)=>Math.hypot(...x.map((v,i)=>v-y[i]));
  check("initial norm",Math.abs(a.rows[0].norm-1),1e-14);
  check("driven norm drift",max(a.rows,r=>Math.abs(r.norm-1)),1e-7);
  check("static norm drift",max(base.rows,r=>Math.abs(r.norm-1)),1e-7);
  check("static energy drift eV",max(base.rows,r=>Math.abs(r.energy_eV-base.rows[0].energy_eV)),1e-8);
  check("static reflection symmetry",max(base.rows,r=>Math.abs(r.position_sites)),1e-12);
  check("zero Hamiltonian state invariance",dist(still.finalState,simulate({t0:0,delta:0,latticeAmplitude:0,duration:1}).finalState),1e-14);
  const coarse=simulate({dt:0.2}),medium=simulate({dt:0.1}),fine=simulate({dt:0.05});
  const e1=dist(coarse.finalState,medium.finalState),e2=dist(medium.finalState,fine.finalState);
  check("step-halving convergence ratio inverse",e2/e1,0.12);
  check("fine versus medium state error",e2,1e-5);
  check("exact final time",Math.abs(a.rows.at(-1).t-a.parameters.duration),1e-12);
  check("Hermitian energy finite",a.rows.every(r=>Number.isFinite(r.energy_eV))?0:1,0);
  let invalidRejected=false;try{simulate({dt:0});}catch{invalidRejected=true;}
  check("invalid timestep rejected",invalidRejected?0:1,0);
  return {status:"PASS",checks,stepHalving:{coarseMedium:e1,mediumFine:e2},sampleFinal:a.rows.at(-1)};
}
export {simulate,selfTest};
if (typeof process !== 'undefined' && process.argv[1] && import.meta.url === new URL('file:' + process.argv[1]).href) console.log(JSON.stringify(selfTest(),null,2));
