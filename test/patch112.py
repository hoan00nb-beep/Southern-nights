p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# ---- the judge's lantern. lmp: 1 you've got it, 2 you burned the undertaker with it, 3 you gave it back to her
r("const fresh=()=>({money:20,","const fresh=()=>({lmp:0,lh:0,money:20,")
r("const snap=()=>({money:S.money,","const snap=()=>({lmp:S.lmp,money:S.money,")
r("const LANT=a=>S.conf||S.nol?","const LANT=a=>S.conf||S.nol||S.lmp?")
r("...(S.conf?[[.9,1.9,-.6,3.2,.75,.42,.32]]:[]));","...(S.conf||rider.hold!=='lantern'?[[.9,1.9,-.6,3.2,.75,.42,.32]]:[]));")
# it only turns up once Nobody's whole story is done, and only if you haven't been under the undertaker's yet
r("const KEYP=50;\n","const KEYP=50,lanSale=()=>S.sv>1&&S.el<2&&!S.lmp&&S.od&&!S.fin;\n")
r("SH=S.key&&!(S.bk&&!S.badge)?[]:","SH=S.key&&!(S.bk&&!S.badge)&&!lanSale()?[]:")
r("'He stopped paying. Then he stopped coming out.','key');\n","""'He stopped paying. Then he stopped coming out.','key');
if(lanSale()){const a0=p.aR;p.hold=null;p.aR=null;await sell('lan','The lantern off his table. It smells like the swamp.','She hung it on her dock every night. She won\\'t be needing it.','lmp');if(!S.lmp){p.hold='lantern';p.aR=a0}}
""")
r("gl.clear(gl.DEPTH_BUFFER_BIT);if(S.show==='page')","gl.clear(gl.DEPTH_BUFFER_BIT);if(S.show==='lan'){const m=mul(T(...P),RY(cam.yaw+PI+sin(tm*.9)*.3),RX(-cam.pitch*.6),T(0,.07,0),Sc(.92));draw(MS.lan,'white',m,ONE,.42);draw(MS.bail,'white',m,ONE,.42);draw(MS.flame,'white',m,[1,.86,.5],1);return}if(S.show==='page')")
# held up in front of you
r("/* the judge's real name. One place to change it */","""/* the lantern, in your own hand */
const lanM=()=>{const c=cam,tall=innerHeight>innerWidth,b=calm?0:.008*sin(tm*1.7),k=S.lh||0;return mul(T(c.x,c.y,c.z),RY(c.yaw),RX(-c.pitch),T(tall?-.17:-.34,.07+b-.6*(1-min(1,k*1.6)),.82),RY(-.25),RZ(calm?0:.05*sin(tm*2.1)))};
function lanDraw(){if(!(S.lh>0)||S.show)return;const M=lanM(),H=mul(M,T(0,.02,0),RY(.85),RX(-PI/2-.6));draw(handM(-1,0,9,0),'white',H,[.76,.57,.43]);draw(MS.tube,'cloth',mul(H,T(0,.99,0),Sc(.1,.95,.1)),[.34,.23,.17]);const L=mul(M,T(0,-.17,.075),Sc(.95));draw(MS.lan,'white',L);draw(MS.bail,'white',L);draw(MS.flame,'white',L,[1,.86,.5],1)}
const lanLi=()=>{const f=[sin(cam.yaw),cos(cam.yaw)],k=S.lh*(calm?1:.92+.08*sin(tm*13)*sin(tm*5.3));return[cam.x+f[0]*.55-f[1]*.2,cam.y-.05,cam.z+f[1]*.55+f[0]*.2,13,3.3*k,2.3*k,1.12*k]};
/* the judge's real name. One place to change it */""")
r("if(S.tub)li[min(5,li.length)]=","if(S.lh>0)li[min(5,li.length)]=lanLi();if(S.hugL)li[min(5,li.length)]=S.hugL;if(S.tub)li[min(5,li.length)]=")
r("rr=lerp(q*(1+w*1.7),","rr=lerp(q*(1+w*(F.sp??1.7)),")
# ---- under the undertaker's, with a light
r("f:()=>S.el===1?go('mor',0,5.35,PI,'I can\\'t see my own hands. I\\'ve got twelve matches.')","f:()=>S.el===1?go('mor',0,5.35,PI,S.lmp===1||S.lmp===2?'':'I can\\'t see my own hands. I\\'ve got twelve matches.')")
r("aR:null,aL:null,look:null,stare:0})}\nconst morPan=","""aR:null,aL:null,look:null,stare:0,tip:0,hr:0});utChar(0);MO.dead=0;S.fire=S.lan=null;S.lh=0;
if(S.lmp===2){utChar(1);MO.dead=1;Object.assign(UT,{x:0,y:.12,z:2.35,tip:1.5,lean:0,hp:0,aR:[.4,.6,.3],aL:[.4,.6,.3]});S.fire={x:0,z:2.4,t:tm-9,k:.95,low:1,sp:.35}}}
/* how burned he is */
function utChar(t){const u=UT,K=u.K0=u.K0||{coat:u.coat,slv:u.slv,pants:u.pants,shirt:u.shirt,glove:u.glove,garter:u.garter,sk:u.sk,hdk:u.hdk,acc:u.acc},f=v=>v.map(q=>q*(1-.93*t));for(const k in K)u[k]=k==='acc'?K.acc.map(([n,c])=>[n,f(c)]):f(K[k]);u.tn=t?[1-.88*t,1-.92*t,1-.93*t]:null}
/* you brought your own light. He's never had to look at one before */
async function lampKill(){const me=run,u=UT;cut(1);S.quiet=1;MO.grab=1;MO.pul=0;Object.assign(u,{J:null,x:0,z:-1.7,yaw:PI,hy:0,walk:0,gape:0,mo:0,aR:null,aL:null});Object.assign(pl,{x:0,z:5.35,yaw:PI,pitch:0});await camTo(.3,{x:0,z:5.35,y:1.62,yaw:PI,pitch:-.03,fov:58});
await wait(.7);breath(.5,0,0);await wait(1.2);breath(.6,0,1);await wait(1.1);A.s('chain',.5,1.2);A.n(.5,.25,4200,1500,'highpass',.12);await tween(.8,t=>S.lh=max(.02,t));await wait(1.1);
/* he had his back to you */
A.t(1180,1.8,.035,'sine',1240);await tween(1.0,t=>{u.yaw=PI*(1-t);cam.fov=lerp(58,48,t)});await wait(.45);
A.scream();A.s('sting',.8);rumble(500,1,.5);u.walk=1;u.aR=[1.5,.35,-.05,0,0,0,.15];u.aL=[1.45,.45,-.05,0,0,0,.15];let st=0;const go1=(a,b,d,g=()=>{})=>tween(d,t=>{u.z=lerp(a,b,t);u.gape=.35+.12*sin(tm*20);u.mo=1;if((st-=dtNow)<0){st=.17;A.step(.5)}shake=calm?0:.006+.012*t;const h=aim(cam,headPos(u));cam.pitch+=(h.pitch-cam.pitch)*.2;g(t)},t=>t);
await go1(-1.7,1.2,.72,t=>cam.fov=lerp(48,60,t));
/* and you throw it */
const M=lanM(),g=[M[12],M[13]-.15,M[14]];S.lh=0;A.n(.25,.4,1500,300,'bandpass');await go1(1.2,2.2,.2,t=>{S.lan=[lerp(g[0],u.x,t),lerp(g[1],1.2,t)+.1*sin(t*PI),lerp(g[2],u.z+.2,t),t*9]});if(run!==me)return;
S.lan=null;A.s('glass',1.3)||A.n(.2,.9,5000,2000,'highpass');A.n(1.3,1,900,90);rumble(700,1,.6);u.walk=0;S.fire={x:u.x,z:u.z,t:tm,k:0,sp:.35};tween(.3,t=>S.fire.k=1.55*t);A.wail();A.drone(.3,.4);let cr=0;const z0=u.z,pop=()=>{if((cr-=dtNow)<0){cr=R(.03,.13);A.n(.03,R(.1,.4),R(1200,4000),600,'bandpass')}},wild=(t,e)=>{u.x=calm?0:sin(tm*6.5)*.2*t;u.z=z0+.35*sin(min(1,t*1.3)*PI)-.05*t;u.yaw=(calm?.2:.75)*sin(tm*4.4)*t;u.aR=[1.7+sin(tm*17)*.8,.5+.4*sin(tm*23),.4];u.aL=[1.7+sin(tm*15+2)*.8,.5+.4*sin(tm*19),.4];u.gape=.4+.2*sin(tm*21);u.hr=sin(tm*13)*.3;utChar(e);S.fire.x=u.x;S.fire.z=u.z+.2;pop();shake=calm?0:.01*(1-t);const h=aim(cam,headPos(u));cam.yaw+=angd(cam.yaw,h.yaw)*.12;cam.pitch+=(h.pitch-cam.pitch)*.15;if(random()<dtNow*1.2)A.s('wail',.5,R(.7,1.1))};
void camTo(1.2,{z:5.75,fov:62});await tween(2.6,t=>wild(max(.15,t),.85*t),t=>t);shake=0;
u.aR=[.4,.6,.3];u.aL=[.4,.6,.3];MO.dead=1;{const x0=u.x,zz=u.z,y0=u.yaw,r0=u.hr;await tween(.8,t=>{u.tip=1.5*t;u.y=.12*t;u.x=x0*(1-t);u.z=lerp(zz,2.35,t);u.yaw=y0*(1-t);u.hr=r0*(1-t);u.lean=.3*(1-t);u.hp=0;u.gape=.4*(1-t);utChar(.85+.15*t);S.fire.x=u.x;S.fire.z=u.z;S.fire.low=t;pop();const h=aim(cam,[0,.35,3]);cam.pitch+=(h.pitch-cam.pitch)*.1},t=>t*t)}A.n(.35,.8,260,60);rumble(200,1,.4);u.gape=u.mo=0;S.fire={...S.fire,x:0,z:2.4};A.drone(0,1.5);
await tween(2.4,t=>{pop();S.fire.k=1.55-.6*t;const h=aim(cam,[0,.4,3]);cam.yaw+=angd(cam.yaw,h.yaw)*.1;cam.pitch+=(h.pitch-cam.pitch)*.08},t=>t);if(run!==me)return;
S.lmp=2;save();await camTo(.9,{x:0,z:5.35,y:1.62,yaw:PI,pitch:0,fov:62});pl.pitch=0;cut(0);cap('I can see fine now.',0,4)}
const morPan=""")
r("function morTick(dt){const u=UT,","function morTick(dt){if(S.lmp===1){void lampKill();return}if(S.lmp===2){if((MO.cr=(MO.cr||0)-dt)<0){MO.cr=R(.08,.5);A.n(.03,R(.04,.14),R(1200,4000),600,'bandpass')}return}const u=UT,")
r("function morAnim(dt){","function morAnim(dt){if(MO.dead)return;")
r("(MO.got||MO.left>0||MO.lit>0))near=","(MO.got||MO.left>0||MO.lit>0||S.lmp===2))near=")
r("else if(MO.lit>0){let b=.72;JSP","else if(MO.lit>0||S.lmp===2){let b=.72;JSP")
r("async function morUp(){const g=MO.got;if(g){S.el=2}await go('und',1.35,-1.75,-PI/2);if(g)cap('He never","async function morUp(){const g=MO.got;if(g){S.el=2}await go('und',1.35,-1.75,-PI/2);S.fire=null;if(g&&S.lmp===2)cap('I can still smell him.',0,5);else if(g)cap('He never")
r("function morDraw(){const k=morK();","const morF=()=>S.fire?S.fire.k*(calm?1:.88+.12*sin(tm*17)*sin(tm*11)):0;\nfunction morDraw(){const k=morK();fireDraw();lanDraw();")
r("const morLi=li=>{const k=morK(),","const morLi=li=>{const F=morF();if(F>0)li.push([S.fire.x,1.35,S.fire.z+.4,11,2.7*F,1.45*F,.45*F],[0,2,-4.6,8.5,1.25*F,.72*F,.32*F]);const k=morK(),")
r("mor:[[.018,.016,.02].map(v=>v+.13*morK()),[.008,.008,.01].map(v=>v+.07*morK()),","mor:[[.018,.016,.02].map(v=>v+.13*morK()+.16*morF()+.1*(S.lh||0)),[.008,.008,.01].map(v=>v+.07*morK()+.09*morF()+.05*(S.lh||0)),")
# ---- in the swamp, it was hers
r("if(q.up&&q.k>.8&&d<3.15){void pullUnder();return}}","if(q.up&&q.k>.8&&S.lmp===1&&d<4.4){void herLamp();return}if(q.up&&q.k>.8&&d<3.15){void pullUnder();return}}")
r("S.sw=lerp(S.sw||0,clamp((-5-pl.x)/9),min(1,dt*1.6));\n","S.sw=lerp(S.sw||0,clamp((-5-pl.x)/9),min(1,dt*1.6));if(S.lmp===3)return;\n")
r("async function pullUnder(){","""async function herLamp(){const me=run,q=S.si;cut(1);S.quiet=1;const x1=q.x,z1=q.z,L=()=>aim(cam,[q.x,.12,q.z]);void tween(1.4,t=>{const a=L();cam.yaw+=angd(cam.yaw,a.yaw)*.12;cam.pitch+=(a.pitch-cam.pitch)*.12;cam.fov=lerp(62,46,t)});await wait(.6);A.s('chain',.35,1.2);await tween(1.1,t=>{S.lh=max(.02,t);S.hg=t});
/* it stops. It's never stopped before */
SING.stop(1.6);await tween(2.2,t=>{q.smile=lerp(.3,0,t);q.hr*=.94;q.hp=-.05*t;const a=L();cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.1});await wait(1.2);
const k=await say('','She\\'s looking at the lantern.',['Give it to her','Hold on to it']);if(run!==me)return;if(k!==0){await tween(.4,t=>{S.lh=1-t;S.hg=1-t});S.lh=0;return pullUnder()}
/* down, and across, and not one ripple of hurry in it */
await wait(.4);ripple(x1,z1,1);await tween(1.5,t=>{q.k=1-1.02*t});const y=cam.yaw,fx=sin(y),fz=cos(y),tx=cam.x+fx*1.18,tz=cam.z+fz*1.18;for(let i=1;i<4;i++){ripple(lerp(x1,tx,i/4),lerp(z1,tz,i/4),.5);await wait(.45)}void tween(1.4,t=>{cam.fov=lerp(46,60,t);cam.pitch=lerp(cam.pitch,-.3,.08)});await wait(1);
Object.assign(q,{m:2,x:tx,z:tz,yaw:y+PI,k:1,h:1,b:-1.5,smile:0,mo:0,gape:0,hp:.12,hr:0,arm:0,hug:0});ripple(tx,tz,1.2);A.n(1.6,.16,900,260,'bandpass');
await tween(3.4,t=>{q.b=lerp(-1.5,1.0,t);const a=aim(cam,[q.x,max(.1,q.b-.12),q.z]);cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.07},t=>t*t*(3-2*t));for(let i=0;i<7;i++)A.t(R(900,1700),.05,.03,'sine',R(500,800),i*R(.12,.3));await wait(1);
/* both hands */
await tween(1.7,t=>{q.arm=.86*t;q.hp=lerp(.12,.2,t)});await wait(.35);const M=mul(lanM(),T(0,-.17,.075)),g=[M[12],M[13],M[14]],ln=u=>{const c=herX(q,[0,.4,.29]);return[lerp(g[0],c[0],u),lerp(g[1],c[1],u),lerp(g[2],c[2],u)]};S.lh=0;S.her=[...g,y];A.s('chain',.3,1.1);
await tween(1.9,t=>{q.hug=t;const c=ln(t);S.her=[...c,y];S.hugL=[c[0]-fx*.16,c[1]+.06,c[2]-fz*.16,5.5,3.6,2.3,.95]});const keep=(k=1)=>{const c=ln(1);S.her=[...c,y];const w=clamp((c[1]+.5)/.8);S.hugL=[c[0]-fx*.16,max(.16,c[1]+.06),c[2]-fz*.16,5.5,3.6*w*k,2.3*w*k,.95*w*k]};
await tween(1.8,t=>{q.hp=lerp(.2,.42,t);keep()});await wait(.5);
/* what she's been singing for */
let tk=1;void tween(90,()=>{if(!tk)return;keep();q.mo=dl?.08+.13*abs(sin(tm*7)*sin(tm*4.3)):0},t=>t);const W='Woman in the water';VO[W]=300;await say(W,'My husband was out on the water. I hung this up so he could find the dock.');await say(W,'Then that man in black came and took it down.');await wait(.4);await tween(.8,t=>q.hp=lerp(.42,.16,t));await say(W,'I\\'ve been calling him home ever since.');tk=0;tw=tw.filter(w=>w.d!==90);q.mo=0;await wait(.5);
/* and then she looks at you */
await tween(1.5,t=>{q.hp=lerp(.16,-.04,t);q.smile=.42*t;keep()});await tween(1.6,()=>keep());
/* the light goes down with her */
A.n(2.6,.14,700,180,'bandpass');ripple(tx,tz,1);await tween(5,t=>{q.b=lerp(1.0,-1.75,t);q.hp=lerp(-.04,.2,t);keep();if(random()<dtNow*1.1)ripple(tx+R(-.2,.2),tz+R(-.2,.2),R(.4,.8));const a=aim(cam,[tx,max(.02,q.b-.1),tz]);cam.pitch+=(a.pitch-cam.pitch)*.06},t=>t*t*(3-2*t));if(run!==me)return;
S.her=null;q.k=0;q.m=0;q.s=0;q.up=0;{const c=[tx,.2,tz];await tween(1.6,t=>S.hugL=[c[0],c[1],c[2],3.2,.5*(1-t),.6*(1-t),.3*(1-t)])}S.hugL=null;await tween(2,t=>S.hg=1-t);S.lmp=3;save();await wait(1.8);S.quiet=0;await back(1.2);cut(0);await wait(1.2);cap('It\\'s quiet.',0,5)}
const herX=(q,v)=>xf(mul(T(q.x,(q.oy||0)+q.b+.007*sin(tm*1.7),q.z),RY(q.yaw),T(0,-.86,-.05),RX(.1)),v);
async function pullUnder(){""")
r("lerp(sh[2],cam.z+cR[2]*s*.19+cos(cam.yaw)*.27,u)]:","lerp(sh[2],cam.z+cR[2]*s*.19+cos(cam.yaw)*.27,u)].map((v,i)=>q.hug?lerp(v,X(s*.105,.3-.03*s,.26)[i],q.hug):v):")
r("if(S.si&&(S.si.k>.02||S.si.m>1))sirenDraw(S.si)}","if(S.si&&(S.si.k>.02||S.si.m>1))sirenDraw(S.si);if(S.her){const L=mul(T(S.her[0],S.her[1]+.13,S.her[2]),RY(S.her[3]),Sc(.95));draw(MS.lan,'white',L);draw(MS.bail,'white',L);draw(MS.flame,'white',L,[1,.86,.5],1)}lanDraw()}")
r("function swDraw(){if(cam.x>-1&&S.sw<.02)return;","function swDraw(){if(cam.x>-1&&S.sw<.02)return;")
r("m=(a,b,c=[.2,.21,.25])=>a.map((v,i)=>lerp(lerp(v,b[i],k),c[i],fw))","m=(a,b,c=[.2,.21,.25])=>a.map((v,i)=>lerp(lerp(v,b[i],k),c[i],fw)*(1-.62*(S.hg||0)))")
r("[SWX+4,4.5,SWZ,19,.34,.46,.36]","[SWX+4,4.5,SWZ,19,...[.34,.46,.36].map(v=>v*(1-.6*(S.hg||0)))]")
r("q.m>1?[cam.x,cam.y+.25,cam.z,2.8,.8,.9,.72]","q.m>1?[cam.x,cam.y+.25,cam.z,2.8,...[.8,.9,.72].map(v=>v*(1-.55*(S.hg||0)))]")
r("scn=to;if(to==='out'){S.ff=S.si=null;","scn=to;S.lh=S.hg=0;S.her=S.hugL=null;if(to==='out'){S.ff=S.si=null;")
# and it stays quiet out there
r("this.vol('bog',S.quiet||mode==='over'?0:","this.vol('bog',S.quiet||S.lmp===3||mode==='over'?0:")
r("n*=(1-.4*S.sw)*(S.si&&S.si.s?.55:1)}","n*=(1-(S.lmp===3?.85:.4)*S.sw)*(S.si&&S.si.s?.55:1)}")
# ---- he hasn't got a lamp to throw, so he uses his hands
r("Object.assign(cam,{roll:0});{const x0=n.x;A.wail();n.walk=1;","Object.assign(cam,{roll:0});if(S.lmp)return nobSnap(shot,q,F,me);{const x0=n.x;A.wail();n.walk=1;")
r("/* Nobody came by himself, and there's still a lantern */","""const reachL=(p,q)=>{const c=[cos(p.yaw),0,-sin(p.yaw)],d=(q[0]-p.x)*c[0]+(q[2]-p.z)*c[2];return reach(p,[q[0]-2*d*c[0],q[1],q[2]-2*d*c[2]])};
/* Nobody came by himself, and the lantern's gone */
async function nobSnap(shot,q,F,me){const n=MP[4],p=rider,x0=n.x,X1=p.x-.66;A.wail();n.walk=1;n.aR=[1.6,.2,-.1,0,0,0,.1];n.aL=[1.6,.2,-.1,0,0,0,.1];n.gape=.3;n.mo=1;p.smile=.2;p.hp=0;p.hr=0;p.lean=0;p.yaw=-PI/2;p.hold=null;shot(p.x+1.7,1.75,16.35,[p.x-1.0,1.4,14.4],56);
const hug=(o=.105)=>{const h=bodyM(n).hd;p.aR=[...reach(p,xf(h,[o,-.03,.03])),0,0,0,.35];p.aL=[...reachL(p,xf(h,[-o,-.03,.03])),0,0,0,.35]},g0=p.aR||[.2,.3,.1];
await tween(.5,t=>{n.x=lerp(x0,X1,t);n.ph+=.4;if(t>.55){const a=(t-.55)/.45,r0=p.aR;hug(.2-.09*a);p.aR=p.aR.map((v,i)=>i<3?lerp(g0[i]||0,v,a):v);p.aL=p.aL.map((v,i)=>i<3?lerp([.2,.3,.1][i],v,a):v)}},t=>t);
/* he's got him by the head, and everything stops */
n.walk=0;hug();A.n(.12,.9,900,160);rumble(200,1,.5);shake=calm?0:.02;A.drone(.35,.2);await wait(.12);shake=0;n.gape=.12;
p.hp=.32;shot(p.x-.75,1.72,16.35,[p.x-.3,1.98,14.5],50);await tween(1.9,t=>{hug();const e=1-t*.6;n.aR=[1.5+(calm?0:.25*sin(tm*17)*e),.9+.3*sin(tm*13)*e,-.1,0,0,0,.4+.4*sin(tm*15)];n.aL=[1.45+(calm?0:.25*sin(tm*15+2)*e),.95+.3*sin(tm*12)*e,-.1,0,0,0,.4+.4*sin(tm*14)];p.smile=lerp(.2,1.5,t);p.mo=.5*t;cam.fov=lerp(cam.fov,F(43),.03);p.hp=.32},t=>t);await wait(.5);
/* like it's nothing */
A.crack();setTimeout(()=>{if(run===me)A.crack()},90);rumble(500,1,1);await tween(.11,t=>{n.hy=1.75*t;n.hr=.5*t;n.hp=.1*t;hug()},t=>t);n.aR=[.05,.12,.05,0,0,0,.4];n.aL=[.05,.12,.05,0,0,0,.4];n.gape=.18;n.stare=0;n.still=1;A.drone(0,.05);await tween(1.7,t=>{hug();n.lean=.12*t;n.hr=lerp(.5,.72,t)},t=>t);
/* and he lets go */
p.aR=[.6,.6,.35,0,0,0,.6];p.aL=[.6,.6,.35,0,0,0,.6];shot(p.x+1.5,1.5,16.3,[p.x-.7,1.15,14.4],62);{const xx=n.x;await tween(.7,t=>{n.tip=-1.5*t;n.y=.12*t;n.x=xx-.1*t;n.lean=.12*(1-t)},t=>t*t)}A.n(.35,.9,260,60);rumble(180,1,.4);p.aR=p.aL=null;await wait(1.2);
p.hp=0;p.mo=.5;p.hr=0;shot(p.x+1.5,.5,14.95,headPos(p),44);{const y0=p.yaw,y1=atan2(cam.x-p.x,cam.z-p.z);await tween(1.7,t=>{p.yaw=y0+angd(y0,y1)*t;p.smile=lerp(1.5,1.6,t);const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.2;cam.pitch+=(a.pitch-cam.pitch)*.2})}await wait(.4);await q('Skin-walking demon.');await wait(.4);
$('#fade').style.opacity=1;A.drone(0,.05);Object.assign(n,{hide:1,gape:0,mo:0,hr:0,hy:0,hp:0,lean:0,aR:null,aL:null,still:0,tip:0,y:0});await wait(1.5);if(run!==me)return;await buried('lone')}
/* Nobody came by himself, and there's still a lantern */""")
# ---- the skip list
r("['Say his name','In his room, and you know what he\\'s called.'","""['The lantern (a secret)','Nobody\\'s all done and you haven\\'t been to the undertaker\\'s. Ask the man upstairs what he\\'s got for sale.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bg:1,bs:1,vq:1,pot:2,sv:2,rump:2,jn:1,tl:2,el:1,cat:1},()=>go('room',-2,2.2,PI-.5)],
['The lantern and the undertaker','You\\'ve got it. He\\'s down there.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bg:1,bs:1,vq:1,pot:2,sv:2,rump:2,jn:1,tl:2,el:1,cat:1,lmp:1},()=>go('und',1.35,-1.75,PI/2)],
['The lantern and the singing','You\\'ve got it. She\\'s out in the water.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bg:1,bs:1,vq:1,pot:2,sv:2,rump:2,jn:1,tl:2,el:1,cat:1,lmp:1},()=>go('out',path(26),26,-PI/2)],
['Quit, Oscar\\'s dead, and you bought the lantern','He hasn\\'t got anything to throw.',{...DONE,ros:2,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bs:1,vq:1,pot:2,sv:2,rump:2,jn:1,el:3,cat:1,pk:1,ev:7,tl:2,lmp:2},()=>go('room',-2,2.2,PI-.5)],
['Say his name','In his room, and you know what he\\'s called.'""")
open(p,'w').write(s)
