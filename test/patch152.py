# v107 (Noah: one version): the Blender rougarou head, Nobody's face and hands, and the low-res judge with his animations go into the main game.
import sys,re
src=out='/home/claude/game/index.html'
s=open(src).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- the rougarou and Nobody (as before) ----------
MDLSRC=open('/home/claude/mdl/mdl.js').read()
a=s.index('function wolfHead(h0,q){');b=s.index('const RAWK=',a)
s=s[:a]+MDLSRC+"""/* his head is the one modelled in Blender now: the skull, a jaw that still drops when he howls or bites, and eyes that still burn */
function wolfHead(h0,q){const jaw=q.jaw||0,ey=q.out??1;draw(BMD.wh,'white',h0);draw(BMD.wj,'white',mul(h0,T(...BMD.piv),RX(-.3+jaw*.55)));draw(BMD.we,'white',h0,[1.1*ey,1.0*ey,.8*ey],ey)}
"""+s[b:]
rep("dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);","if(p.f===FC.raw)dr(BMD.nf,'white',hd,p.tn||ONE);else dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);")
rep("if(p.f.m.tn)dr(p.f.m.tt,'teeth',hd,[.97,.95,.92],.08);","if(p.f.m.tn&&p.f!==FC.raw)dr(p.f.m.tt,'teeth',hd,[.97,.95,.92],.08);")
rep("if(EYES&&!p.noeyes)for(const e of p.f.eyes){","if(EYES&&!p.noeyes&&p.f!==FC.raw)for(const e of p.f.eyes){")
rep("else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',","else if(p.rawh&&!p.hdk)dr(s>0?BMD.hl:BMD.hr,'white',mul(H,T(0,.03,0)));else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',")
rep("if(p.cw>.1&&p.rawh)dr(clawM(","if(0&&p.cw>.1&&p.rawh)dr(clawM(")
# ---------- the judge ----------
JWSRC=open('/home/claude/jw/jwdata.js').read()+open('/home/claude/jw/jwrt.js').read()
rep("const JSH=.262,SHW=","const JSH=.2672/JWD.c.w,SHW=")
i=s.index("const rfHead=face(");s=s[:i]+JWSRC+s[i:]
rep("iris:[.5,.56,.58],mo:0,stare:1,hold:'lantern'});","iris:[.5,.56,.58],mo:0,stare:1,hold:'lantern',h:JWM.c.h,w:JWM.c.w,hs:1.14,nk:JWM.c.nk,ribbon:0,fingers:0,skirt:0});")
# the bones he hangs on: higher shoulders, longer arms
rep("const{r,hip,t,hd}=bodyM(p),w=p.w,J=p.J,k0=J.k,","const{r,hip,t,hd}=bodyM(p),w=p.w,J=p.J,jw=JWM.on&&p===rider,k0=J.k,")
rep("lift(p,s,t,u1,e,o,tw,wf,wt):0),B=mcL(p,s,'B',mul(t,T(s*SHW(p)*w,(p.round?.475:.5)+J.sh*.035,0),RZ(s*o),RX(-u))),E=mcL(p,s,'E',mul(B,T(0,-.3,0),RY(s*tw),RX(-e))),","lift(p,s,TO_(p,t),u1,e,o,tw,wf,wt):0),R_=jw?JWM.arm2(s,u,e,o,tw,J.sh):0,B=mcL(p,s,'B',jw?mul(t,T(s*JWM.c.shx,JWM.c.shy+J.sh*.035,0),RZ(s*R_[2]),RX(-R_[0]),JWSC):mul(t,T(s*SHW(p)*w,(p.round?.475:.5)+J.sh*.035,0),RZ(s*o),RX(-u))),E=mcL(p,s,'E',jw?mul(B,T(0,-.3,0),RY(s*R_[3]),RX(-R_[1])):mul(B,T(0,-.3,0),RY(s*tw),RX(-e))),")
rep("if(q[1]>Y+r*p.h||q[1]<Y-.12||","if(q[1]>Y+r*HO_(p)||q[1]<Y-.12||")
rep("m=max(m,Y+r*p.h-q[1])}}if(m<.001)break;d+=m/(.46*p.h)}","m=max(m,Y+r*HO_(p)-q[1])}}if(m<.001)break;d+=m/(.46*HO_(p))}")
rep("{const t=bodyM(p).t,h=p.h,S0=","{const t=TO_(p,bodyM(p).t),h=HO_(p),S0=",2)
# what gets drawn
rep("legSkin(p,s,r,hip,t,A,K,dr);const ft=","if(!jw)legSkin(p,s,r,hip,t,A,K,dr);const ft=")
rep("dr(MS.shoe,'leath',mul(ft,Sc(s,1,1)),p.shoes||[.135,.1,.085]);dr(MS.hem,'cloth',mul(K,Sc(w,1,1)),p.mud||p.pants);","if(jw)JWM.leg(s,A,K,ft);else{dr(MS.shoe,'leath',mul(ft,Sc(s,1,1)),p.shoes||[.135,.1,.085]);dr(MS.hem,'cloth',mul(K,Sc(w,1,1)),p.mud||p.pants)}")
rep("else armSkin(p,s,t,B,E,dr);","else if(jw)JWM.arm(s,B,E);else armSkin(p,s,t,B,E,dr);")
rep("else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',","else if(jw&&!(pt>.5))JWM.hand(s,H,C0);else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',")
rep("p.grip=xf(H,[p.f===rfHead?.034:.027,-.07,0]);","p.grip=xf(H,jw?JWM.c.grip:[p.f===rfHead?.034:.027,-.07,0]);")
rep("dr(MS.lan,'white',L);dr(MS.bail,'white',L);dr(MS.flame,'white',L,[1,.86,.5],1);p.lp=xf(L,[0,-.15,0])}","if(jw){const Lj=mul(L,T(0,.155,0),Sc(1/1.15));JWM.lamp(Lj);p.lp=xf(Lj,[0,-.2,0])}else{dr(MS.lan,'white',L);dr(MS.bail,'white',L);dr(MS.flame,'white',L,[1,.86,.5],1);p.lp=xf(L,[0,-.15,0])}}")
rep("if(!p.wolf&&!p.dress&&!p.drape)dr(MS.seat,","if(!p.wolf&&!p.dress&&!p.drape&&!jw)dr(MS.seat,")
rep("if(p.bp&&p.bp.coat){const o=coatOf(p),C=o.C,L=1/C.k;dr(o.m,","if(jw)JWM.torso(t);else if(p.bp&&p.bp.coat){const o=coatOf(p),C=o.C,L=1/C.k;dr(o.m,")
rep("if(!(p.gape>.3)){if(p.round)dr(MS.neck,","if(!(p.gape>.3)&&!jw){if(p.round)dr(MS.neck,")
rep("if(p.f.mouth&&(p.gape!==p._g||p.smile!==p._s||p.mo!==p._m)){","if(!jw&&p.f.mouth&&(p.gape!==p._g||p.smile!==p._s||p.mo!==p._m)){")
rep("else dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);","else if(jw)JWM.head(p,hd);else dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);")
rep("dr(p.f.m.tt,'teeth',hd,[.97,.95,.92],.08);","jw||dr(p.f.m.tt,'teeth',hd,[.97,.95,.92],.08);")
rep("if(!p.noeyes&&!(p.f===FC.raw))for(const q of[-1,1])dr(MS.ball,","if(!jw&&!p.noeyes&&!(p.f===FC.raw))for(const q of[-1,1])dr(MS.ball,")
rep("for(const e of p.f.eyes){const E=xf(hd,e),k=p.h*p.hs;","for(const e of jw?[]:p.f.eyes){const E=xf(hd,e),k=p.h*p.hs;")
rep("if(p.hat)dr(MS[p.hat],'cloth',","if(p.hat&&!jw)dr(MS[p.hat],'cloth',")
rep("draw(MS.parson,'wool',mul(T(h.x,h.y,h.z),RY(h.yaw),RX(h.rx),Sc(1.02,.9,1.05)),rider.hatc||[.09,.085,.09],h.on?.1:0)}","JWM.on?JWM.hat(mul(T(h.x,h.y,h.z),RY(h.yaw),RX(h.rx)),h.on?.1:0):draw(MS.parson,'wool',mul(T(h.x,h.y,h.z),RY(h.yaw),RX(h.rx),Sc(1.02,.9,1.05)),rider.hatc||[.09,.085,.09],h.on?.1:0)}")
rep("function bleed(k){const f=rfHead;","function bleed(k){if(JWM.on)JWM.bleed(k);const f=rfHead;")
rep("else if(jw&&!(pt>.5))JWM.hand(s,H,C0);else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',p.rawh?mul(H,Sc(1.16,1.3,1.16)):p.fat?mul(H,Sc(1.12,.94,1.12)):p.hsz?mul(H,Sc(p.hsz)):H,","else if(jw&&!(pt>.5))JWM.hand(s,H,C0);else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',p.rawh?mul(H,Sc(1.16,1.3,1.16)):p.fat?mul(H,Sc(1.12,.94,1.12)):jw?mul(H,Sc(.82)):p.hsz?mul(H,Sc(p.hsz)):H,")
rep("p.gape=.85+.1*sin(tm*31);p.mo=1;p.smile=2.1;","p.gape=(JWM.on?1.4:.85)+.1*sin(tm*31);p.mo=1;p.smile=2.1;")
# the chuckle he was given in Blender: his jaw drops four times, each one smaller, and his head rocks back with it
rep("async function grab(thr){","const CHK=[[0,0],[5,1],[9,.25],[13,1],[17,.25],[21,.85],[25,.2],[29,.6],[36,0],[42,0]],CHX=[[0,0],[5,-.028],[9,0],[13,-.028],[17,0],[21,-.023],[25,0],[29,-.016],[34,0],[42,0]],CHY=[[0,.009],[5,.038],[9,.061],[13,.026],[17,-.026],[21,-.061],[25,-.044],[29,0],[34,.035],[42,0]];\nasync function chuckle(p){if(!JWM.on)return;const kf=(K,f)=>{let i=1;while(i<K.length-1&&K[i][0]<f)i++;const a=K[i-1],b=K[i];return lerp(a[1],b[1],ease(clamp((f-a[0])/(b[0]-a[0]))))},h0=p.hp,r0=p.hr;for(let i=0;i<4;i++){A.t(R(78,90)*(1-i*.03),.17,.34-.05*i,'sawtooth',50,(3+i*8)/24);A.n(.12,.22-.03*i,520,130,'bandpass',(3+i*8)/24)}await tween(42/24,t=>{const f=t*42;p.jo=kf(CHK,f)*.9;p.hp=h0+kf(CHX,f)*2.4;p.hr=r0+kf(CHY,f)*1.5},x=>x);p.jo=0;p.hp=h0;p.hr=r0}\nasync function grab(thr){")
rep("await q('Quit breathing?');await wait(.6);","await q('Quit breathing?');await chuckle(p);await wait(.4);")
rep("<h2>Props and textures</h2>","<h2>The judge</h2><p>The judge was modelled for this game in Blender. His proportions were measured from \u201cHitman_1936_SF_101\u201d by Grell, from Sketchfab. Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0). None of that model is in the game.</p> <h2>Props and textures</h2>")
#@@MORE
open(out,'w').write(s);print('p152 ok',len(s))
