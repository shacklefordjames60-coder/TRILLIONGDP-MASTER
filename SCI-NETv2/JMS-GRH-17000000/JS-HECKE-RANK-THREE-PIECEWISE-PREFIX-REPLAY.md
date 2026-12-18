# JShackleford CMIE: exact piecewise prefix replay

Implements the local relaxed-envelope calculation in [the scalar fiber prefix](JS-HECKE-RANK-THREE-SCALAR-FIBER-PREFIX.md). Fix u, y and predecessor correction, with x=x0+60Pj. Set E=ceil(n/P²−L0+u_prev/P) and C=floor(1+P²(L0−y)−history_lower). The rounded incoming term is max(0,E+x). Split once where it first becomes positive. On each side, all nine endpoint, crossing, and positivity candidate lines in the code below are affine in j. In particular the chosen integer slopes make every displayed division of a slope exact. The order, including ties, is constant on the integer cells cut at floor(r), floor(r)+1 for each real pairwise crossing r. That also fixes which interval is empty. Within a cell each positive arithmetic-series sum is a polynomial of degree at most two. For m consecutive integers its sum is m*f0 + binom(m,2)*Δf0 + binom(m,3)*Δ²f0, using at most its first three samples. A cell of length one or two needs only that many samples. There are at most 73 cells on each side, independently of the j interval length, for one residue class. This is a count of cells, not a runtime benchmark or a cost bound for all residue classes.

Replayed 5000 exact cases against direct double enumeration and 200 short-window large-integer fixtures against direct j enumeration using the previously verified one-fiber formula; 4158 checks had nonzero output. The latter use n=5^100 for arithmetic scale, with constructed C,E,K,u, not actual complete operator state. Copy the JS block to replay.

This removes x enumeration at fixed u and state per residue class. It does not compute a valid tighter binned cycle bound. The last full small-prime certificate is still 4310.57 against target 2. Next mode of attack: derive a phase-preserving upper bound aggregating the varying u and predecessor states before comparing to that certificate. No fresh Lean replay or independent RH proof.

```js
function replay(runTests=true) {
const fl=(a,b)=>{if(b<0n) return fl(-a,-b);let q=a/b;return a%b<0n?q-1n:q};
const ce=(a,b)=>-fl(-a,b), min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const sum=(c,s,l,r)=>{l=max(l,ce(1n-c,s));return l>r?0n:(r-l+1n)*(2n*c+s*(l+r))/2n};
function prefix(o, x0, j0, j1){
 const {P,n,K,u,C,E}=o,H=60n*P;
 // C = floor(1+P^2(L0-y)-history_lower); E = ceil(n/P²-L0+u_prev/P).
 let total=0n;
 for(const active of [0n,1n]){
   const t=fl(-E-x0,H)+1n;
   let lo=active?max(j0,t):j0, hi=active?j1:min(j1,t-1n);
   if(lo>hi)continue;
   const A=[n-x0-P*u+1n-active*(E+x0),-H*(1n+active)];
   const B=[C-2n*x0-2n*P*u-active*(E+x0),-H*(2n+active)];
   const T=[fl(A[0]-B[0],P),(A[1]-B[1])/P];
   const lines=[[0n,0n],[ce(x0+P*u-n,3n*P),H/(3n*P)],[K,0n],[fl(x0,P),H/P],[fl(u,2n),0n],T,[T[0]+1n,T[1]],[ce(1n-A[0],4n*P),-A[1]/(4n*P)],[ce(1n-B[0],5n*P),-B[1]/(5n*P)]];
   const cuts=new Set([lo,hi+1n]);
   for(let i=0;i<lines.length;i++)for(let k=0;k<i;k++){
     let d=lines[i][1]-lines[k][1]; if(!d)continue;
     let root=fl(lines[k][0]-lines[i][0],d);
     for(const c of [root,root+1n])if(c>lo&&c<=hi)cuts.add(c);
   }
   const js=[...cuts].sort((a,b)=>a<b?-1:a>b?1:0);
   const v=(i,j)=>lines[i][0]+lines[i][1]*j;
   const f=j=>{const L=max(v(0,j),v(1,j)),U=min(v(2,j),min(v(3,j),v(4,j)));return sum(B[0]+B[1]*j,5n*P,L,min(U,v(5,j)))+sum(A[0]+A[1]*j,4n*P,max(L,v(6,j)),U)};
   for(let i=0;i+1<js.length;i++){
      let j=js[i], m=js[i+1]-j, f0=f(j);
      let d1=m>=2n?f(j+1n)-f0:0n,d2=m>=3n?f(j+2n)-f0-2n*d1:0n;
      total+=m*f0+m*(m-1n)/2n*d1+m*(m-1n)*(m-2n)/6n*d2;
   }
 }
 return total;
}
function direct(o,x0,j0,j1,enumerateA){
 const {P,n,K,u,C,E}=o;
 let v=0n;
 for(let j=j0;j<=j1;j++){
  const x=x0+60n*P*j,I=max(0n,E+x), A=n-x-P*u+1n-I,B=C-2n*x-2n*P*u-I;
  const L=max(0n,ce(x+P*u-n,3n*P)),U=min(K,min(fl(x,P),fl(u,2n)));
  if(enumerateA)for(let a=L;a<=U;a++) v+=max(0n,min(A+4n*P*a,B+5n*P*a));
  else {const T=fl(A-B,P);v+=sum(B,5n*P,L,min(U,T))+sum(A,4n*P,max(L,T+1n),U);}
 }
 return v
}
if(!runTests)return {prefix,direct};
let seed=33811;const rd=m=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return BigInt(seed%m)};
let small=0,large=0,nz=0;
for(let i=0;i<5000;i++){
 const P=[2n,3n,5n,7n,11n][Number(rd(5))], o={P,n:rd(20000),K:rd(85),u:rd(170),C:rd(35000)-3000n,E:rd(16000)-13000n},x0=rd(Number(60n*P)),lo=rd(10)-5n,hi=lo+rd(55);
 let a=prefix(o,x0,lo,hi),b=direct(o,x0,lo,hi,true);
 if(a!==b)throw Error(`small mismatch ${i}`);small++; if(a)nz++;
}
for(let i=0;i<200;i++){
 const n=5n**100n,P=5n,o={P,n,K:n/7n,u:n/17n,C:n*2n+rd(1000),E:-n/2n+rd(1500)-750n},x0=rd(300),lo=n/600n-3n,hi=lo+rd(11);
 let a=prefix(o,x0,lo,hi),b=direct(o,x0,lo,hi,false);
 if(a!==b)throw Error(`large mismatch ${i}`);large++;if(a)nz++;
}
return {small,large,nonzero:nz};
}
console.log(replay());
```
