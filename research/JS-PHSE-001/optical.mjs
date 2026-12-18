// JS-PHSE-019–021 / JS-PHSE-001 v0.3.0 research module
// JShackleford Photonic Hidden-State Engine; James Marcelle Shackelford / Trillion GDP Consulting.
// Inspired by DOI 10.1103/x43y-61c1; not a reproduction.
// Frozen-coordinate open single-particle chain, zero-temperature nondegenerate ground state.
// Length-gauge perturbation -F X, X in lattice sites, F in eV/site.
// Retarded susceptibility with phenomenological positive eta (eV):
// chi(E)=sum w*[1/(gap-E-i*eta)+1/(gap+E+i*eta)].
// E*Im(chi) is a loss proxy; E*Im(chi)/hbar a conductivity proxy only.
// No charge, lattice spacing, volume, dielectric background or film geometry included.
// Not physical absorption coefficient, bulk conductivity, transmittance or pump-probe response.
// Run node optical.mjs; import model, response, spectrum, selfTest for programmatic use.
const HBAR=0.6582119569;
function config(overrides={}){
 const p={n:8,J:0.12,g:0.04,q:0.02,eta:0.01,origin:0,...overrides};
 for(const [k,v] of Object.entries(p))if(!Number.isFinite(v))throw Error("Nonfinite "+k);
 if(!Number.isInteger(p.n)||p.n<2||p.n>48||p.eta<=0||p.J<=Math.abs(p.g*p.q)||Math.abs(p.origin)>1e4)throw Error("Invalid optical configuration or disconnected chain");
 return p;
}

function hamiltonian(p){
 const H=Array.from({length:p.n},()=>Array(p.n).fill(0));
 for(let i=0;i<p.n-1;i++)H[i][i+1]=H[i+1][i]=-(p.J+p.g*(i%2===0?1:-1)*p.q);
 return H;
}

function diagonalize(H){
 const n=H.length,A=H.map(r=>r.slice()),V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1:0));
 const scale=Math.max(...H.flat().map(Math.abs));
 const tol=Math.max(1e-15,scale*1e-13);let iter=0;
 for(;iter<100*n*n;iter++){
  let p=0,q=1,m=0;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j;}
  if(m<=tol)break;
  const b=A[p][q],tau=(A[q][q]-A[p][p])/(2*b),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
  A[p][p]-=t*b;A[q][q]+=t*b;A[p][q]=A[q][p]=0;
  for(let k=0;k<n;k++){
   if(k!==p&&k!==q){const u=A[k][p],v=A[k][q];A[k][p]=A[p][k]=c*u-s*v;A[k][q]=A[q][k]=s*u+c*v;}
   const u=V[k][p],v=V[k][q];V[k][p]=c*u-s*v;V[k][q]=s*u+c*v;
  }
 }
 if(iter===100*n*n)throw Error("Eigensolver did not converge");
 const order=Array.from({length:n},(_,i)=>i).sort((i,j)=>A[i][i]-A[j][j]);
 return {values:order.map(i=>A[i][i]),vectors:order.map(i=>V.map(r=>r[i]))};
}

function dot(a,b){return a.reduce((s,v,i)=>s+v*b[i],0);}

function model(overrides={}){
 const p=config(overrides),H=hamiltonian(p),{values,vectors}=diagonalize(H),ground=vectors[0],X=ground.map((_,i)=>i-(p.n-1)/2+p.origin),Xg=ground.map((v,i)=>v*X[i]);
 const transitions=values.slice(1).map((e,k)=>({gap_eV:e-values[0],strength_sites2:dot(vectors[k+1],Xg)**2}));
 if(transitions.some(t=>t.gap_eV<=1e-12))throw Error("Unresolved ground-state gap");
 const hx=H.map(r=>dot(r,Xg)),sumRule=dot(Xg,hx)-values[0]*dot(Xg,Xg);
 return {status:"SIMULATED_NOT_EXPERIMENTAL",parameters:p,H,values,vectors,transitions,sumRule};
}

function response(m,E){
 if(!Number.isFinite(E))throw Error("Invalid photon energy");
 const eta=m.parameters.eta;let re=0,im=0;
 for(const {gap_eV:d,strength_sites2:w} of m.transitions){
  const a=d-E,b=d+E,aa=a*a+eta*eta,bb=b*b+eta*eta;
  re+=w*(a/aa+b/bb);
  im+=w*eta*(4*d*E)/(aa*bb);
 }
 return {energy_eV:E,chiRe_sites2_per_eV:re,chiIm_sites2_per_eV:im,lossProxy_sites2:E*im,conductivityProxy_sites2_per_eV_fs:E*im/HBAR};
}

function spectrum(overrides={},start=0,stop=0.6,points=601){
 if(!Number.isInteger(points)||points<2||points>100001||!Number.isFinite(start)||!Number.isFinite(stop)||stop<=start||start<0)throw Error("Invalid spectral grid");
 const m=model(overrides);
 return {status:m.status,parameters:m.parameters,transitions:m.transitions,rows:Array.from({length:points},(_,i)=>response(m,start+(stop-start)*i/(points-1)))};
}

function selfTest(){
 const checks=[];function check(name,value,limit){if(!Number.isFinite(value)||value>limit)throw Error(name+": "+value+" > "+limit);checks.push({name,value,limit});}
 const m=model(),d=model({n:2,J:0.12,g:0,eta:0.01}),e=d.values[1]-d.values[0],r=response(d,e),w=0.25,eta=d.parameters.eta;
 check("dimer analytic gap",Math.abs(e-0.24),1e-14);
 check("dimer dipole strength",Math.abs(d.transitions[0].strength_sites2-w),1e-14);
 check("dimer resonant imaginary response",Math.abs(r.chiIm_sites2_per_eV-w*(1/eta-eta/(4*e*e+eta*eta))),1e-12);
 check("dimer static real response",Math.abs(response(d,0).chiRe_sites2_per_eV-2*w*e/(e*e+eta*eta)),1e-12);
 let res=0,orth=0;
 for(let i=0;i<m.values.length;i++){
  const u=m.vectors[i];res=Math.max(res,...m.H.map((row,j)=>Math.abs(dot(row,u)-m.values[i]*u[j])));
  for(let j=0;j<m.values.length;j++)orth=Math.max(orth,Math.abs(dot(u,m.vectors[j])-(i===j?1:0)));
 }
 check("eigenpair residual eV",res,1e-11);
 check("orthonormality residual",orth,1e-12);
 check("energy-weighted sum rule",Math.abs(m.sumRule-m.transitions.reduce((s,t)=>s+t.gap_eV*t.strength_sites2,0)),1e-11);
 const g=m.vectors[0],x=g.map((_,i)=>i-(g.length-1)/2),variance=dot(g,g.map((v,i)=>v*x[i]**2))-dot(g,g.map((v,i)=>v*x[i]))**2;
 check("dipole completeness",Math.abs(variance-m.transitions.reduce((s,t)=>s+t.strength_sites2,0)),1e-11);
 const shifted=model({origin:10});
 check("origin invariance",Math.max(...m.transitions.map((t,i)=>Math.abs(t.strength_sites2-shifted.transitions[i].strength_sites2))),1e-11);
 const a=response(m,0.15),b=response(m,-0.15);
 check("causal real parity",Math.abs(a.chiRe_sites2_per_eV-b.chiRe_sites2_per_eV),1e-12);
 check("causal imaginary parity",Math.abs(a.chiIm_sites2_per_eV+b.chiIm_sites2_per_eV),1e-12);
 check("zero frequency loss",Math.abs(response(m,0).lossProxy_sites2),0);
 const rows=spectrum().rows;
 check("passivity positive energies",Math.max(0,...rows.map(t=>-t.lossProxy_sites2)),0);
 check("positive static susceptibility",response(m,0).chiRe_sites2_per_eV>0?0:1,0);
 check("grid endpoint",Math.abs(rows.at(-1).energy_eV-0.6),1e-14);
 const strong=model({n:2,J:0.12,g:0.04,q:0.5});
 check("lattice-dependent dimer gap",Math.abs(strong.transitions[0].gap_eV-0.28),1e-14);
 for(const bad of [{n:1},{eta:0},{J:0},{q:Infinity}]){let ok=false;try{model(bad)}catch{ok=true}check("reject "+Object.keys(bad)[0],ok?0:1,0);}
 let badGrid=false;try{spectrum({},0,0,2)}catch{badGrid=true;}check("reject degenerate grid",badGrid?0:1,0);
 return {status:"PASS",checks,transitions:m.transitions,peak:rows.reduce((a,b)=>a.lossProxy_sites2>b.lossProxy_sites2?a:b)};
}
export {model,response,spectrum,selfTest};
if(typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href) console.log(JSON.stringify(selfTest(),null,2));
