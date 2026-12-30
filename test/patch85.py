p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ===== "I quit" with only one friend left. Whichever one you saved still comes, and it isn't enough
r("const trueEnd=()=>S.ros===1&&S.sv>0&&S.ev>=7;","const trueEnd=()=>S.ros===1&&S.sv>0&&S.ev>=7,/* one of them is enough to say it. It isn't enough to live through it */canQuit=()=>S.ev>=7&&(S.ros===1?S.sv>0||S.conf:S.sv>0);")
r("...(trueEnd()?['I quit']:[])","...(canQuit()?['I quit']:[])",2)
r("rzr:0,blp:null,","rzr:0,rzg:null,rhd:null,nol:0,blp:null,")
r("const LANT=a=>S.conf?","const LANT=a=>S.conf||S.nol?")
r("aR:S.conf?null:[.35,.5,.12]","aR:S.conf||S.nol?null:[.35,.5,.12]")
# the walk to the hole and the shovel are shared now
r("await grab();\n/* by the ankle, through the gate */\nscn='town';S.dg=1;","await grab();await buried('end')}\n/* by the ankle, through the gate */\nasync function buried(card){const p=rider,q=(t,o)=>say(p.name,t,o);\nscn='town';S.te=0;S.dg=1;")
r("await wait(1.4);over('end')}","await wait(1.4);over(card)}")
r("quit:['The end','You quit.'],","quit:['The end','You quit.'],lone:['The end','Nobody tried to save you.'],head:['The end','Nobody could have saved you.'],")
# a head that comes off
r("wolfHead(h,p.q);return}","if(p.q.off){draw(MS.ball,'white',mul(t,T(0,.63,.02),Sc(.085,.035,.085)),[.36,.03,.03],.06);return}wolfHead(h,p.q);return}")
r("/* yellow eyes, set deep, and they burn */for(const e of[-1,1]){","/* yellow eyes, set deep, and they burn */const ey=q.out??1;for(const e of[-1,1]){")
r("[1.25,.92,.08],1)","[1.25*ey,.92*ey,.08],ey)")
r("S.stn){const q=S.stn","S.rhd){const q=S.rhd;wolfHead(mul(T(q.x,q.y,q.z),RY(q.a),RX(q.b||0),RZ(q.c||0),Sc(1.3)),q);draw(MS.ball,'white',mul(T(q.x,q.y,q.z),RY(q.a),RX(q.b||0),RZ(q.c||0),T(0,-.14,-.05),Sc(.1,.045,.1)),[.36,.03,.03],.06)}\nif(S.rzg||S.rzr===2&&rider.grip){const g=S.rzr===2?rider.grip:0,m=g?mul(T(g[0],g[1],g[2]),RY(rider.yaw+PI/2),RZ(.5),Sc(1.35)):mul(T(...S.rzg),RY(.7),RX(PI/2));draw(MS.cube,'white',mul(m,T(.09,0,0),Sc(.16,.006,.032)),[.95,.97,1],.5);draw(MS.cube,'white',mul(m,T(-.04,0,0),Sc(.12,.016,.028)),[.16,.08,.05])}\nif(S.stn){const q=S.stn")
r("if(S.rzr&&osc.grip)","if(S.rzr===1&&osc.grip)")
# ---- quitting(): who shows up
r("await wait(.9);on=0;S.dg=0;p.aL=null;S.yo=1;","await wait(.9);on=0;S.dg=0;p.aL=null;if(S.ros===1){S.yo=1;")
r("ROU.jaw=.3;await wait(.7);\n/* he thinks about leaving */\n","ROU.jaw=.3;await wait(.7)}else{p.smile=.5;p.aL=null;S.wo=20}\nconst alone=S.sv>0&&S.ros!==1;if(S.ros===1&&!(S.sv>0))return oscAlone(shot,q,F,me);\n/* he thinks about leaving */\n")
r("shot(10.95,1.55,14.0,jh(),36);A.drone(.12,.6);","{const jh=()=>headPos(p);shot(10.95,1.55,14.0,jh(),36)}A.drone(.12,.6);")
r("p.lean=0;shot(7.65,1.5,14.0,jh(),36);","p.lean=0;shot(7.65,1.5,14.0,headPos(p),36);")
r("await say(n.name,'A funeral.');\n","await say(n.name,'A funeral.');if(alone)return nobAlone(shot,q,F,me);\n")
new = r'''/* Nobody came by himself, and there's still a lantern */
async function nobAlone(shot,q,F,me){const n=MP[4],p=rider,W0=6.75;
Object.assign(cam,{roll:0});{const x0=n.x;A.wail();n.walk=1;n.aR=[1.6,.2,-.1,0,0,0,.1];n.aL=[1.6,.2,-.1,0,0,0,.1];n.gape=.3;n.mo=1;p.smile=.2;p.hp=0;p.hr=0;p.yaw=-PI/2;shot(11.0,1.6,15.85,[7.7,1.05,14.35],50);
/* he lets him get close */
await tween(.5,t=>{n.x=lerp(x0,7.45,t);n.ph+=.4;p.aR=[lerp(.45,-1.1,t),lerp(.5,.7,t),.1];p.lean=-.14*t},t=>t);
tween(.16,t=>{p.aR=[lerp(-1.1,1.75,t),lerp(.7,.1,t),0];p.lean=lerp(-.14,.24,t)});await wait(.1);const g=p.hand||[9,1.5,14.6];p.hold=null;S.nol=1;A.n(.25,.4,1500,300,'bandpass');
await tween(.2,t=>{n.x=lerp(7.45,7.6,t);S.lan=[lerp(g[0],n.x+.1,t),lerp(g[1],1.2,t)+.12*sin(t*PI),lerp(g[2],n.z,t),t*9]},t=>t)}
S.lan=null;A.s('glass',1.3)||A.n(.2,.9,5000,2000,'highpass');A.n(1.3,1,900,90);rumble(700,1,.5);S.fire={x:n.x,z:n.z,t:tm,k:0};tween(.3,t=>S.fire.k=t);A.wail();A.drone(.35,.5);n.walk=0;
const nx=n.x,nz=n.z,K=[n.coat,n.pants,n.shirt].map(c=>[...c]);n.coat0=null;let cr=0;const fly=(v,t)=>v.map(q=>q*(1-.93*t)),char=t=>{n.coat=fly(K[0],t);n.pants=fly(K[1],t);n.shirt=fly(K[2],t);n.tn=[1-.88*t,1-.92*t,1-.93*t]},pop=()=>{if((cr-=dtNow)<0){cr=R(.03,.13);A.n(.03,R(.1,.4),R(1200,4000),600,'bandpack'.replace('pack','pass'))}},wild=(t,a=1)=>{n.x=nx-.5*t+(calm?0:sin(tm*6.5)*.2*a);n.z=nz+sin(tm*4.1)*.14*a;n.yaw+=dtNow*(2.6+sin(tm*3)*3);n.aR=[1.7+sin(tm*17)*.8,.5+.4*sin(tm*23),.4];n.aL=[1.7+sin(tm*15+2)*.8,.5+.4*sin(tm*19),.4];n.gape=.35+.2*sin(tm*21);n.mo=1;n.hr=sin(tm*13)*.3;n.lean=.15*sin(tm*7);S.fire.x=n.x;S.fire.z=n.z;pop();if(random()<dtNow*1.2)A.s('wail',.5,R(.9,1.35))};
p.aR=null;p.lean=0;await tween(1.9,t=>{wild(t*.6);char(t*.55)},t=>t);
/* he doesn't even step back */
shot(7.2,1.35,13.6,headPos(p),36);const s0=p.smile;await tween(2.1,t=>{wild(.6+.4*t);char(.55+.3*t);p.smile=lerp(s0,2,t);p.mo=clamp(t*1.4-.2);p.hr=.2*t;const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.2;cam.pitch+=(a.pitch-cam.pitch)*.2;cam.fov=lerp(cam.fov,F(28),.03)},t=>t);
shot(9.6,1.25,15.85,[7.3,.55,14.45],50);n.aR=[.4,.6,.3];n.aL=[.4,.6,.3];await tween(.75,t=>{n.tip=1.5*t;n.y=.12*t;n.lean=0;n.gape=.35*(1-t);char(.85+.15*t);S.fire.low=t;pop()},t=>t*t);A.n(.35,.8,260,60);n.gape=0;await tween(1.8,t=>{pop();S.fire.k=1-.35*t},t=>t);
/* and then he remembers you */
p.mo=.5;p.hr=0;shot(10.9,.5,14.9,headPos(p),44);{const y0=p.yaw,y1=atan2(cam.x-p.x,cam.z-p.z);await tween(1.7,t=>{p.yaw=y0+angd(y0,y1)*t;p.smile=lerp(2,1.6,t);const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.2;cam.pitch+=(a.pitch-cam.pitch)*.2;pop()})}await wait(.4);await q('Skin-walking demon.');await wait(.4);
$('#fade').style.opacity=1;A.drone(0,.05);Object.assign(n,{hide:1,gape:0,mo:0,hr:0,lean:0,aR:null,aL:null});S.fire=null;n.tn=null;n.tip=0;n.y=0;await wait(1.5);if(run!==me)return;await buried('lone')}
/* the rougarou came by himself, and there's a razor lying in the road */
async function oscAlone(shot,q,F,me){const p=rider,n=MP[4],G=[10.0,.03,14.95];n.hide=1;S.rzg=G;
shot(10.95,1.55,14.0,headPos(p),36);A.drone(.12,.6);{const m0=p.smile;await tween(1.5,t=>{p.smile=lerp(m0,0,t);p.lean=lerp(.1,-.06,t);track(p,.1)()})}await wait(.4);{const y0=p.yaw;await tween(.95,t=>p.yaw=y0+angd(y0,-PI/2)*t)}
/* nobody's there */
shot(10.75,1.75,15.95,[7.35,1.4,14.45],44);await wait(2.3);p.lean=0;
{const y0=p.yaw;shot(10.95,1.55,14.0,headPos(p),36);await tween(1.2,t=>{p.yaw=y0+angd(y0,PI/2)*t;const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.3;cam.pitch+=(a.pitch-cam.pitch)*.3})}await wait(.3);await tween(1.3,t=>{p.smile=1.3*t;p.mo=.3*t});await tween(.6,t=>p.hp=.34*t);
shot(10.75,.42,15.5,[9.98,.02,14.93],40);await wait(1.5);p.hp=0;
/* he comes anyway */
Object.assign(p,{yaw:PI/2,lean:0,hr:0,aL:null,aR:null,z:14.6});S.rzg=null;S.rzr=2;p.aR=[.25,.3,.05,0,0,0,.95];Object.assign(ROU,{x:12.3,z:14.68,yaw:-PI/2});shot(7.9,1.5,15.85,[10.3,1.35,14.6],54);A.s('howl',1,.8)||A.wail();A.s('growl',1.4);rumble(700,1,1);shake=calm?0:.02;
await tween(.75,t=>{ROU.x=lerp(12.3,10.35,t*t);crouch(.45*(1-t));ROU.jaw=.4+.8*t;ROU.R=[lerp(.6,1.7,t),.3,-.1];ROU.L=[lerp(.6,1.7,t),.3,-.1];if(t>.7)p.aL=[1.62*(t-.7)/.3,.12,-.1,0,.1,0,.4]},t=>t);
/* one hand */
p.aL=[1.62,.12,-.1,0,.1,0,1];A.n(.3,1,400,60);A.crack();rumble(300,1,.6);shake=calm?0:.05;tween(.4,t=>shake=calm?0:.05*(1-t));const x1=ROU.x;let kt=0;const fight=(k=1)=>{ROU.x=x1+(calm?0:sin(tm*29)*.03*k);ROU.hr=calm?0:sin(tm*23)*.16*k;ROU.jaw=.7+.4*sin(tm*17);ROU.R=[1.5+.5*sin(tm*19),.5+.3*sin(tm*13),-.1];ROU.L=[1.5+.5*sin(tm*16+2),.5+.3*sin(tm*21),-.1];if((kt-=dtNow)<0){kt=R(.35,.7);A.s('growl2',.8,R(.9,1.2))}};
await tween(1.2,()=>fight(),t=>t);shot(11.6,1.75,13.55,headPos(p),34);await tween(1.7,t=>{fight();p.smile=lerp(1.3,2.1,t);p.mo=.3+.5*t;p.hr=.24*t;p.aR=[lerp(.25,1.35,t),lerp(.3,1.35,t),.35*t,0,0,0,.95];const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.2;cam.pitch+=(a.pitch-cam.pitch)*.2});
shot(12.15,1.45,15.85,[9.9,1.5,14.6],52);p.hr=0;await tween(.4,()=>fight(.5),t=>t);A.n(.14,1.1,7200,2200,'highpass');await tween(.12,t=>{p.aR=[1.5,lerp(1.35,-.35,t),lerp(.35,-.2,t),0,0,0,.95]},t=>t);
const H=ROU.head||[10.2,1.7,14.68];A.s('rip',1.3);A.s('splat',1.2,.9,.05);S.blp=[H[0],H[1]-.2,H[2]];void tween(.9,t=>S.bl=max(.01,t),t=>t).then(()=>S.bl=0);ROU.off=1;ROU.hr=0;S.rhd={x:H[0],y:H[1],z:H[2],a:-PI/2,b:0,c:0,jaw:.8,out:1};A.drone(0,.05);
await tween(.55,t=>{S.rhd.x=lerp(H[0],10.5,t);S.rhd.z=lerp(H[2],15.0,t);S.rhd.y=lerp(H[1],.17,t)+.7*sin(t*PI)*(1-t);S.rhd.b=-t*5;ROU.R=[lerp(1.5,.2,t),.4,.1];ROU.L=[lerp(1.5,.2,t),.4,.1]},t=>t);A.n(.3,.9,240,50);
p.aL=null;/* it stops where you can see it */
shot(11.75,.36,15.8,[10.6,.24,15.12],44);tween(1.1,t=>{crouch(1);ROU.y=lerp(-.3,-.95,t)},t=>t*t).then(()=>{A.n(.3,.8,220,50);rumble(200,.8,.2)});await tween(.7,t=>{S.rhd.z=lerp(15.0,15.2,t);S.rhd.x=lerp(10.5,10.75,t);S.rhd.b=lerp(-5,-2*PI,t);S.rhd.a=lerp(-PI/2,1.0,t);S.rhd.jaw=.8-.45*t});await wait(1);await tween(1.6,t=>S.rhd.out=1-t);await wait(.7);
p.aR=null;S.rzr=0;p.lean=0;p.yaw=PI/2;shot(10.9,.5,15.3,headPos(p),44);{const y0=p.yaw,y1=atan2(cam.x-p.x,cam.z-p.z);await tween(1.4,t=>{p.yaw=y0+angd(y0,y1)*t;p.smile=lerp(2.1,1.5,t);const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.2;cam.pitch+=(a.pitch-cam.pitch)*.2})}await wait(.4);await q('Just a man, you said.');await wait(.4);
$('#fade').style.opacity=1;S.rhd=null;ROU=null;S.yo=0;osc.hide=1;await wait(1.5);if(run!==me)return;await buried('head')}
async function quitting(){'''
new=new.replace("'bandpack'.replace('pack','pass')","'bandpass'")
r("async function quitting(){",new)
r("['Say his name','Upstairs","['Quit, but Oscar\\'s dead','You saved Nobody. He comes by himself.',{...DONE,ros:2,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bs:1,vq:1,pot:2,sv:2,rump:2,jn:1,el:3,cat:1,pk:1,ev:7,tl:2},()=>go('room',-2,2.2,PI-.5)],\n['Quit, but Nobody\\'s burned','You saved Oscar. He comes by himself.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,rump:2,jn:1,debt:1,conf:1,el:3,cat:1,pk:1,ev:7,tl:2},()=>go('room',-2,2.2,PI-.5)],\n['Say his name','Upstairs")
open(p,'w').write(s)
