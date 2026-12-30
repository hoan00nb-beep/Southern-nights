import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- falling down. Knees go, then the rest, and it all lands at a different time
r("const bodyM0=p=>{","""const FALLS={
/* off his feet, sits down hard, and then flat on his back */
back:[{t:.3,h:.84,ln:-.2,a:[.12,-.12],k:[.15,.1],f:[0,.1],z:-.05,s:.04,hp:.22,R:[1.05,.7,.4],L:[.8,.9,.35]},{t:.3,h:.5,ln:.06,a:[1.2,.8],k:[1.55,1.3],f:[.2,.3],z:-.16,s:.08,hp:.3,R:[1.3,.5,.55],L:[1.1,.6,.5]},{t:.19,h:.105,ln:-.42,a:[1.92,1.66],k:[.78,.22],f:[-.1,-.1],z:-.42,s:.12,hp:.42,R:[1.5,.4,.7],L:[1.35,.5,.7],hit:1},{t:.3,h:.1,ln:-1.56,a:[1.84,1.6],k:[.62,.1],f:[-.1,-.15],z:-.5,s:.15,hp:.2,R:[.9,.35,1.0],L:[.8,.5,.85],hit:2},{t:.12,h:.1,ln:-1.5,a:[1.76,1.6],k:[.48,.08],f:[-.1,-.2],z:-.51,s:.16,hp:.3,R:[.3,.4,1.15],L:[.3,.8,.8]},{t:.42,h:.1,ln:-1.57,a:[1.66,1.58],k:[.24,.04],f:[-.15,-.25],z:-.52,s:.17,hp:-.04,R:[.02,.3,1.2],L:[.1,.95,.7]}],
/* down on his knees, he stays there a second, and then his face */
face:[{t:.34,h:.62,ln:.22,a:[.62,.4],k:[1.3,1.1],f:[.4,.4],z:.06,s:.05,hp:.3,R:[.3,.4,.2],L:[.25,.4,.2]},{t:.17,h:.455,ln:.02,a:[.06,-.04],k:[1.63,1.53],f:[1.15,1.2],z:.24,s:.07,hp:.42,R:[.2,.25,.2],L:[.15,.3,.22],hit:1},{t:.75,h:.45,ln:.2,a:[.0,-.08],k:[1.57,1.49],f:[1.15,1.2],z:.26,s:.07,hp:.5,R:[.02,.1,.1],L:[.02,.12,.1]},{t:.42,h:.24,ln:1.2,a:[-1.02,-1.08],k:[.56,.5],f:[1.15,1.2],z:.6,s:.09,hp:.1,R:[.35,.2,.35],L:[.2,.2,.3]},{t:.13,h:.095,ln:1.58,a:[-1.54,-1.55],k:[.05,.03],f:[1.2,1.25],z:.68,s:.11,hp:-.3,R:[.15,.05,.7],L:[.05,.05,.5],hit:2},{t:.13,h:.11,ln:1.53,a:[-1.53,-1.55],k:[.16,.05],f:[1.2,1.25],z:.69,s:.12,hp:-.22,R:[.1,.05,.85],L:[.05,.05,.55]},{t:.36,h:.095,ln:1.57,a:[-1.55,-1.56],k:[.03,.02],f:[1.2,1.3],z:.7,s:.13,hp:-.12,hy:1.05,R:[.0,.05,.95],L:[.0,.05,.6]}]},
flSet=(p,K)=>{p.fl={h:K.h,a:K.a,k:K.k,f:K.f,s:K.s};p.lean=K.ln;p.hp=K.hp;if(K.hy!=null)p.hy=K.hy;p.aR=[...K.R,0,0,0,.35,0];p.aL=[...K.L,0,0,0,.35,0]},
flEnd=(p,kind)=>flSet(p,FALLS[kind][FALLS[kind].length-1]);
/* o: H his size, k how slow, dx and dz how far he's carried, on(j,t) every frame, slam how loud */
async function fall(p,kind,o={}){const Q=FALLS[kind],H=o.H||p.h||1,ya=p.yaw,x0=p.x,z0=p.z,y0=p.y||0,me=run,T_=Q.reduce((a,q)=>a+q.t,0)*(o.k||1),mx=(a,b,t)=>a.map((v,i)=>lerp(v,b[i],t)),arm=v=>v?arm8(v):arm8([.2,.3,.1]);let V={h:o.h0??.86,ln:p.lean||0,a:o.a0||[0,0],k:o.k0||[.02,.02],f:[0,0],z:0,s:0,hp:p.hp||0,hy:p.hy||0,R:arm(p.aR||p.R).slice(0,3),L:arm(p.aL||p.L).slice(0,3)},T0=0;p.walk=0;mcOff(p);p.tip=0;
for(let j=0;j<Q.length;j++){const B=Q[j],a=V,hy1=B.hy??a.hy,d=B.t*(o.k||1),e=B.hit?t=>t*t:j===Q.length-1?t=>1-(1-t)**2:ease;await tween(d,t=>{const w=(T0+d*t)/T_,c=1-(1-w)**2,z=lerp(a.z,B.z,t);flSet(p,{h:lerp(a.h,B.h,t),ln:lerp(a.ln,B.ln,t),a:mx(a.a,B.a,t),k:mx(a.k,B.k,t),f:mx(a.f,B.f,t),s:lerp(a.s,B.s,t),hp:lerp(a.hp,B.hp,t),hy:lerp(a.hy,hy1,t),R:mx(a.R,o.R||B.R,t),L:mx(a.L,o.L||B.L,t)});p.y=y0*(1-w);p.x=x0+sin(ya)*z*H+(o.dx||0)*c;p.z=z0+cos(ya)*z*H+(o.dz||0)*c;if(o.on)o.on(j,t,w)},e);if(run!==me)return;T0+=d;V={...B,hy:hy1};if(B.hit===1){A_.n(.16,.7*(o.slam||1),320,80);A_.t(70,.16,.5*(o.slam||1),'sine',42);rumble(120,.6,.3)}if(B.hit===2){A_.s('fall',.75*(o.slam||1),R(1.05,1.25))||A_.n(.35,.9,260,60);rumble(240,1,.5);if(!calm){shake=.02;void tween(.14).then(()=>shake=0)}}}}
const bodyM0=p=>{""")
s=s.replace("A_.","A.")
r("hip=lerp(.86,sh_||.5,J.k)-w*(.014+.058*sn*sn)","hip=p.fl?p.fl.h:lerp(.86,sh_||.5,J.k)-w*(.014+.058*sn*sn)")
r("lim=p.lean>.3||p.gape>0||p.still||(p.tip||0)!==0;","lim=p.lean>.3||p.gape>0||p.still||(p.tip||0)!==0||!!p.fl;")
r("a=ik?I_[0]:lerp(wa,TH,k0)+lift*1.5,k=ik?-I_[1]:","fl=p.fl,fi=s<0?0:1,a=fl?fl.a[fi]:ik?I_[0]:lerp(wa,TH,k0)+lift*1.5,k=fl?-fl.k[fi]:ik?-I_[1]:")
r("ik=J.w>.004&&k0<.02&&!lift&&!p.flo&&!p.wolf","ik=J.w>.004&&k0<.02&&!lift&&!p.flo&&!p.wolf&&!p.fl")
r("RZ(-J.sx/.83*(1-k0)+(p.flo?s*.16:0))","RZ(-J.sx/.83*(1-k0)+(p.flo?s*.16:fl?s*fl.s:0))")
r("RX(ik?a+k+F_[2]:(a+k)*.7*(1-k0))","RX(fl?fl.f[fi]:ik?a+k+F_[2]:(a+k)*.7*(1-k0))")
# the wolf does it too
r("const A=mul(r,T(s*.082*w,hip-.03,0),RZ(s*.05),RX(-a)),K=mul(A,T(0,-A0,0),RX(kn)),M=mul(K,T(0,-B0,0),RX(a-kn-m));","const fl=p.fl,fi=s<0?0:1,A=mul(r,T(s*.082*w,hip-.03,0),RZ(s*(fl?fl.s+.05:.05)),RX(-(fl?fl.a[fi]:a))),K=mul(A,T(0,-A0,0),RX(fl?fl.k[fi]:kn)),M=mul(K,T(0,-B0,0),RX(fl?-.25+.2*fl.k[fi]:a-kn-m));")
r("const P=mul(M,T(0,-M0,0),RX(m-F[2]*.6));","const P=mul(M,T(0,-M0,0),RX(fl?fl.f[fi]:m-F[2]*.6));")
r("Object.assign(p,{x:q.x-sin(q.yaw)*1.5*ov,","if(q.fl){J.k=0;Object.assign(p,{x:q.x,z:q.z,y:0,tip:0,yaw:q.yaw,fl:q.fl,lean:q.lean,hp:q.hp||0,hy:q.hy||0,hr:q.hr||0,q});J.R=arm8(q.aR||q.R).slice();J.L=arm8(q.aL||q.L).slice()}else Object.assign(p,{fl:null,x:q.x-sin(q.yaw)*1.5*ov,")
# wherever somebody gets stood back up
s=re.sub(r"(?<=[,{])tip:0(?=[,}])","tip:0,fl:null",s)
s=s.replace("n.tip=0;","n.tip=0;n.fl=null;")
i=s.index("lb:null,tub:null");

def fn(name,a,b,n=1):
    global s
    i=s.index('async function '+name+'(');j=s.find('\nasync function ',i+10);j=len(s) if j<0 else j
    t=s[i:j];assert t.count(a)==n,(name,t.count(a),a[:90]);s=s[:i]+t.replace(a,b)+s[j:]
def cutb(name,a,b,new):
    """swap everything from a up to b"""
    global s
    i=s.index('async function '+name+'(');x=s.index(a,i);y=s.index(b,x);assert y-x<4000,(name,y-x);s=s[:x]+new+s[y:]
# ---- Mr. Sly: he staggers back, looks at the hole, and then goes over
cutb('slyEnd',"const px=p.x,pz=p.z,py=p.yaw;HB();","/* and he isn't who he was */","""const px=p.x,pz=p.z;HB();{const C={x:2.05,y:1.35,z:-.75};Object.assign(cam,{...C,...aim(C,[-.1,1.05,-2.2]),fov:F(56)})}
const chest=()=>{const a=rch(p,xf(bodyM(p).t,[-.03,.33,.235]),1,.95);p.aL=[a[0],a[1],a[2],a[3],.1,.5,.2,0]};p.snp=12;p.walk=.3;await tween(1.25,t=>{p.z=lerp(pz,pz-.4,t);p.x=lerp(px,-.1,t);p.ph-=dtNow*4.4;p.yaw=.16*sin(t*5)*(1-t*.5);p.lean=lerp(-.22,.2,ease(clamp(t*1.4)));p.hp=lerp(-.12,.5,ease(clamp(t*1.5-.2)));p.hr=.1*sin(t*6);p.aR=[lerp(1.1,.25,t),lerp(.35,.5,t),.12];if(t>.18)chest();if(t>.6&&p.hold){p.hold=null;A.s('wood2',.9)}p.bld=[.7+.4*t,.32,.13]});p.walk=0;
/* he looks up. He can't believe it either */
await tween(.75,t=>{chest();p.hp=lerp(.5,-.05,t);p.lean=lerp(.2,.02,t);p.hr=.06*sin(t*9)});await tween(.35,()=>chest());const la=p.aL.slice(0,3);await fall(p,'back',{L:la,slam:1.25,dx:-.1-p.x,dz:SLZ-(p.z-.52*p.h),on:j=>{if(j>=3&&p.hat){p.hat=null;S.pool=.05;A.s('dirt2',.5)}}});p.snp=null;S.pool=.15;await wait(1);
""")
fn('slyEnd',"{const C={x:.22,y:1.5,z:-1.2};await camTo(1.3,{...C,...aim(C,[.32,.15,-2.2]),fov:F(48)})}","{const C={x:.95,y:1.5,z:-2.6};await camTo(1.3,{...C,...aim(C,[-.12,.15,-3.3]),fov:F(50)})}")
fn('slyEnd',"p.lean=calm?0:.05*sin(tm*21)*(1-t);","p.lean=-1.57+(calm?0:.035*sin(tm*21)*(1-t));")
fn('slyEnd',"Object.assign(p,{dead:1,lean:0,hr:.25,hp:.12,hy:.2,aR:[.35,.5,.35],aL:[.25,.7,.4]});","Object.assign(p,{dead:1,lean:-1.57,hr:.2,hp:-.04,hy:.3});")
r("x:-.9,z:-2.2,y:.13,yaw:-PI/2,tip:-1.5,pose:'stand'","x:-.1,z:SLZ,y:0,yaw:0,tip:0,fl:null,pose:'stand'")
r("dead:1,lean:0,hp:.12,hr:.25,hy:.2,aR:[.35,.5,.35],aL:[.25,.7,.4],stare:0,look:null,bld:[1.2,.32,.13],smile:0,mo:0});","dead:1,hr:.2,hy:.3,stare:0,look:null,bld:[1.2,.32,.13],smile:0,mo:0});flEnd(kell,'back');kell.aL=[.62,1.9,.1,-.9,.1,.5,.2,0];")
r("function laidOut(){","const SLZ=-2.7;function laidOut(){")
r("[.02,-2.12,.36,.42]","[-.1,-3.3,.44,.5]")
r("draw(MS.hat,'cloth',mul(T(.8,.02,-1.62),RY(.8),RZ(.1)),SHAT)","draw(MS.hat,'cloth',mul(T(.5,.02,-4.1),RY(.8),RZ(.1)),SHAT)")
r("{x:.2,z:-2.2,y:.2,r:1.5,l:()=>'Look at the doctor'","{x:-.05,z:-3.1,y:.2,r:1.6,l:()=>'Look at the doctor'")
fn('slyEnd',"Object.assign(pl,{x:-.2,z:-1.35,yaw:PI-.35,pitch:-.62});Object.assign(cam,{x:-.2,z:-1.35,y:1.62,yaw:PI-.35,pitch:-.62,","Object.assign(pl,{x:.95,z:-1.75,yaw:-2.5,pitch:-.6});Object.assign(cam,{x:.95,z:-1.75,y:1.62,yaw:-2.5,pitch:-.6,")
# ---- the deputy: his hand lies across the wound, on the outside of him
fn('slyEnd',"const belly=()=>reach(D,xf(bodyM(D).t,[.03,.13,.2]));","D.snp=11;const belly=()=>HWND(D);")
r("const SLZ=-2.7;","/* flat across the belly, from the side */const HWND=D=>{const a=rch(D,xf(bodyM(D).t,[.0,.245,.235]),-1,1.05);return[a[0],a[1],a[2],a[3],.05,WNT,.12,0]},WNT=-.9;const SLZ=-2.7;")
# ---- people who burn, and people who get let go of
fn('hunted',"await tween(.75,t=>{n.tip=1.5*t;n.y=.12*t;n.lean=0;n.gape=.35*(1-t);char(.8+.2*t);S.fire.low=t;pop();mid(.62)()},t=>t*t);A.n(.35,.8,260,60);","await fall(n,'face',{k:.85,on:(j,t,w)=>{n.gape=.35*(1-w);char(.8+.2*w);S.fire.low=ease(clamp((w-.55)/.4));S.fire.x=n.x;S.fire.z=n.z-.5*S.fire.low;pop();mid(.62)()}});S.burnt=[n.x,n.z-.5];")
fn('nobAlone',"await tween(.75,t=>{n.tip=1.5*t;n.y=.12*t;n.lean=0;n.gape=.35*(1-t);char(.85+.15*t);S.fire.low=t;pop()},t=>t*t);A.n(.35,.8,260,60);","await fall(n,'face',{k:.85,on:(j,t,w)=>{n.gape=.35*(1-w);char(.85+.15*w);S.fire.low=ease(clamp((w-.55)/.4));S.fire.x=n.x;S.fire.z=n.z-.5*S.fire.low;pop()}});")
fn('nobSnap',"{const xx=n.x;await tween(.7,t=>{n.tip=-1.5*t;n.y=.12*t;n.x=xx-.1*t;n.lean=.12*(1-t)},t=>t*t)}A.n(.35,.9,260,60);rumble(180,1,.4);","{const hy=n.hy,hr=n.hr;await fall(n,'back',{k:.8,on:()=>{n.hy=hy;n.hr=hr}})}")
r("{const x0=u.x,zz=u.z,y0=u.yaw,r0=u.hr;await tween(.8,t=>{u.tip=1.5*t;u.y=.12*t;u.x=x0*(1-t);u.z=lerp(zz,2.35,t);u.yaw=y0*(1-t);u.hr=r0*(1-t);u.lean=.3*(1-t);u.hp=0;u.gape=.4*(1-t);utChar(.85+.15*t);S.fire.x=u.x;S.fire.z=u.z;S.fire.low=t;pop();const h=aim(cam,[0,.35,3]);cam.pitch+=(h.pitch-cam.pitch)*.1},t=>t*t)}A.n(.35,.8,260,60);rumble(200,1,.4);u.gape=u.mo=0;S.fire={...S.fire,x:0,z:2.4};","{const r0=u.hr;u.yaw=0;await fall(u,'face',{k:.9,slam:1.1,dx:-u.x,dz:UTZ-(u.z+.7*u.h),on:(j,t,w)=>{u.hr=r0*(1-w);u.gape=.4*(1-w);utChar(.85+.15*w);S.fire.low=ease(clamp((w-.55)/.4));S.fire.x=u.x;S.fire.z=u.z-.5*S.fire.low;pop();const h=aim(cam,[0,lerp(1.1,.35,w),3]);cam.pitch+=(h.pitch-cam.pitch)*.1}})}u.gape=u.mo=0;S.fire={...S.fire,x:0,z:UTZ-.5};")
r("Object.assign(UT,{x:0,y:.12,z:2.35,tip:1.5,lean:0,hp:0,aR:[.4,.6,.3],aL:[.4,.6,.3]});S.fire={x:0,z:2.4,","Object.assign(UT,{x:0,y:0,z:UTZ,tip:0});flEnd(UT,'face');S.fire={x:0,z:UTZ-.5,")
r("function morSet(){","const UTZ=3.1;function morSet(){")
# ---- the rougarou, cut in the yard
cutb('killed',"await tween(1.1,t=>{crouch(","await wait(.6);await fade(1,1);ROU=null;","""{const L0=q.lean??.6;await tween(1.2,t=>{const u=ease(clamp(t*2.2));crouch(lerp(.6,.12,u));q.hp=-.35*sin(t*PI);q.jaw=.35+.5*abs(sin(t*8))*(1-t);q.hr=calm?0:.12*sin(t*13);q.R=[lerp(.9,1.62,u),lerp(.55,2.15,u),lerp(.1,-.32,u)];q.L=[lerp(.9,1.55,u),lerp(.7,2.2,u),lerp(.1,-.3,u)];const a=aim(cam,q.head||[q.x,1.4,q.z]);cam.yaw+=angd(cam.yaw,a.yaw)*.12;cam.pitch+=(a.pitch-cam.pitch)*.14},t=>t)}q.y=0;await fall(q,'face',{H:1.16,k:1.1,on:(j,t,w)=>{q.jaw=.5*(1-w);const h=q.head||[q.x,.6,q.z],a=aim(cam,[h[0],h[1]-.15,h[2]]);cam.yaw+=angd(cam.yaw,a.yaw)*.12;cam.pitch+=(a.pitch-cam.pitch)*.12}});""")
# ---- and with his head off, he keeps running a second
cutb('oscAlone',"/* the rest of him doesn't know yet */","/* it stops where you can see it */","""/* the rest of him doesn't know yet. It runs right on past */
const bx=ROU.x,bz=ROU.z;let dn=0;void(async()=>{const c0=.4;await tween(.42,t=>{ROU.x=lerp(bx,px+.05,t);ROU.z=lerp(bz,13.72,ease(t));crouch(lerp(c0,.12,t));legs(dtNow);ROU.hr=0},t=>t);ROU.y=0;ROU.hr=0;await fall(ROU,'face',{H:1.16,k:1.05,dx:.35,slam:1.4,on:(j,t)=>{if(j===2)ROU.lean+=calm?0:.05*sin(tm*19);if(j>5)ROU.pl=clamp((ROU.pl||0)+dtNow*.6)}});dn=1;
/* it takes a while to get the news */
await tween(1.5,t=>{const e=(1-t)*(calm?.3:1);ROU.fl.k=[.05+.32*e*abs(sin(tm*15)),.03+.14*e*abs(sin(tm*11))];ROU.aR=[.0,.05+.3*e*abs(sin(tm*13)),.95,0,0,0,.35+.4*e*sin(tm*17),0];ROU.pl=clamp((ROU.pl||0)+dtNow*.5)},t=>t);dn=2})();
await tween(.7,t=>{S.rhd.x=lerp(H[0],11.35,t);S.rhd.z=lerp(H[2],15.55,t);S.rhd.y=lerp(H[1],.17,t)+1.0*sin(t*PI)*(1-t*.5);S.rhd.b=-t*7;p.aR=[lerp(1.5,.9,t),lerp(.12,.2,t),-.45,0,0,0,.95]},t=>t);A.n(.2,.6,240,50);
/* he watches it drop */
{const C={x:px+1.75,y:.55,z:16.35};shot(C.x,C.y,C.z,[px+.75,.72,13.8],52);const y0=p.yaw,y1=atan2(px+.9-p.x,13.72-p.z);void tween(1.3,t=>{p.yaw=y0+angd(y0,y1)*t;p.hp=.25*t;p.aR=[lerp(.9,.2,t),lerp(.2,.3,t),lerp(-.45,.08,t),0,0,0,.95]});let g=0;while(dn<2&&g++<400){const a=aim(cam,[ROU.x+.35,lerp(.75,.35,dn?1:clamp((ROU.lean||0)-.2)),ROU.z]);cam.yaw+=angd(cam.yaw,a.yaw)*.06;cam.pitch+=(a.pitch-cam.pitch)*.06;await tween(.03)}}
""")
fn('oscAlone',"p.aR=[.25,.3,.05,0,0,0,.95];p.rt=1;p.lean=0;shot(","p.hp=0;p.aR=[.25,.3,.05,0,0,0,.95];p.rt=1;p.lean=0;shot(")
r("if(p.wh)q.head=xf(p.wh,[0,-.04,.2])}","if(p.wh)q.head=xf(p.wh,[0,-.04,.2]);if(q.off&&q.pl>0&&p.wh){const k=ease(q.pl);draw(MS.ball,'white',mul(T(p.wh[12],.012,p.wh[14]),Sc(.42*k,.012,.34*k)),[.26,.015,.015],.05)}}")
# ---- the headstone. He cuts it a stroke at a time
cutb('quitting',"S.stn={x:20.95,y:0,z:15.55,a:-PI/2,t:-.06,k:0};","/* and put it where it goes */","""await carve(shot,F);if(run!==me)return;
""")
fn('quitting',"crouch(.2);ROU.R=[1.7,.2,.1];ROU.L=[1.7,.2,.1];Object.assign(S.stn,","ROU.fl=ROU.aR=ROU.aL=null;ROU.hp=ROU.hy=0;crouch(.3);S.chp=null;let hb=1;void tween(299,()=>{if(!hb||!ROU||!WB||!S.stn)return;Object.assign(WB,{x:ROU.x,y:0,z:ROU.z,tip:0,yaw:ROU.yaw,lean:ROU.lean,fl:null});const q=S.stn,a=clA(WB,1,[q.x-.075,q.y+.79,q.z+.17],[-.35,-.5,-.8],.95,.35),b=clA(WB,-1,[q.x-.075,q.y+.79,q.z-.17],[-.35,-.5,.8],.95,.35);ROU.L=a;ROU.R=b},t=>t);Object.assign(S.stn,")
fn('quitting',"shot(18.9,1.55,15.5,[22.0,.75,14.98],50);","shot(19.75,1.35,15.75,[22.4,.82,14.95],46);")
fn('quitting',"{const y0=ROU.yaw,y1=atan2(cam.x-ROU.x,cam.z-ROU.z);await tween(1,t=>{","{hb=0;tw=tw.filter(w=>w.d!==299);const y0=ROU.yaw,y1=atan2(cam.x-ROU.x,cam.z-ROU.z),R0=ROU.R,L0=ROU.L;await tween(1,t=>{ROU.R=arm8(R0).map((v,i)=>lerp(v,arm8([.45,.6,.15])[i],t));ROU.L=arm8(L0).map((v,i)=>lerp(v,arm8([.4,.6,.15])[i],t));")
fn('quitting',"Object.assign(ROU,{x:22.2,z:16.0});ROU.yaw=atan2(22.8-22.2,14.95-16.0);","Object.assign(ROU,{x:23.17,z:14.95});ROU.yaw=-PI/2;")
fn('quitting',"{x:22.4,y:1.5,z:15.3,t:0}","{x:22.82,y:.2,z:HZ0,t:0}")
fn('quitting',"await tween(.45,t=>Object.assign(S.stn,{x:lerp(22.4,22.82,t),y:1.5+.25*sin(t*PI),z:lerp(15.3,HZ0,t)}));await tween(.12,t=>S.stn.y=1.5*(1-t));","await tween(.5,t=>{S.stn.y=.2+.06*t;crouch(.3-.3*t)});await wait(.1);await tween(.13,t=>{S.stn.y=.26*(1-t);crouch(.6*t)},t=>t*t);")
fn('quitting',"S.stn.y=0;A.n(.5,1.2,240,40);","S.stn.y=0;A.hit('stoneset',1.2);")
r("if(S.stn){const q=S.stn,M=mul(T(q.x,q.y,q.z),RY(q.a),RX(q.t||0));draw(goM,'white',M,[.5,.47,.44]);if(q.k>0)draw(NMT,'gMa1',mul(M,T(0,.61,.069),Sc(1,min(1,q.k),1)),[.8,.78,.77],.02);if(q.k>1)draw(NMT,'gMa2',mul(M,T(0,.39,.069),Sc(1,min(1,q.k-1),1)),[.8,.78,.77],.02)}","""if(S.stn){const q=S.stn,M=mul(T(q.x,q.y,q.z),RY(q.a),RX(q.t||0));draw(goM,'white',M,[.5,.47,.44]);for(let r=0;r<2;r++){const n=floor(clamp(q.k-r)*28+.001);for(let i=0;i<n;i++)draw(NMS[i],r?'gMa2':'gMa1',mul(M,T(0,r?.39:.61,.069)),[.8,.78,.77],.02);/* the cut he's making right now */if(q.ct&&q.ct[0]===r){const[,x,y0,y1]=q.ct;draw(MS.cube,'white',mul(M,T(x,min(y0,y1),.0685),Sc(.016,max(.004,abs(y1-y0)),.004)),[.1,.09,.09])}}}
/* what comes off of it */if(S.chp){for(const c of S.chp){c.t+=dtNow;const u=c.t;if(u>c.l||u<0)continue;const y=c.y+c.vy*u-4.6*u*u;if(y<.02)continue;const s=c.hot&&u<.16;draw(MS.cube,'white',mul(T(c.x+c.vx*u,y,c.z+c.vz*u),RY(u*19+c.x*9),RX(u*23),Sc(c.s*(s?.6:1),c.s*(s?.6:.7),c.s*(s?2.4:1.2))),s?[1.5,1.05,.4]:[.47,.44,.41],s?1:.02)}S.chp=S.chp.filter(c=>c.t<c.l)}""")
r("function trueDraw(){","""/* the letters, in slices, so they turn up behind the claw */
const NMS=Array.from({length:28},(_,i)=>mk(g=>{const a=i/28,b=(i+1)/28,X=v=>-.28+.56*v,q=[[X(a),-.1,a,1],[X(b),-.1,b,1],[X(b),.1,b,0],[X(a),.1,a,0]];for(const j of[0,1,2,0,2,3]){const[x,y,u,v]=q[j];g.v.push(x,y,0,0,0,1,u,v,1,1,1)}}));
const vN=v=>{const l=hypot(...v)||1;return v.map(x=>x/l)};
/* where the first finger ends up, for a given arm, and an arm that puts it somewhere on purpose */
const clH=(p,s,a)=>mul(bodyM(p).t,T(s*SHW(p)*p.w,.5,0),RZ(s*a[2]),RX(-a[0]),T(0,-.3,0),RY(s*a[3]),RX(-a[1])),
clT=(p,s,a,cu)=>xf(mul(clH(p,s,a),T(0,-.28,0),RY(s*a[5]),RX(-.08),RZ(-s*(.05+a[4])),T(0,.02,0),RY(s<0?PI/2:-PI/2),Sc(s<0?.92:-.92,.92,.92),T(-.015,-.1,0),RZ(-.07),RX(-cu*.5),T(0,-.1,0),RX(-cu)),[0,-.14,0]),
clA=(p,s,tip,dir,o,cu,mx=1.15)=>{const d=vN(dir),L=.3*p.h;let W=tip.map((v,i)=>v-d[i]*L),a;for(let n=0;n<9;n++){a=rch(p,W,s,o);const E=clH(p,s,a),v=vN([0,1,2].map(i=>E[i*4]*d[0]+E[i*4+1]*d[1]+E[i*4+2]*d[2])),f=min(mx,acos(clamp(-v[1],-1,1)));a=[...a,f-.05,s*atan2(s*v[2],-s*v[0]),.1,0];const g=clT(p,s,a,cu);W=W.map((v,i)=>v+(tip[i]-g[i])*.7)}return a};
async function carve(shot,F){const me=run,X0=20.95,Z0=15.55,q=S.stn={x:X0,y:0,z:Z0,a:-PI/2,t:-.06,k:0,ct:null},LT=[7,6],RY0=[.61,.39];S.chp=[];S.prs=0;
/* down on his knees in front of it. One claw is the chisel and the other fist is the hammer */
Object.assign(ROU,{x:19.98,z:15.8,y:0,yaw:PI/2+.5,jaw:.1,hr:0,hy:-.05,hp:.1,lean:.42,cu:.06,cr:1.6,fl:{h:.45,a:[.12,-.1],k:[1.62,1.5],f:[1.15,1.2],s:.09}});ROU.R=[1.2,.6,0];ROU.L=[1.5,.4,.1];
const P=(lx,ly)=>[X0-.072-(ly-.4)*.06,ly,Z0+lx],D1=[.8,-.5,-.22];let tip=P(-.3,.72),hm=1,bk=0;/* 1 is up, 0 is on the back of his hand */
const arm=()=>{if(!WB||!ROU)return;const pg=clamp((tip[2]-Z0+.3)/.6);ROU.yaw=PI/2+.5-.3*pg;ROU.z=15.78+.14*pg;ROU.x=19.98-.45*bk;ROU.lean-=.4*bk;Object.assign(WB,{x:ROU.x,y:0,z:ROU.z,tip:0,yaw:ROU.yaw,lean:ROU.lean,fl:ROU.fl});const a=clA(WB,1,tip,D1,.55,ROU.cu);ROU.aL=a.map((v,i)=>lerp(v,[.3,.6,.12,0,0,0,.1,0][i],bk));const k=xf(mul(clH(WB,1,a),T(0,-.31,0)),[0,0,0]),e=hm,c=[k[0]-.05-.2*e,k[1]+.07+.34*e,k[2]+.05+.12*e];ROU.aR=[...rch(WB,c,-1,.75),0,-.5-.3*e,1,0].map((v,i)=>lerp(v,[.3,.6,.12,0,0,0,.1,0][i],bk))};
const chips=(w,n)=>{for(let i=0;i<n;i++)S.chp.push({x:w[0]-.01,y:w[1],z:w[2],vx:-R(.3,1.5),vy:R(-.1,1.5),vz:R(-.8,.8),t:-i*.006,l:R(.5,1),s:R(.006,.016),hot:i%4===0});for(let i=0;i<7;i++)S.chp.push({x:w[0]-.01,y:w[1]+R(-.02,.02),z:w[2]+R(-.03,.03),vx:-R(.03,.3),vy:R(-.2,.3),vz:R(-.2,.2),t:0,l:R(.4,.8),s:R(.003,.006)})};
let on=1;void tween(300,()=>{if(!on||!ROU)return;ROU.lean=.42+.02*sin(tm*1.6)+.07*S.prs;ROU.hp=.1+.06*S.prs;arm()},t=>t);
arm();shot(19.55,1.2,14.3,[20.62,.78,15.72],52);await wait(.5);
let n=0;for(let r=0;r<2;r++){const N=LT[r];for(let i=0;i<N;i++){if(run!==me)return;
/* halfway through, a look at his face */if(r===1&&i===0)shot(21.8,1.0,14.9,[20.4,1.1,15.85],44);if(r===1&&i===3)shot(19.85,.85,14.4,[20.72,.6,15.66],52);
const w=.56/N,x0=-.28+w*i;for(let k=0;k<2;k++){const a=[...tip],lx=x0+w*(.28+.46*k),y0=RY0[r]+.075,y1=RY0[r]-.075,A0=P(lx,k?y0-.03:y0),B0=P(lx+(k?.012:-.012),k?y1+.02:y1),h0=hm;
/* set the claw, and bring the other fist up */await tween(k?.1:.17,t=>{tip=[0,1,2].map(v=>lerp(a[v],A0[v],t)-(v===0?.035*sin(t*PI):0));hm=lerp(h0,k?.55:1,t);S.prs=0});
/* down it comes */{const u=hm;await tween(.055,t=>{hm=u*(1-t);S.prs=t},t=>t*t)}
A.hit('carve'+(1+(n%3)),1);A.n(.035,.5,2400,700);rumble(80,.8,.6);chips(tip,k?6:10);let c=0;await tween(k?.1:.14,t=>{tip=[0,1,2].map(v=>lerp(A0[v],B0[v],t));hm=.25*t;S.prs=1-t*.6;q.ct=[r,lx,y0,tip[1]];q.k=r+(i+(k+t)/2)/N;q.z=Z0+(calm?0:.004*sin(tm*90));if(floor(t*3)!==c){c=floor(t*3);chips(tip,4)}shake=calm?0:.006*(1-t)},t=>1-(1-t)*(1-t));shake=0;q.z=Z0;n++}}
q.k=r+1;q.ct=null;await wait(.1)}
S.prs=0;
/* he wipes it off with the back of his hand */
shot(19.55,.78,15.05,[20.9,.5,15.55],42);{const a=[...tip],b0=P(-.3,.58),b1=P(.36,.44);void tween(.4,t=>hm=lerp(.25,1.2,t));await tween(.3,t=>tip=[0,1,2].map(v=>lerp(a[v],b0[v],t)-(v===0?.06*sin(t*PI):0)));A.n(.4,.35,1800,500,'bandpass');await tween(.45,t=>{tip=[0,1,2].map(v=>lerp(b0[v],b1[v],t));for(let i=0;i<4;i++)S.chp.push({x:tip[0]-.02,y:tip[1]+R(-.13,.13),z:tip[2]+R(-.04,.04),vx:-R(.05,.4),vy:R(-.1,.2),vz:R(.2,.9),t:0,l:R(.5,.9),s:R(.004,.009)})});await tween(.6,t=>{bk=t;tip=b1.map((v,i)=>i?v:v-.15*t)})}
void camTo(1.5,{fov:F(33)});await wait(1.5);on=0;tw=tw.filter(w=>w.d!==300);ROU.cu=ROU.cr=null;S.prs=0;S.stn.ct=null}
function trueDraw(){""")
r("p.q.cu??.35","((s>0?p.q.cu:p.q.cr)??.35)")
r("if(s>0)p.handL=xf(H,[0,-.09,0]);","if(s>0){p.handL=xf(H,[0,-.09,0]);p.HL=H}")
# ---- he's got you by the ankle, and he doesn't let up
r("if(S.dg)dragDraw();","")
r("RZ(-s*(.05+wf-sin(q-1)*.18*sw)));","RZ(-s*(.05+wf-sin(q-1)*.18*sw))),H=s>0&&S.dg&&p===rider?gripH(H_):H_;")
r("H=mul(E,T(0,-.28,0),RY(s*WT)","H_=mul(E,T(0,-.28,0),RY(s*WT)")
r("{const C0=round(clamp(fc)*10),hb=","{const dg=s>0&&S.dg&&p===rider,C0=dg?GRC:round(clamp(fc)*10),hb=")
r("if(s>0){p.handL=xf(H,[0,-.09,0]);p.HL=H}","if(s>0){p.handL=xf(H,[0,-.09,0]);p.HL=H;if(S.dg&&p===rider)dragDraw()}")
i=s.index("function dragDraw(){");j=s.index("const u=sin(tm*5)*.02,z=",i)
s=s[:i]+'''/* his fingers go round the leg, and stay there. The leg goes where the hand goes */
const GRC=6,GRP=[-.072,-.092,0],kneeOf=w=>[lerp(cam.x+.6,w[0],.47),.62,lerp(cam.z,w[2],.5)+.05],
gripH=H=>{const w=[H[12],H[13],H[14]],l=hypot(H[4],H[5],H[6]),d=vN(sub([w[0],w[1]-.1,w[2]],kneeOf(w))),v=[-H[4]/l,-H[5]/l,-H[6]/l],q=v[0]*d[0]+v[1]*d[1]+v[2]*d[2],Y=vN(v.map((x,i)=>-(x-q*d[i]))),X=cross(Y,d);return[X[0]*l,X[1]*l,X[2]*l,0,Y[0]*l,Y[1]*l,Y[2]*l,0,d[0]*l,d[1]*l,d[2]*l,0,...w,1]};
function dragDraw(){const H=rider.HL,w=[H[12],H[13],H[14]],P=[.31,.27,.29],B=[.3,.18,.12],g=xf(H,GRP),k=kneeOf(w),d=vN(sub(g,k)),f=g.map((v,i)=>v+d[i]*.07);manLeg([cam.x+.55,.17,cam.z-.08],k,f,.1,P,B);
'''+s[j:]
# ---- the new sounds
import json
M=json.load(open('/home/claude/snd/sfxo.json'));r("out:[91.087,2.255]}","out:[91.087,2.255],"+','.join(f'{k}:[{v[0]},{v[1]}]' for k,v in M.items())+'}')
r("this.get('sfx2').then","this.get('sfx3').then");r("if(k!=='sfx2')this.b[k]=b","if(k!=='sfx3')this.b[k]=b")
open(p,'w').write(s)
print(s.count('tip:0,fl:null'),s.count('n.fl=null'))
