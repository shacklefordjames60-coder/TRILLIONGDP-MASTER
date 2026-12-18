// JS-PHSE-052/054/056, v0.7.1 — JShackleford / Trillion GDP Consulting.
// Exact BigInt enclosure of the TWO-SITE adiabatic bond potential on rational intervals only.
// J,g,K,q are integers scaled by S; return exact rational bounds, not full-chain certification.
// Hubbard: open two/four-site half-filled spinful chain with on-site repulsion, numerical Jacobi solver.
// SHA-256: bounded raw bytes, verified known vectors; equality is not source authentication.
// SIMULATED_NOT_EXPERIMENTAL.
function dimerInterval(J,g,K,lo,hi,S=1000000n){
 if([J,g,K,lo,hi,S].some(x=>typeof x!=="bigint")||J<=0n||g<0n||K<=0n||S<=0n||lo>hi)throw Error("invalid rational domain");
 const abs=x=>x<0n?-x:x,min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
 const q2min=lo<=0n&&hi>=0n?0n:min(lo*lo,hi*hi),q2max=max(lo*lo,hi*hi);
 const a=J*S+g*lo,b=J*S+g*hi,amin=a<=0n&&b>=0n?0n:min(abs(a),abs(b)),amax=max(abs(a),abs(b));
 return {lower:K*q2min-2n*S*amax,upper:K*q2max-2n*S*amin,denominator:2n*S*S*S};
}

function hubbardChain(n,J,U){
 if(![2,4].includes(n)||!Number.isFinite(J)||!Number.isFinite(U)||J<=0||U<0)throw Error("invalid chain");
 const count=x=>{let c=0;while(x){x&=x-1;c++;}return c;},masks=Array.from({length:1<<n},(_,i)=>i).filter(i=>count(i)===n/2),states=masks.flatMap(up=>masks.map(down=>up|(down<<n))),index=new Map(states.map((s,i)=>[s,i])),d=states.length,H=Array.from({length:d},()=>Array(d).fill(0));
 for(let i=0;i<d;i++){const s=states[i];H[i][i]=U*count((s&((1<<n)-1))&(s>>n));for(const shift of [0,n])for(let j=0;j<n-1;j++){const a=1<<(shift+j),b=a<<1;if(Boolean(s&a)!==Boolean(s&b))H[index.get(s^a^b)][i]-=J;}}
 const A=H.map(r=>r.slice()),V=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>i===j?1:0));let converged=false;
 for(let it=0;it<100*d*d;it++){let m=0,p=0,q=1;for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j;}if(m<1e-12){converged=true;break;}const b=A[p][q],tau=(A[q][q]-A[p][p])/(2*b),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;A[p][p]-=t*b;A[q][q]+=t*b;A[p][q]=A[q][p]=0;
 for(let k=0;k<d;k++){if(k!==p&&k!==q){const x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}const x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;}}
 if(!converged)throw Error("eigensolver failed");
 const ev=A.map((r,i)=>r[i]),k=ev.indexOf(Math.min(...ev)),E=ev[k],v=V.map(r=>r[k]),residual=Math.hypot(...H.map((r,i)=>r.reduce((s,x,j)=>s+x*v[j],0)-E*v[i]));
 return {status:"FINITE_HUBBARD_NUMERICAL",sites:n,dimension:d,energy_eV:E,residual,traceError:ev.reduce((a,b)=>a+b,0)-H.reduce((a,r,i)=>a+r[i],0),norm:v.reduce((a,b)=>a+b*b,0)};
}

function sha256(bytes){
 if(!(bytes instanceof Uint8Array)||bytes.length>1000000)throw Error("invalid bounded bytes");
 const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
 const h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19],p=new Uint8Array(Math.ceil((bytes.length+9)/64)*64),v=new DataView(p.buffer),w=new Uint32Array(64),rot=(x,n)=>(x>>>n)|(x<<(32-n));p.set(bytes);p[bytes.length]=128;v.setUint32(p.length-4,bytes.length*8);
 for(let off=0;off<p.length;off+=64){for(let i=0;i<16;i++)w[i]=v.getUint32(off+4*i);for(let i=16;i<64;i++){const a=w[i-15],b=w[i-2];w[i]=(w[i-16]+(rot(a,7)^rot(a,18)^(a>>>3))+w[i-7]+(rot(b,17)^rot(b,19)^(b>>>10)))>>>0;}let [a,b,c,d,e,f,g,j]=h;
 for(let i=0;i<64;i++){const t1=(j+(rot(e,6)^rot(e,11)^rot(e,25))+((e&f)^(~e&g))+K[i]+w[i])>>>0,t2=((rot(a,2)^rot(a,13)^rot(a,22))+((a&b)^(a&c)^(b&c)))>>>0;[a,b,c,d,e,f,g,j]=[(t1+t2)>>>0,a,b,c,(d+t1)>>>0,e,f,g];}for(const [i,x] of [a,b,c,d,e,f,g,j].entries())h[i]=(h[i]+x)>>>0;}
 return h.map(x=>x.toString(16).padStart(8,"0")).join("");
}

function ingest(bytes,expected,parse){
 if(typeof expected!=="string"||!/^[0-9a-f]{64}$/.test(expected)||typeof parse!=="function")throw Error("invalid digest or parser");
 const digest=sha256(bytes);if(digest!==expected)throw Error("digest mismatch");
 if(bytes.some(x=>x>127))throw Error("ASCII CSV only");
 let csv="";for(const b of bytes)csv+=String.fromCharCode(b);
 return {status:"HASH_MATCH_NOT_AUTHENTICATED",sha256:digest,rows:parse(csv),experimentalCertified:false};
}

function selfTest(parse){
 const checks=[];function c(name,ok){if(!ok)throw Error(name);checks.push(name);}
 const S=1000000n,J=120000n,g=40000n,K=80000n;
 for(const [a,b] of [[-1000000n,1000000n],[0n,1000000n],[-4000000n,-2000000n],[500000n,500000n]]){const r=dimerInterval(J,g,K,a,b,S);for(let i=0n;i<=10n;i++){const q=a+(b-a)*i/10n,x=J*S+g*q,E=K*q*q-2n*S*(x<0n?-x:x);c("exact enclosure "+a+":"+b+":"+i,E>=r.lower&&E<=r.upper);}if(a===b)c("point exact",r.lower===r.upper);}
 const free=hubbardChain(4,.12,0),int=hubbardChain(4,.12,.8),two=hubbardChain(2,.12,.8);
 c("4-site basis",int.dimension===36);c("free analytical chain",Math.abs(free.energy_eV+4*.12*(Math.cos(Math.PI/5)+Math.cos(2*Math.PI/5)))<1e-10);c("two-site benchmark",Math.abs(two.energy_eV-(.8-Math.hypot(.8,.48))/2)<1e-10);c("repulsion increases energy",int.energy_eV>free.energy_eV);c("eigenpair residual",int.residual<1e-10);c("trace",Math.abs(int.traceError)<1e-9);c("norm",Math.abs(int.norm-1)<1e-10);
 const ascii=s=>Uint8Array.from([...s].map(c=>c.charCodeAt(0)));
 c("SHA empty",sha256(ascii(""))==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");c("SHA abc",sha256(ascii("abc"))==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");c("SHA multiblock",sha256(ascii("abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq"))==="248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1");
 const bytes=ascii("energy_eV,response\n0,0\n1,2\n2,3\n"),digest=sha256(bytes),data=ingest(bytes,digest,parse);c("dataset parsed",data.rows.length===3);c("not authenticated",!data.experimentalCertified);let reject=false;try{ingest(bytes,"0".repeat(64),parse)}catch{reject=true}c("wrong hash rejected",reject);
 return {status:"PASS",checks,free,int,two,digest};
}
export {dimerInterval,hubbardChain,sha256,ingest,selfTest};
