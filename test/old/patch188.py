# TONIGHT item 14: the ground. Same colour as before (the orange comes from the light and the tint, and neither is touched), but it is ground now: hard-packed earth with dry cracks, stones with a lit side and a shadow, hoof-sized dents, pale dusty drifts and dark damp ones. Twice as fine as the old one, the same every time you load, and it tiles without a seam.
p='/home/claude/game/index.html';s=open(p).read()
a=s.index("tex('dirt',128,128,(x,w,h)=>{");b=s.index("tex('cloth',32,32",a)
old=s[a:b];assert old.count("tex(")==1 and len(old)<500,(len(old),old[:200])
new=r"""tex('dirt',256,256,(x,w,h)=>{/* packed earth. The same ground every time you load */
let sd=90417;const r=()=>{sd=sd+0x6D2B79F5|0;let t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296},Q=(a,b)=>a+r()*(b-a),
/* everything is drawn nine times, once on each neighbouring tile, so nothing is cut off at an edge */W9=f=>{for(const dx of[-w,0,w])for(const dy of[-h,0,h]){x.save();x.translate(dx,dy);f();x.restore()}},
el=(c,u,v,a,b,t)=>W9(()=>{x.fillStyle=c;x.beginPath();x.ellipse(u,v,a,b,t,0,7);x.fill()}),px=(c,u,v,a=1,b=1)=>W9(()=>{x.fillStyle=c;x.fillRect(u,v,a,b)}),DK='38,18,10',LT='250,236,210';
/* the dirt itself: lumps the size of a wagon bed, a boot, a fist and a thumbnail, one on top of the other, and grit over all of it. Low ground is darker and redder, high ground is pale and dusty */
{const im=x.createImageData(w,h),d=im.data,O=[[4,.11],[8,.1],[16,.085],[32,.075],[64,.06],[128,.05]].map(([n,a])=>({n,a,g:Float32Array.from({length:n*n},()=>r())})),sm=t=>t*t*(3-2*t);
for(let j=0;j<h;j++)for(let i=0;i<w;i++){let v=0;for(const{n,a,g}of O){const u=i/w*n,q=j/h*n,i0=floor(u),j0=floor(q),fu=sm(u-i0),fq=sm(q-j0),i1=(i0+1)%n,j1=(j0+1)%n,A=g[j0*n+i0],B=g[j0*n+i1],C=g[j1*n+i0],D=g[j1*n+i1];v+=a*2*(A+(B-A)*fu+(C-A)*fq+(A-B-C+D)*fu*fq-.5)}v+=(r()-.5)*.13;const k=(i+j*w)*4;d[k]=clamp(185*(1+v*.95),0,255);d[k+1]=clamp(170*(1+v*1.08),0,255);d[k+2]=clamp(152*(1+v*1.25),0,255);d[k+3]=255}x.putImageData(im,0,0)}
/* where the dust settles, and where it stays damp */
for(let i=0;i<10;i++)el(`rgba(${r()<.5?DK:LT},${Q(.05,.1)})`,Q(0,w),Q(0,h),Q(22,54),Q(10,26),Q(0,3.1));
/* dents a hoof or a heel left: a dark crescent with a pale lip on the far side */
for(let i=0;i<26;i++){const u=Q(0,w),v=Q(0,h),a=Q(3.5,6.5),t=Q(0,6.28);el(`rgba(${DK},${Q(.16,.3)})`,u,v,a,a*.62,t);el(`rgba(${LT},${Q(.1,.2)})`,u+sin(t+1.57)*a*.55,v-cos(t+1.57)*a*.55,a*.9,a*.3,t)}
/* dry cracks: they wander, they fork, and the lip that faces the light is pale */
for(let i=0;i<16;i++){let u=floor(Q(0,w)),v=floor(Q(0,h)),t=Q(0,6.28);const n=floor(Q(16,52)),al=Q(.4,.7);for(let j=0;j<n;j++){px(`rgba(${DK},${al*(1-.45*j/n)})`,u,v);px(`rgba(${LT},.2)`,u+1,v+1);if(j<n*.4&&r()<.3)px(`rgba(${DK},${al*.5})`,u,v+1);if(r()<.08){let a=u,b=v,q=t+(r()<.5?1:-1)*Q(.7,1.3);for(let e=0;e<floor(Q(3,9));e++){a=floor(a+Math.round(cos(q)*1.2));b=floor(b+Math.round(sin(q)*1.2));px(`rgba(${DK},${al*.6})`,a,b);q+=Q(-.4,.4)}}t+=Q(-.55,.55);u=floor(u+Math.round(cos(t)*1.2));v=floor(v+Math.round(sin(t)*1.2))}}
/* gravel: it gathers in drifts */
for(let i=0;i<34;i++){const u=Q(0,w),v=Q(0,h),s=Q(5,15);for(let j=0;j<floor(Q(8,26));j++){const a=floor(u+Q(-s,s)),b=floor(v+Q(-s,s)*.6);px('rgba(22,10,6,.4)',a+1,b+1);px(`rgba(${r()<.5?'226,208,182':'150,138,130'},${Q(.55,.95)})`,a,b)}}
/* stones. Small ones everywhere, a few the size of a fist. Lit from the upper left, and each one throws a little shadow */
for(let i=0;i<150;i++){const u=floor(Q(0,w)),v=floor(Q(0,h)),big=i<14,a=big?floor(Q(4,8)):floor(Q(2,4)),b=max(1,a-floor(Q(0,2))),g=r()<.3?'126,120,120':r()<.5?'152,126,102':'178,156,130';px(`rgba(16,7,4,${big?.5:.38})`,u+1,v+1,a,b);if(big)px('rgba(16,7,4,.25)',u+2,v+2,a,b);px(`rgb(${g})`,u,v,a,b);px('rgba(255,246,226,.42)',u,v,a,1);px('rgba(255,246,226,.26)',u,v,1,b);px('rgba(26,12,7,.38)',u,v+b-1,a,1);px('rgba(26,12,7,.2)',u+a-1,v,1,b);if(big){px(`rgba(${DK},.3)`,u+1+floor(r()*(a-2)),v+1+floor(r()*max(1,b-2)),1,1);px(`rgba(${LT},.12)`,u-2,v+b+1,a+4,2)}}
});
"""
s=s[:a]+new+s[b:]
# the photograph that used to be laid over it goes: the painted ground is the ground now
import re
m=re.search(r',"dirt":"data:image/jpeg;base64,[^"]+"',s);assert m and len(re.findall(r'"dirt":"data:image',s))==1;s=s[:m.start()]+s[m.end():]
open(p,'w').write(s);print('p188 ok',len(s))
