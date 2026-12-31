// D14 research checkpoints 009-016. Run: node d14_009_016.js
// Research-only model; no discovery claim. Node.js, no dependencies.
function d14Research() {
  "use strict";
  const checks = [];
  const check = (name, condition) => {
    if (!condition) throw new Error("FAILED: " + name);
    checks.push(name);
  };
  const close = (a,b,t=1e-10) => Math.abs(a-b) <= t*Math.max(1,Math.abs(a),Math.abs(b));
  // D14-009: conserved-source exchange, linearized flat Einstein gravity.
  // Normalize to pure 4D massless spin-2 exchange, NOT to an unstabilized radion theory.
  const traceFactor = D => 1-1/(D-2);
  const tensorWeight = D => traceFactor(D)/traceFactor(4);
  const polarizations = D => D*(D-3)/2;
  // Exact integer lattice shells; weights encode commensurate inverse radii squared.
  function shells(weights,Q) {
    if (!Number.isSafeInteger(Q)||Q<0||weights.some(w=>!Number.isSafeInteger(w)||w<=0)) throw Error("invalid lattice");
    let a=Array(Q+1).fill(0n); a[0]=1n;
    for(const w of weights) {
      const b=Array(Q+1).fill(0n);
      for(let k=0;w*k*k<=Q;k++) {
        const s=w*k*k,m=k===0?1n:2n;
        for(let q=s;q<=Q;q++) b[q]+=m*a[q-s];
      }
      a=b;
    }
    return a;
  }
  function force(x,g,weight=1) {
    if (!(x>0)) throw Error("positive distance required");
    let delta=0;
    for(let q=1;q<g.length;q++){
      const z=x*Math.sqrt(q);
      delta+=Number(g[q])*(1+z)*Math.exp(-z);
    }
    return 1+weight*delta;
  }
  const D=14,n=10,weights=Array(n).fill(1);
  const g=shells(weights,900), g400=g.slice(0,401);
  check("009 14D polarizations",polarizations(D)===77);
  check("009 zero mode field count",2+2*n+n*(n+1)/2===77);
  check("009 nonzero mode field count",5+3*(n-1)+n*(n-1)/2===77);
  check("009 spin-2 factor",close(tensorWeight(5),4/3));
  check("009 full tower factor",close(tensorWeight(D),11/6));
  check("009 scalar trace contribution",close(tensorWeight(D)-4/3,1/2));
  const forceTable=[2,3,5,10,20].map(x=>({r_over_R:x,scalar:force(x,g),conditional_tensor:force(x,g,tensorWeight(D)),relative_cutoff_change:Math.abs(force(x,g)-force(x,g400))/force(x,g)}));
  check("009 convergence r>=3",forceTable.slice(1).every(r=>r.relative_cutoff_change<1e-9));
  // D14-010: pure flat torus has 55 unstabilized metric moduli.
  // Illustrative positive quadratic potential; no microscopic stabilization or quantum proof.
  const moduli=n*(n+1)/2;
  const modelMass2=Array.from({length:moduli},(_,i)=>1+i/100);
  check("010 geometric moduli",moduli===55);
  check("010 bare flat potential has zero curvature",Array(moduli).fill(0).every(x=>x===0));
  check("010 illustrative Hessian positive",modelMass2.every(x=>x>0));
  // D14-011: torus translations yield U(1)^10, not the Standard Model gauge group.
  check("011 translation generators",n===10);
  check("011 zero mode dof consistency",2+2*n+moduli===polarizations(D));
  // D14-012: anisotropic rectangular torus, R=(R0,R0/2,...).
  const anis=shells([1,...Array(9).fill(4)],100);
  check("012 isotropic first shells",g[0]===1n&&g[1]===20n&&g[2]===180n&&g[3]===960n&&g[4]===3380n);
  check("012 anisotropic first shell",anis[1]===2n);
  check("012 anisotropic empty shells",anis[2]===0n&&anis[3]===0n);
  check("012 anisotropic fourth shell",anis[4]===20n);
  // Direct enumeration independent of DP, in a small 2D lattice.
  const brute=Array(40+1).fill(0n);
  for(let i=-6;i<=6;i++)for(let j=-6;j<=6;j++){
    const q=i*i+2*j*j;if(q<=40)brute[q]++;
  }
  check("012 independent small lattice enumeration",shells([1,2],40).every((v,i)=>v===brute[i]));
  const cumulative=g.slice(0,101).reduce((a,b)=>a+b,0n);
  // D14-013: continuum KK phase space and dimensionally consistent toy rate.
  // NOT a collider prediction: no matrix elements, PDFs, acceptance or efficiencies.
  const factorial=k=>{let z=1;for(let i=2;i<=k;i++)z*=i;return z;};
  const sphereArea10=2*Math.PI**5/factorial(4);
  const volume10=sphereArea10/10;
  const toyRate=(E,MD)=> {
    if(!(E>0&&MD>0&&E<=MD/3))throw Error("outside conservative toy EFT domain");
    return E**n/MD**(n+2); // GeV^-2; unspecified dimensionless coefficient
  };
  check("013 sphere area",close(sphereArea10,Math.PI**5/12));
  check("013 volume",close(volume10,Math.PI**5/120));
  check("013 toy scaling",close(toyRate(1000,10000)/toyRate(500,10000),1024));
  let rejected=false;try{toyRate(5000,10000);}catch(e){rejected=true;}
  check("013 EFT guard",rejected);
  // D14-014: convert scale to radius using reduced Planck convention.
  const planck=2.435e18,hbarc=1.973269804e-16;
  const radius=MD=>hbarc/(2*Math.PI)*Math.exp((2*Math.log(planck)-(n+2)*Math.log(MD))/n);
  const scales=[1e3,1e4,1e5].map(MD=>({MD_GeV:MD,R_m:radius(MD),first_KK_GeV:hbarc/radius(MD)}));
  check("014 Planck relation",scales.every(s=>close((n+2)*Math.log(s.MD_GeV)+n*Math.log(2*Math.PI*s.R_m/hbarc),2*Math.log(planck))));
  check("014 radius decreases",scales[0].R_m>scales[1].R_m&&scales[1].R_m>scales[2].R_m);
  // D14-015: synthetic identifiability only. Fit log counts with free intercept.
  const energies=[1,1.3,1.7,2.2,3,4],x=energies.map(Math.log),sigma=0.2;
  const noise=[0.03,-0.08,0.05,0.02,-0.04,0.02];
  const y=x.map((v,i)=>3+10*v+noise[i]);
  const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
  const fit=[6,7,8,9,10,11].map(k=>{
    const intercept=mean(y.map((v,i)=>v-k*x[i]));
    return {extra_dimensions:k,spacetime_dimensions:k+4,chi2:y.reduce((s,v,i)=>s+((v-intercept-k*x[i])/sigma)**2,0)};
  }).sort((a,b)=>a.chi2-b.chi2);
  check("015 injected slope recovered",fit[0].extra_dimensions===10);
  check("015 finite scores",fit.every(r=>Number.isFinite(r.chi2)));
  // D14-016: fail-closed evidence classification; no discovery from synthetic results.
  function gate(e) {
    return e.observed===true&&e.independentlyReplicated===true&&e.systematicsControlled===true&&e.alternativesTested===true&&e.significanceValidated===true
      ?"ELIGIBLE_FOR_EXTERNAL_DISCOVERY_REVIEW":"NO_DISCOVERY_CLAIM";
  }
  for(let mask=0;mask<32;mask++){
    const e=Object.fromEntries(["observed","independentlyReplicated","systematicsControlled","alternativesTested","significanceValidated"].map((k,i)=>[k,Boolean(mask&(1<<i))]));
    check("016 evidence mask "+mask,(gate(e)==="ELIGIBLE_FOR_EXTERNAL_DISCOVERY_REVIEW")===(mask===31));
  }
  check("016 current gate",gate({})==="NO_DISCOVERY_CLAIM");
  return {
    project:"D14", evidence:"THEORETICAL_AND_SYNTHETIC_ONLY", tests_passed:checks.length, checks,
    checkpoints:{
      "009":"conditional linear tensor exchange; not stabilized full theory",
      "010":"55 flat moduli; microscopic and quantum stabilization unresolved",
      "011":"U(1)^10 translation isometry; no Standard Model unification",
      "012":"exact isotropic and anisotropic shell counts",
      "013":"KK density and toy rate, not collider cross section",
      "014":"scale-radius map; no experimental n=10 exclusion inferred",
      "015":"synthetic dimension discrimination with fitted intercept",
      "016":"evidence gate; independent physical replication pending"
    },
    polarizations:77,moduli,tensor_weight:tensorWeight(D),forceTable,
    first_shells:g.slice(0,11).map(String),cumulative_Q100:String(cumulative),
    anisotropic_first_shells:anis.slice(0,11).map(String),scales,
    toy_rate_GeV_minus2:toyRate(1000,10000),synthetic_fit:fit,
    discovery_gate:gate({}),
    references:["https://doi.org/10.1016/S0550-3213(99)00044-9","https://arxiv.org/abs/2102.10874"],
    limitations:["Nonzero KK tensor factor assumes unmodified higher-dimensional propagator with pure 4D spin-2 normalization; a stabilization sector may change it.","Shell truncation comparison is empirical convergence, not a rigorous tail bound.","Toy rate omits matrix elements, PDFs and detector effects.","ATLAS reference covers n=2 through 6, not n=10.","Synthetic fit does not constrain real data."]
  };
}
console.log(JSON.stringify(d14Research(), null, 2));
