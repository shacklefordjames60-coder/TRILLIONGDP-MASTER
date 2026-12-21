"use strict";
const f={ordinal:n=>n>=1&&n<=26?String.fromCharCode(64+n):null,ascii:n=>n>=65&&n<=90?String.fromCharCode(n):null,reverse:n=>n>=1&&n<=26?String.fromCharCode(91-n):null};
const anchors=new Set([1,9,26,13,5,8,20]), alphabet=Array.from({length:26},(_,i)=>i+1);
const results=Object.entries(f).map(([name,g])=>({name,anchors:[...anchors].filter(n=>g(n)===f.ordinal(n)).length,heldOut:alphabet.filter(n=>!anchors.has(n)&&g(n)===f.ordinal(n)).length}));
if(results[0].anchors!==7||results[0].heldOut!==19)throw Error("calibration");
console.log(JSON.stringify({results,unlabeledAlternatives:[f.ordinal,f.reverse].map(g=>[1,9,26].map(g)),unknownMeaning:"UNKNOWN"},null,2));
