const random=Math.random,floor=Math.floor,min=Math.min,max=Math.max;
const LD={
 has:(d,f)=>d.filter(v=>v===f).length,
 ok:(b,o,T)=>b.n>=1&&b.n<=T&&(!o||b.n>o.n||b.n===o.n&&b.f>o.f),
 pr(k,m,q){if(k<=0)return 1;let s=0;for(let i=k;i<=m;i++){let c=1;for(let j=0;j<i;j++)c=c*(m-j)/(j+1);s+=c*q**i*(1-q)**(m-i)}return s},
 lie:(d,b)=>b.n-LD.has(d,b.f)>(LD.has(d,b.f)?1:0),
 /* what he does with what he's got. He can't see yours either */
 sly(d,yc,o){const T=d.length+yc,L=[],lo=o?o.n:1;for(let n=lo;n<=min(T,lo+1);n++)for(let f=1;f<=6;f++){const b={n,f};if(LD.ok(b,o,T)&&!(!o&&n>1&&LD.has(d,f)<n))L.push(b)}
  if(o){const need=o.n-LD.has(d,o.f),p=LD.pr(need,yc,.38);if(!L.length||p<.3||p<.5&&random()<.45)return null}
  const H=L.filter(b=>!LD.lie(d,b)),B=L.filter(b=>LD.lie(d,b)&&b.n<=(o?o.n+1:2)&&b.n-LD.has(d,b.f)<=max(1,min(2,yc)));
  if(B.length&&(!H.length||random()<.4)){if(o&&!H.length&&random()<.35)return null;B.sort((a,b)=>a.n-b.n||random()-.5);return B[floor(random()*min(2,B.length))]}
  if(!H.length)return o?null:L[0];H.sort((a,b)=>(a.n-LD.has(d,a.f))-(b.n-LD.has(d,b.f))||a.n-b.n);return H[floor(random()*min(2,H.length))]}
};
module.exports=LD;
if(require.main===module){
const roll=n=>Array.from({length:n},()=>1+floor(random()*6));
const you=(tell)=>(d,sc,o,lie)=>{const T=d.length+sc;const has=f=>LD.has(d,f);let L=[];const lo=o?o.n:1;for(let n=lo;n<=min(T,lo+1);n++)for(let f=1;f<=6;f++)if(LD.ok({n,f},o,T))L.push({n,f});L.sort((a,b)=>(a.n-has(a.f))-(b.n-has(b.f))||a.n-b.n);
 if(o){if(tell){if(lie&&has(o.f)<o.n)return null;if(!lie&&o.n-has(o.f)>=3)return null}else{const p=LD.pr(o.n-has(o.f),sc,.35);if(p<.4)return null}}
 return L[0]||null};
const naive=(d,sc,o)=>{if(o&&random()<.45)return null;const T=d.length+sc,L=[];const lo=o?o.n:1;for(let n=lo;n<=min(T,lo+1);n++)for(let f=1;f<=6;f++)if(LD.ok({n,f},o,T))L.push({n,f});return L.length?L[floor(random()*L.length)]:null};
for(const N of[3,4,5])for(const[nm,P]of[['tell',you(1)],['smart',you(0)],['naive',naive]]){let w=0,cl=0,R=0,B=0,lies=0,bids=0,calls=0;const G=20000;for(let g=0;g<G;g++){let a=N,b=N,turn=0;while(a&&b){R++;const Y=roll(a),D=roll(b);let o=null,who=turn,by,lie=0;while(1){const x=who?LD.sly(D,a,o):P(Y,b,o,lie);if(x===undefined)throw 1;if(!x){const c=LD.has([...Y,...D],o.f)>=o.n;/* caller wrong if true */const loser=c?who:1-who;if(who)calls++;if(loser)b--;else a--;turn=loser;break}if(!LD.ok(x,o,a+b))throw JSON.stringify([x,o,a,b]);o=x;B++;if(who){bids++;lie=LD.lie(D,x);lies+=lie}who=1-who}}if(a){w++;if(a===N)cl++}}
console.log(N,nm,'win',(w/G).toFixed(2),'clean',(cl/G).toFixed(2),'rounds',(R/G).toFixed(1),'bids/round',(B/R).toFixed(1),'liefrac',(lies/bids).toFixed(2),'slycalls/round',(calls/R).toFixed(2))}}
