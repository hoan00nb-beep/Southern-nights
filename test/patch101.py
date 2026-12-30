p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r("lob:()=>up&&!S.debt?'It\\'s always upstairs.':out,","lob:()=>out,")
# ============ hold to skip
r('<div id="hbt"></div>','<div id="skf"></div><div id="skp" hidden><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="28"/><circle id="skr" cx="32" cy="32" r="28"/></svg><span>Skip</span></div><div id="hbt"></div>')
r("#hbt{position:absolute;","#skf{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none;transition:opacity .25s;z-index:4}#skp{position:absolute;right:18px;bottom:18px;width:66px;height:66px;z-index:9;opacity:0;transition:opacity .2s;touch-action:none;-webkit-touch-callout:none}#skp[hidden]{display:none}#skp svg{position:absolute;inset:0;width:100%;height:100%;transform:rotate(-90deg)}#skp circle{fill:rgba(11,5,6,.72);stroke:rgba(239,230,210,.35);stroke-width:5}#skp #skr{fill:none;stroke:var(--ink);stroke-dasharray:175.93;stroke-dashoffset:175.93}#skp span{position:absolute;inset:0;display:grid;place-items:center;font-size:17px;color:var(--ink);pointer-events:none}\n#hbt{position:absolute;")
r("function loop(t){const dt=min(.08,(t-last)/1000||0);last=t;if(!window.HOLD){","""/* ---- hold Space, or X, or the circle, and the scene is over ---- */
const SK={k:0,p:0,t:0,h:0,ff:0,lk:0},skHeld=()=>SK.k||SK.p||SK.t,skCan=()=>mode==='cut'&&!MG&&!QG&&!(dl&&dl.opts&&dl.opts.length>1);
function skTick(dt){const can=skCan()&&!SK.ff;if(can&&!SK.pc&&skHeld())SK.lk=1;SK.pc=can;const on=can&&skHeld()&&!SK.lk;if(!skHeld())SK.lk=0;SK.h=on?SK.h+dt:max(0,SK.h-dt*3);const e=$('#skp'),vis=can&&(SK.h>.08||touch&&!PAD.on);if(e.hidden!==!can)e.hidden=!can;if(can){e.style.opacity=SK.h>.08?1:vis?.55:0;e.style.pointerEvents=touch?'auto':'none';const d=$('#dlg');e.style.bottom=(!d.hidden&&innerWidth<900?d.offsetHeight+26:18)+'px'}
const o=Math.round(175.93*(1-min(1,SK.h/.95)));if(SK.o!==o){SK.o=o;$('#skr').style.strokeDashoffset=o}if(SK.h>=.95&&on){SK.h=0;SK.lk=1;void skRun()}}
async function skRun(){const me=run,c=A.c,g=c&&A.o.gain.value;SK.ff=1;el('#skp',0);$('#skf').style.transition='none';$('#skf').style.opacity=1;if(c){A.o.gain.value=0;A.c=null}const lg=calm;let n=0;try{while(skCan()&&run===me&&n<9000){for(let i=0;i<40&&skCan()&&run===me;i++,n++){if(dl){if(!dl.done)dlgFull();dlgEnd(0)}step(.05);for(let q=0;q<5;q++)await null}await new Promise(r=>requestAnimationFrame(r))}}finally{if(c){A.c=c;A.o.gain.value=A.on?.7:0;A.drone(A.dv||0,.3)}shake=0;SK.ff=0;$('#skf').style.transition='';requestAnimationFrame(()=>$('#skf').style.opacity=0)}}
addEventListener('keydown',e=>{if(e.code==='Space'&&!e.repeat)SK.k=1},true);addEventListener('keyup',e=>{if(e.code==='Space')SK.k=0},true);addEventListener('blur',()=>{SK.k=SK.t=0});
$('#skp').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();SK.t=1});for(const n of['pointerup','pointercancel'])addEventListener(n,()=>SK.t=0);
function loop(t){const dt=min(.08,(t-last)/1000||0);last=t;if(!window.HOLD&&!SK.ff){skTick(dt);""")
r("PAD.on?clamp(lx+dx,-1,1):0;PAD.my=","PAD.on?clamp(lx+dx,-1,1):0;SK.p=b[2]?1:0;PAD.my=")
r("if(!!g!==!!PAD.gp){PAD.gp=g;padSay()}PAD.gp=g;if(!g)return;","if(!!g!==!!PAD.gp){PAD.gp=g;padSay()}PAD.gp=g;if(!g){SK.p=0;return}")
# the match burns while you read
r("function morAnim(dt){","function morAnim(dt){if(mode==='cut'&&!MO.hold&&MO.lit>0)MO.lit=max(.06,MO.lit-dt);")
# ============ Nobody's claws
i=s.index("function handM(sd,big,c,pt){");
s=s[:i]+"""/* they don't come out until he means it */const CLM={};
function clawM(sd,c,pt,n){const k=sd+'|'+c+'|'+pt+'|'+n;return CLM[k]||(CLM[k]=mk(g=>{const C=c/10,P=pt/4,R0=.0074,LL=.118,K=[.05,.042,.045],cl=(r,l)=>{const a=.043*n/4;g.lathe([[r*.86,l+.004],[r*.72,l-a*.4]],6,K);at(mul(T(0,l-a*.38,0),RZ(-sd*.34)),()=>g.lathe([[r*.74,.002],[r*.5,-a*.34],[.0004,-a*.72]],6,K))};
[.8,.97,1.03,.94].forEach((m,i)=>{let q=clamp(C*1.32-.105*i);if(i===3)q*=1-P;q=max(.05,q);const L=LL*m,r=R0*(i?1:.88);at(mul(T(0,-.084,-.0275+i*.0185),RX((1.5-i)*.085*(1-q)),RZ(-sd*q*1.42),T(0,-L*.44,0),RZ(-sd*q*1.72),T(0,-L*.31,0),RZ(-sd*q*1.05)),()=>cl(r,-L*.23))});
const t=clamp(C*1.25-.12);at(mul(T(-sd*.004,-.026,.026),RZ(-sd*(.2+t*.95)),RX(-(.78-t*.62)),T(0,-LL*.42,0),RZ(-sd*t*.8),RX(t*.55)),()=>cl(R0,-LL*.3))}))}
"""+s[i:]
a="p.rawh?RAWK:p.hglv||p.glove||sk);if(p.hglv)dr("
r(a,"p.rawh?p.hdk||RAWK:p.hglv||p.glove||sk);if(p.cw>.1&&p.rawh)dr(clawM(s,C0,round(clamp(pt)*4),max(1,round(p.cw*4))),'white',mul(H,Sc(1.16,1.3,1.16)),ONE,.03);if(p.hglv)dr(")
r("async function buried(card){","const clawsOut=n=>{if(n.cw)return;A.n(.05,1,6800,3000,'highpass');A.n(.05,.8,5200,2400,'highpass',.05);A.s('card3',.9,.55);return tween(.13,t=>n.cw=t,t=>t)};\nasync function buried(card){")
r("n.hp=lerp(.05,.18,t)},t=>t)}\nawait wait(.5);await say(n.name,'A funeral.');","n.hp=lerp(.05,.18,t)},t=>t)}\nawait wait(.35);await clawsOut(n);await wait(.75);await say(n.name,'A funeral.');")
r("hglv:null,rawh:0,seam:1,","hglv:null,rawh:0,cw:0,seam:1,")
r("n.smile=lerp(.5,1.4,t);n.mo=t;cam.fov=lerp(36,25,t);track(n,.12)()},t=>t);n.seam=0;","n.smile=lerp(.5,1.4,t);n.mo=t;cam.fov=lerp(36,25,t);track(n,.12)()},t=>t);n.seam=0;n.rawh=1;n.hglv=null;await clawsOut(n);")
r("Object.assign(n,{J:null,x:0,z:-13.1,y:0,h:1.1,tip:0,","Object.assign(n,{J:null,rawh:1,hglv:null,cw:1,x:0,z:-13.1,y:0,h:1.1,tip:0,")
# ============ in you go: by the shoulders, over the edge
i=s.index("/* in you go */");j=s.index("scn='pit';dark=1;",i)
s=s[:i]+"""/* in you go: both hands, by the shoulders */
{const c0={x:cam.x,y:cam.y,z:cam.z},px=p.x,pz=p.z,D=[HX-c0.x,HZ0-c0.z],dl_=hypot(...D),d=[D[0]/dl_,D[1]/dl_],e=[c0.x+d[0]*(dl_-.95),c0.z+d[1]*(dl_-.95)],o=[d[1],-d[0]];p.hold=null;p.walk=1;
/* he steps around behind your head */await tween(.5,t=>{p.x=lerp(px,c0.x+d[0]*.72+o[0]*.3,t);p.z=lerp(pz,c0.z+d[1]*.72+o[1]*.3,t);p.ph+=.35;p.lean=lerp(.28,.75,t);p.yaw+=angd(p.yaw,atan2(c0.x-p.x,c0.z-p.z))*.4;p.aR=[1.2*t,.25,.05,0,0,0,.2];p.aL=[1.2*t,.25,.05,0,0,0,.2];const h=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,h.yaw)*.4;cam.pitch+=(h.pitch-cam.pitch)*.4;cam.y=lerp(c0.y,.34,t)});p.aR=[1.2,.25,.05,0,0,0,1];p.aL=[1.2,.25,.05,0,0,0,1];A.n(.2,.7,900,200);shake=calm?0:.02;await tween(.18,t=>{cam.y=lerp(.34,.42,t);cam.roll=.12*t});shake=0;
/* backwards, to the edge */let sc=0;await tween(1.15,t=>{cam.x=lerp(c0.x,e[0],t);cam.z=lerp(c0.z,e[1],t);cam.y=.42+.03*sin(t*17);cam.roll=.12+.05*sin(t*15);p.x=cam.x+d[0]*.72*(1-.35*t)+o[0]*lerp(.3,.62,t);p.z=cam.z+d[1]*.72*(1-.35*t)+o[1]*lerp(.3,.62,t);p.yaw=atan2(cam.x-p.x,cam.z-p.z);p.ph-=.28;const h=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,h.yaw)*.3;cam.pitch+=(h.pitch-cam.pitch)*.3;if((sc-=dtNow)<0){sc=.36;A.n(.35,.45,560,150);A.step(.4)}},t=>t);p.walk=0;
/* over */const y0=cam.yaw,q0=cam.pitch,r0=cam.roll,h2=atan2(d[0],d[1]);A.n(.3,.7,800,160);await tween(.36,t=>{cam.x=lerp(e[0],HX-.1,t);cam.z=lerp(e[1],HZ0,t);cam.y=.42+.5*sin(t*PI*.6);cam.yaw=y0+angd(y0,h2)*t;cam.pitch=lerp(q0,-1.05,t);cam.roll=lerp(r0,.9,t);p.lean=lerp(.75,.45,t);p.aR=[1.2+.35*t,.15,0,0,0,0,1-t];p.aL=[1.2+.35*t,.15,0,0,0,0,1-t]},t=>t);const y1=cam.y;await tween(.24,t=>{cam.y=lerp(y1,.02,t*t);cam.pitch=lerp(-1.05,-1.4,t);cam.roll=lerp(.9,1.5,t);dark=1-t},t=>t)}
$('#fade').style.opacity=1;await wait(.3);A.n(.4,1.3,180,45);A.t(48,.55,.7,'sine',32);rumble(320,1,.5);await wait(1.9);
"""+s[j:]
# ============ and in he goes
i=s.index("/* in */\nshot(18.75,1.62,15.75,[21.7,.95,14.95],52);");j=s.index("await tween(.35,t=>shake=calm?0:.03*(1-t));shake=0;await wait(.6);\n/* and they fill it */",i)
s=s[:i]+"""/* they've each got a shoulder. He's still on the ground */
shot(16.9,1.7,16.35,[21.0,.3,14.95],42);{const L=2.0,EX=21.2,hs0=p.hs,set=(s,a,up=0)=>{const q=L-s;Object.assign(p,{x:EX-q*cos(a),z:HZ0,y:.17*(1-min(1,a))+q*sin(a)+up,tip:PI/2-.12*(1-min(1,a*3))+a,yaw:PI/2,hp:-.35*(1-min(1,a)),hr:.12*sin(tm*7),hs:s*sin(a)>.3?.01:hs0})};Object.assign(ROU,{x:20.75,z:15.8,jaw:.3});ROU.yaw=atan2(20.9-ROU.x,HZ0-ROU.z);Object.assign(n,{x:20.6,z:14.05,walk:0,lean:.85,hp:-.1});n.yaw=atan2(20.9-n.x,HZ0-n.z);p.J=null;const grip=k=>{crouch(lerp(.95,.35,k));ROU.R=[lerp(1.15,1.75,k),.25,.05];ROU.L=[lerp(1.15,1.75,k),.25,.05];n.lean=lerp(.95,.4,k);n.aR=[lerp(1.1,1.6,k),.2,0,0,0,0,.9-k*.8];n.aL=[lerp(1.1,1.6,k),.2,0,0,0,0,.9-k*.8]};
await tween(.8,t=>{set(-.35+.25*t,0);grip(0);p.aR=[2.5+.4*sin(tm*9),.5,.35,0,0,0,.3];p.aL=[2.5-.4*sin(tm*9),.5,.35,0,0,0,.3];p.gape=.12+.1*sin(tm*9)},t=>t);
/* one heave */A.s('howl',.7,1.1);A.n(.35,.8,700,150);rumble(200,.7,.3);await tween(.4,t=>{set(lerp(-.1,.75,t),.1*t,.22*sin(t*PI));grip(t);p.aR=[2.9,.2,.5];p.aL=[2.9,.2,.5]},t=>t);
/* his shoulders go over, and the rest of him goes after */await tween(.5,t=>{set(lerp(.75,1.75,t),lerp(.1,1.2,t*t*.6+t*.4));grip(1-.2*t);p.aR=[2.9-1.2*t,.3,.6];p.aL=[2.6-1.6*t,.4,.6]},t=>t*(.5+.5*t));const y9=p.y;await tween(.18,t=>{p.y=lerp(y9,-2.6,t)},t=>t);p.hs=hs0}
p.hide=1;p.tip=0;await wait(.28);A.n(.45,1.4,170,42);A.t(44,.7,.9,'sine',28);A.crack();rumble(420,1,.6);shake=calm?0:.035;"""+s[j:].replace("/* and they fill it */","shot(18.75,1.62,15.75,[21.7,.95,14.95],52);Object.assign(ROU,{x:21.15,z:15.95});ROU.yaw=atan2(HX-ROU.x,HZ0-ROU.z);crouch(.4);Object.assign(n,{x:21.0,z:13.95,hp:0});n.yaw=atan2(HX-n.x,HZ0-n.z);\n/* and they fill it */",1)
r("q.head=xf(p.wh,[0,-.04,.2])}","if(p.wh)q.head=xf(p.wh,[0,-.04,.2])}")
open(p,'w').write(s)
