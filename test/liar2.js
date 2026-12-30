const random=Math.random,floor=Math.floor,min=Math.min,max=Math.max;
const LD={has:(d,f)=>d.filter(v=>v===f).length,ok:(b,o,T)=>b.n>=1&&b.n<=T&&(!o||b.n>o.n||b.n===o.n&&b.f>o.f),
pr(k,m,q){if(k<=0)return 1;let s=0;for(let i=k;i<=m;i++){let c=1;for(let j=0;j<i;j++)c=c*(m-j)/(j+1);s+=c*q**i*(1-q)**(m-i)}return s},
sly(d,y,o,turn){const all=[...d,...y],yc=y.length,T=all.length,tr=[],fa=[],lo=o?o.n:1;for(let n=lo;n<=min(T,o?lo+1:2);n++)for(let f=1;f<=6;f++){const b={n,f};if(!LD.ok(b,o,T))continue;const h=LD.has(d,f);if(LD.has(all,f)>=n){if(h)tr.push(b)}else if(n-h<=3)fa.push(b)}
if(o){const p=LD.pr(o.n-LD.has(d,o.f),yc,.36);if(!tr.length&&!fa.length||p<.2||p<.42&&random()<.5)return null}
const lie=fa.length&&(!tr.length||random()<.3+.14*turn);const L=lie?fa:tr;if(!L.length)return o?null:fa[0];
/* a lie sits close to what he's really got */
L.sort((a,b)=>a.n-b.n||(LD.has(d,b.f)-LD.has(d,a.f))||random()-.5);return L[floor(random()*min(3,L.length))]}};
const roll=n=>Array.from({length:n},()=>1+floor(random()*6)),N=5;
const you=(tell,h=3)=>(d,sc,o,lie)=>{const T=d.length+sc,has=f=>LD.has(d,f);let L=[];const lo=o?o.n:1;for(let n=lo;n<=min(T,lo+1);n++)for(let f=1;f<=6;f++)if(LD.ok({n,f},o,T))L.push({n,f});L.sort((a,b)=>(a.n-has(a.f))-(b.n-has(b.f))||a.n-b.n);if(o){if(tell){if(lie)return null}else if(LD.pr(o.n-has(o.f),sc,.3)<.35)return null}return L[0]||null};
const naive=(d,sc,o)=>{if(o&&random()<.4)return null;const T=d.length+sc,L=[];const lo=o?o.n:1;for(let n=lo;n<=min(T,lo+1);n++)for(let f=1;f<=6;f++)if(LD.ok({n,f},o,T))L.push({n,f});return L[floor(random()*L.length)]};
for(const[nm,P]of[['tell',you(1)],['smart no tell',you(0)],['naive',naive]]){let w=0,cl=0,R=0,B=0,lies=0,bids=0;const G=20000;for(let g=0;g<G;g++){let a=0,b=0,turn=0;while(a<3&&b<3){R++;const Y=roll(N),D=roll(N);let o=null,who=turn,lie=0,k=0;while(1){const x=who?LD.sly(D,Y,o,k):P(Y,N,o,lie);if(!x){const c=LD.has([...Y,...D],o.f)>=o.n;const loser=c?who:1-who;if(loser)a++;else b++;turn=loser;break}if(!LD.ok(x,o,2*N))throw 1;o=x;B++;if(who){k++;bids++;lie=LD.has([...Y,...D],x.f)<x.n;lies+=lie}who=1-who}}if(a>2){w++;if(!b)cl++}}
console.log(nm,'win',(w/G).toFixed(2),'clean',(cl/G).toFixed(2),'rounds',(R/G).toFixed(1),'bids/round',(B/R).toFixed(1),'lies',(lies/bids).toFixed(2))}
