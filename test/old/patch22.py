p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("let faceN=0;","/* nobody has eyes for now. Set to 1 to give them back */\nconst EYES=0;\nlet faceN=0;")
i=s.index("function face(o){");j=s.index("spk(x,w,h,2600,.16);x.fillStyle='#fff';x.fillRect(0,0,12,8)});",i)
s=s[:i]+r"""function face(o){const name='face'+faceN++,Q=(a,b)=>[256+atan2(a,sqrt(max(.001,1-a*a-b*b)))/(2*PI)*512,acos(clamp(b,-1,1))/PI*256];
o.cv=tex(name,512,256,(x,w,h)=>{fill(x,o.skin,w,h);for(let i=0;i<150;i++){x.fillStyle=`rgba(${random()<.6?'60,24,16':'255,242,220'},${R(.02,.07)})`;x.beginPath();x.ellipse(R(0,w),R(30,h),R(4,18),R(2,6),R(-.5,.5),0,7);x.fill()}
if(o.blank){spk(x,w,h,1400,.12);return}
/* a face is a handful of strokes. Each one is gone over twice, like somebody drew it from memory */
const dk=parseInt(o.skin.slice(1,3),16)<150?'14,5,4':'38,18,14',G=o.gaunt,O=o.old??1,dr=o.mouth?-.42:0;
const ln=(pts,l=2.4,a=.8)=>{for(let k=0;k<2;k++){const P=pts.map(p=>Q(p[0]+R(-.012,.012),p[1]+R(-.012,.012)));x.strokeStyle=`rgba(${dk},${a*(k?.55:1)})`;x.lineWidth=l*(k?.6:1);x.lineCap=x.lineJoin='round';x.beginPath();x.moveTo(...P[0]);for(let i=1;i<P.length-1;i++)x.quadraticCurveTo(...P[i],(P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2);x.lineTo(...P[P.length-1]);x.stroke()}};
const soft=(a,b,r,al,sy=1)=>{const[X,Y]=Q(a,b);x.save();x.translate(X,Y);x.scale(1,sy);const g=x.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,`rgba(${dk},${al})`);g.addColorStop(1,`rgba(${dk},0)`);x.fillStyle=g;x.fillRect(-r,-r,2*r,2*r);x.restore()};
/* no eyes: only the shade under the brow */
for(const s of[-1,1])soft(s*.36,.16,30,.16+.12*G,.62);soft(0,-.2,9,.22,.5);
const b=o.brow||0;for(const s of[-1,1]){ln([[s*.12,.27-b*.055],[s*.3,.335],[s*.6,.25+b*.045]],o.mouth?2.2:2.8,.85);
if(G>.35)ln([[s*.7,.0],[s*.6,-.2],[s*.52,-.42]],1.8,.25+.35*min(1.2,G));
if(O>1)ln([[s*.17,-.15],[s*.27,-.27],[s*.31,-.4]],1.7,.5);if(O>4)ln([[s*.22,.04],[s*.36,-.01],[s*.5,.05]],1.4,.4)}
/* nose: down one side and under */
const q=o.side||(faceN%2?1:-1);ln([[q*.07,.2],[q*.075,.02],[q*.13,-.14],[q*.05,-.19],[-q*.06,-.175]],2.3,.78);
for(let i=0;i<min(4,O);i++)ln([[-.34+i*.04,.5+i*.085],[0,.53+i*.085],[.34-i*.03,.495+i*.085]],1.4,.34);
const hb=(n,f)=>{for(let i=0;i<n;i++)f(i/(n-1))},hs=(X,Y,dx,dy,l=1.6)=>{x.lineWidth=l;x.lineCap='round';x.beginPath();x.moveTo(X,Y);x.lineTo(X+dx,Y+dy);x.stroke()};
if(o.beard)for(let i=0;i<520;i++){const a=R(-.95,.95),c=R(-.95,-.24);if(c>-.32+abs(a)*.3||(abs(a)<.2&&abs(c+.45)<.05))continue;x.strokeStyle=random()<.7?o.hairc:'rgba(0,0,0,.5)';hs(...Q(a*sqrt(1-c*c),c),R(-2,2),R(6,14))}
if(o.stub)for(let i=0;i<120;i++){const a=R(-.85,.85),c=R(-.95,-.34);x.strokeStyle=`rgba(${dk},.4)`;hs(...Q(a*sqrt(1-c*c),c),R(-1,1),R(2,4),1)}
if(!o.mouth){const c=o.frown||0;ln([[-.25,-.45-c*.07],[-.08,-.465],[.09,-.455],[.26,-.45-c*.07]],2.8,.9);if(O>0)ln([[-.09,-.58],[.02,-.6],[.1,-.575]],1.6,.4);if(o.stash)for(let i=0;i<110;i++){const a=R(-.32,.32);x.strokeStyle=random()<.75?o.hairc:'rgba(0,0,0,.5)';const A0=Q(a,-.3-abs(a)*.25),B0=Q(a*1.15,-.42-abs(a)*.35);hs(...A0,B0[0]-A0[0],B0[1]-A0[1])}}
if(o.hairc&&!o.bald){x.fillStyle=o.hairc;for(const[a,c]of o.mouth?[[0,152],[360,152]]:[[0,164],[348,164]])x.fillRect(a,0,c,o.longh?226:o.mouth?146:158);
for(let i=0;i<1900;i++){const X=R(0,w),a=abs(X-256)/256,lim=o.mouth&&a<.3?14:a<.26?52:a<.36?80:o.longh?230:o.mouth?148:165,Y=R(0,lim);x.strokeStyle=random()<.75?o.hairc:'rgba(0,0,0,.5)';x.lineWidth=2;x.beginPath();x.moveTo(X,Y);x.lineTo(X+R(-3,3),min(lim+6,Y+14));x.stroke()}}
"""+s[j:]
r("spk(x,w,h,2600,.16);x.fillStyle='#fff'","spk(x,w,h,1500,.1);x.fillStyle='#fff'")
# a shut mouth is one thin line, and only opens up dark when it opens
r("k=q>.02?[lerp(.42,.05,min(1,q*1.6))","op=clamp((g.mo??1)*1.6+g.gape*4),q=lerp(clamp((q1-.62)/.3),q1,op),k=q>.02?[lerp(.42,.05,min(1,q*1.6))")
r("q=p[3],op=","q1=p[3],op=")
# eyes off
r("if(!p.noeyes)for(const e of p.f.eyes){const E=xf(hd,e)","if(EYES&&!p.noeyes)for(const e of p.f.eyes){const E=xf(hd,e)")
r("for(const s of[-1,1]){const e=xf(h,[s*.07,.047,.137]);","if(EYES)for(const s of[-1,1]){const e=xf(h,[s*.07,.047,.137]);")
open(p,'w').write(s)
