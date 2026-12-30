p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
r("fam:0,tb:0,kn:0,","fam:0,tb:0,rip:0,wd:0,rc:0,bt:0,")
r("fam:S.fam,tb:S.tb};","fam:S.fam,tb:S.tb,rip:S.rip};")
r("ripper:['Cut','He had such a kind face.'],","")
r(":f==='ripper'?'Back to his door'","")
r(":f==='ripper'?()=>{$('#again').onclick=again0;resume();$('#fade').style.opacity=1;go('out',0,OZ-1.8,0)}","")
# ---- his face, hat, coat
r("rip:F('#c9a488','#2a1d14',{gaunt:.25,brow:.15,nose:1.05,chin:.7,smirk:1,old:0,rx:.112})","rip:F('#d6ad8e','#1c120d',{gaunt:.4,brow:.7,nose:1.0,chin:1.0,taper:.75,smirk:1,old:0,rx:.111,ry:.168,faint:.7,hl:50})")
r("lim=o.mouth&&a<.3?14:a<.26?52:","lim=o.mouth&&a<.3?14:a<.26?o.hl||52:")
r("bowl:mk(g=>{","""topper:mk(g=>{g.soft([[.001,.012],[.15,.01],[.2,.012],[.226,.034],[.23,.03],[.204,.002],[.15,-.002],[.001,0]],18,ONE,2);g.soft([[.133,.002],[.126,.1],[.131,.215],[.127,.225],[.001,.222]],16,ONE,2);g.soft([[.1365,.012],[.133,.052]],16,[.1,.09,.09],2)}),
bowl:mk(g=>{""")
r("if(p.hold==='gun')draw(","if(p.hold==='cane'){const M=mul(T(...p.grip),RY(p.yaw),RX(p.ca||0));draw(MS.tube,'white',mul(M,T(0,-.02,0),Sc(.026,.93,.026)),[.055,.05,.05],.05);draw(MS.ball,'white',mul(M,T(0,.075,0),Sc(.031,.034,.031)),[.82,.82,.86],.3)}if(p.hold==='gun')draw(")
r("/* the board: every face it ever wore */","""/* the name of the man in the cabin. Change it here */
const RIPN='Crimson Jack',RED=[.5,.045,.05],REAL0={f:FC.blank,sk:null,stare:0,hold:null,pose:'sit',x:2.05,z:-1.15,y:.02,yaw:-PI/2,h:1,w:1,hs:1.12,coat:[.36,.33,.28],pants:[.22,.19,.16],shirt:[.6,.56,.48],hat:null,hatc:RED,skirt:0,acc:null,shoes:null,cuff:null,noeyes:1,hide:0,ca:0,walk:0,sr:0};
/* the board: every face it ever wore */""")
r("Object.assign(real,{f:FC.blank,sk:null,stare:0,hold:null,pose:'sit',x:2.05,z:-1.15,J:null,","Object.assign(real,{...REAL0,J:null,")
# ---- a closet
r("w.box(-1.9,.98,2.97,1.36,1.3,.08,d);W.box(-1.9,1.1,2.94,","""for(const z of[.74,1.76])w.box(2.69,0,z,.58,2.12,.05,[.3,.19,.12],1);w.box(2.69,2.1,1.25,.64,.06,1.1,[.34,.22,.14],1);w.box(2.69,.0,1.25,.58,.1,1.02,[.3,.19,.12],1);w.box(2.965,.1,1.25,.02,2,1,[.09,.06,.045],1);w.box(2.72,1.72,1.25,.5,.03,1,[.2,.13,.09],1);w.box(2.7,1.62,1.25,.025,.025,1,[.4,.36,.3]);col(2.35,3,.7,1.8);
w.box(-1.9,.98,2.97,1.36,1.3,.08,d);W.box(-1.9,1.1,2.94,""")
r("if(scn==='cab'){if(S.show!=='tin'){","if(scn==='cab'){closet();if(S.bt)pourDraw();if(S.show!=='tin'&&!S.rip){")
a=s.index("if(S.kn&&real.grip){");b=s.index("}if(scn==='dep')person(MP[3])",a);s=s[:a]+s[b:]
# ---- the scene
a=s.index("async function feedReal(){");b=s.index("/* ============ the swamp ============ */",a)
s=s[:a]+r"""/* the closet: his good clothes are in it */
function closet(){for(const e of[-1,1]){const M=mul(T(2.4,1.09,1.25+e*.49),RY(e*S.wd*1.85));draw(MS.cube,'wood',mul(M,T(-.02,0,-e*.245),Sc(.04,1.98,.485)),[.36,.23,.15]);draw(MS.ball,'white',mul(M,T(-.055,0,-e*.43),Sc(.022)),[.7,.55,.28],.1)}
if(S.wd>.02&&S.rc<1){const t=S.rc,M=mul(T(2.68-1.5*t,1.02+.12*t,1.25-.2*t),RY(-PI/2),RZ(.12*sin(t*9)));draw(MS.torso,'cloth',mul(M,Sc(.95,1,.85)),RED);draw(MS.dress,'cloth',mul(M,T(0,.04,0),Sc(.62,.92,.5)),RED);for(const e of[-1,1]){draw(MS.tube,'cloth',mul(M,T(e*.2,.47,0),RZ(e*.13),Sc(.11,.56,.12)),RED);draw(MS.cube,'cloth',mul(M,T(e*.045,.3,.112),RZ(e*.16),Sc(.05,.3,.015)),RED.map(v=>v*.6))}if(t<.05){draw(MS.topper,'cloth',mul(T(2.66,1.75,1.25),Sc(1,.9,1)),RED);draw(MS.tube,'white',mul(T(2.52,1.02,.86),RX(-.07),Sc(.026,.93,.026)),[.055,.05,.05],.05);draw(MS.ball,'white',mul(T(2.52,1.1,.853),Sc(.031)),[.82,.82,.86],.3)}}
/* what he left */if(S.rip)for(let i=0;i<11;i++)draw(MS.cube,'cloth',mul(T(1.62+((i*37)%11)*.045,.012+i*.006,-1.25+((i*53)%13)*.055),RY(i*1.9),Sc(.36,.008,.055)),[.8,.75,.64])}
/* the bottle, upside down over his head */
function pourDraw(){const g=real.grip;if(!g)return;const k=S.bt,h=xf(bodyM(real).hd,[0,.19,0]),M=mul(T(g[0],g[1],g[2]),RY(real.yaw),RZ(-2.75*min(1,k)));draw(BOTM,'white',mul(M,Sc(.85)),ONE,.2);if(k>1.2&&k<3)for(let i=0;i<26;i++){const u=(i/26+tm*2.1)%1,m=xf(M,[0,.15,0]);draw(MS.cube,'white',mul(T(lerp(m[0],h[0],min(1,u*1.6))+.012*sin(i*7),lerp(m[1],h[1]-.05,u*u)-(u>.75?(u-.75)*.9:0),lerp(m[2],h[2],min(1,u*1.6))+(u>.75?.13*sin(i*2.4):.01*cos(i*5))),RY(i),Sc(.013,.03,.013)),[.95,.62,.2],.55)}}
/* give it to the wrong man, and you're the one who let him out */
async function feedReal(){const me=run,m=real,N='Man in the cabin';cut(1);m.stare=1;const c={x:.75,y:1.32,z:-1.0};await camTo(.9,{...c,...aim(c,headPos(m)),fov:44,sy:-.14});S.show='bot';const k=await say('','You hold out the bottle.',['Give it to him','Keep it']);S.show=0;if(k!==0){await back(.5);cut(0);return}
S.quiet=1;Object.assign(m,{wrapK:1,noeyes:1});m.aR=[.95,1.2,.05];await wait(.5);A.s('glass',.4,1.2);S.bt=.01;await say('','He writes something. "What does it do?"',['It\'s a new face. It\'s permanent']);await wait(1);
/* he doesn't drink it */
const top=()=>reach(m,xf(bodyM(m).hd,[-.05,.36,.03])),a0=[.95,1.2,.05];camTo(1.3,{x:.55,y:1.38,z:-1.0,fov:50,sy:-.04});await tween(1.2,t=>{const b=top();m.aR=a0.map((v,i)=>lerp(v,b[i],t));m.hp=lerp(.2,.05,t)});await tween(.5,t=>{S.bt=.01+t;m.aR=top();m.hp=lerp(.05,.42,t)});S.bt=1.5;for(let i=0;i<9;i++)A.n(.22,.22,R(900,1700),R(300,600),'bandpass',i*.23);await tween(2.2,t=>{m.aR=top();m.hp=.42+.02*sin(tm*5)},t=>t);S.bt=3.1;await tween(.5,t=>{const b=top();m.aR=b.map((v,i)=>lerp(v,[.3,.5,.3][i],t))});S.bt=0;A.s('glass',.6,.8);m.aR=null;
/* it works, under there */
A.t(98,3,.3,'sawtooth',62);A.drone(.3,1);let j=0;await tween(1.5,t=>{m.hr=calm?0:sin(tm*34)*.08*t;m.lean=.25+.15*t;m.aR=[1.5*t,2.05*t,-.35*t];m.aL=[1.45*t,2.1*t,-.3*t];if(floor(t*8)!==j){j=floor(t*8);A.crack()}});Object.assign(m,{f:FC.rip,sk:null,hr:0,acc:[['slick',[.2,.13,.09]]]});A.drone(.03,1.5);await wait(.9);
/* and off come the wrappings */
await camTo(.8,{x:.75,y:1.3,z:-1.05,fov:36,sy:-.06});await tween(4,t=>{m.wrapK=1-t;const w=t*26;m.aL=[1.5+.12*sin(w),2.05+.1*cos(w),-.12+.16*cos(w)];m.aR=[1.35+.12*cos(w),2.0,-.25+.14*sin(w)];m.hr=.07*sin(w*.5);m.lean=lerp(.4,.22,t);if(random()<.14)A.n(.06,.12,2600,1200);track(m,.08)()},t=>t);m.wrapK=0;m.noeyes=0;m.hr=0;A.n(.25,.15,1200,400);
await tween(.9,t=>{m.aL=[lerp(1.6,.3,t),lerp(2.1,.6,t),0];m.aR=[lerp(1.4,.3,t),lerp(2,.6,t),0];m.lean=lerp(.22,.08,t)});m.aL=m.aR=null;A.t(196,3.4,.08,'sine',196);A.t(294,3.4,.05,'sine',294,.5);camTo(2.2,{fov:26});await tween(2,t=>{m.hp=lerp(.42,-.02,t);track(m,.12)()});await wait(1.3);
/* he gets up, and he knows where everything is */
camTo(1.6,{x:-.35,y:1.5,z:-.75,fov:56,sy:0});m.stare=0;m.sr=3;m.pose='stand';await tween(1.2,t=>{m.x=lerp(2.05,1.5,t);m.y=.02*(1-t);track(m,.12)()});await walkP(m,[[1.35,-.3],[1.5,.95],[1.8,1.25]],1.15,track(m,.14));m.yaw=PI/2;m.aR=[1.15,.45,.1];m.aL=[1.15,.45,.1];await wait(.35);A.s('door2',.7,.85)||A.door();await tween(1.1,t=>{S.wd=t;m.aR=[1.15,.45,.1+.35*t];m.aL=[1.15,.45,.1+.35*t]});await wait(.4);
{m.hide=1;const q={x:1.25,y:1.42,z:1.25};Object.assign(cam,{...q,...aim(q,[2.7,1.28,1.25]),fov:58,sy:0});await tween(1.9,t=>cam.fov=lerp(58,48,t));A.n(.5,.3,1500,350,'bandpass');A.n(.4,.2,3200,900,'bandpass',.1);await tween(.6,t=>{S.rc=t},t=>t*t);S.rc=1;await wait(.25)}
/* from the shoes up */
Object.assign(m,{J:null,hide:0,x:1.25,z:.75,yaw:-2.42,y:0,h:1.06,coat:RED,pants:[.075,.065,.065],shirt:[.86,.83,.76],shoes:[.06,.05,.05],cuff:[.88,.85,.78],hat:'topper',hatc:RED,skirt:1,acc:[['hicol',RED.map(v=>v*.8)],['bowt',[.06,.05,.05]]],hold:'cane',ca:0,aR:[.42,.62,.12,0,0,0,1,0],aL:null,lean:0,hp:.12,hr:0,hy:0});
{const f=[sin(m.yaw),cos(m.yaw)],q={x:m.x+f[0]*1.15+.16,y:.16,z:m.z+f[1]*1.15-.12};Object.assign(cam,{...q,...aim(q,[m.x,.14,m.z]),fov:46});A.s('wood1',.9);A.n(.05,.6,1500,300);await wait(1.1);await tween(4.2,t=>{const h=headPos(m),y=lerp(.14,h[1]+.02,t);cam.y=lerp(.16,1.36,t);Object.assign(cam,aim(cam,[m.x,y,m.z]));cam.fov=lerp(46,38,t);m.hp=lerp(.3,-.02,clamp(t*2-1))});await wait(1.1)}
/* back over to you */
{const q={x:-.7,y:1.56,z:-.95};Object.assign(cam,{...q,...aim(q,headPos(m)),fov:50});const d=norm([m.x-q.x,0,m.z-q.z]),tap=()=>{A.n(.04,.55,1700,420);A.s('wood3',.25,1.5)};let go1=1;(async()=>{while(go1&&run===me){tap();await wait(.72)}})();await walkP(m,[[q.x+d[0]*.86,q.z+d[2]*.86]],1.0,track(m,.16));go1=0;m.yaw=atan2(cam.x-m.x,cam.z-m.z);m.stare=1}
await wait(.6);camTo(1.2,{fov:44});await tween(1.2,t=>{m.lean=.3*t;m.hp=-.16*t;m.hr=.07*t;track(m,.15)()});await say(N,'No good deed goes unpunished, my friend.');await wait(.5);
await tween(.7,t=>{m.lean=.3*(1-t);m.hp=-.16*(1-t);m.hr=.07*(1-t);track(m,.15)()});camTo(.6,{fov:60});await tween(.75,t=>{m.aR=[lerp(.42,2.35,t),lerp(.62,.95,t),lerp(.12,.25,t),0,0,0,1,0];m.ca=-3.6*t});await wait(.45);A.n(.16,.7,900,3200,'bandpass');await tween(.13,t=>{m.aR=[lerp(2.35,1.05,t),lerp(.95,.25,t),.05,0,0,0,1,0];m.ca=lerp(-3.6,-1.25,t);m.lean=.2*t},t=>t*t);
$('#fade').style.opacity=1;A.crack();A.n(.35,1.2,420,50);A.t(58,.5,.9,'sine',30);rumble(500,1,1);A.t(2350,5.5,.035,'sine',2330);await wait(.35);A.n(.5,.6,260,50);S.pot=2;S.rip=1;if(!S.cab)S.cab=1;save();await wait(2.9);if(run===me)await comeTo()}
/* you come to where he leaves people */
async function comeTo(){const me=run,[dx,dz]=TOY[0];scn='out';S.quiet=1;S.ff=null;S.si=null;S.sw=0;S.fw=1;Object.assign(real,{...REAL0,J:null,hide:1});rider.hide=1;if(A.c)A.wg.gain.value=.15;S.ff=bkFly(2.2);S.ff.w=0;const f=[sin(-2.2),cos(-2.2)],q={x:dx+f[0]*.8,y:.2,z:dz+f[1]*.8};Object.assign(cam,{...q,...aim(q,[dx,.2,dz]),fov:48,roll:1.25,sx:0,sy:0});A.drone(.05,1);
const L=(a,b,d)=>tween(d,t=>$('#fade').style.opacity=lerp(a,b,t));await L(1,.25,1.5);await L(.25,1,.5);await wait(.7);await L(1,0,1.4);await wait(1.5);const m=[42.95,.15,24.75],a=aim(cam,m),y0=cam.yaw,p0=cam.pitch;await tween(1.7,t=>{cam.yaw=y0+angd(y0,a.yaw)*t;cam.pitch=lerp(p0,a.pitch,t);cam.roll=lerp(1.25,1.0,t)});A.s('beat',1.1);await wait(1.2);
A.n(.4,.2,500,200,'bandpass');const g=flyAt(0),e={x:cam.x,y:1.62,z:cam.z},b=aim(e,g),y1=cam.yaw,p1=cam.pitch;await tween(2.8,t=>{S.ff.w=2*t;cam.y=lerp(.2,1.62,t);cam.roll=1.0*(1-t)+.12*sin(t*PI);cam.yaw=y1+angd(y1,b.yaw)*t;cam.pitch=lerp(p1,b.pitch,t);cam.fov=lerp(48,62,t)});cam.roll=0;if(run!==me)return;S.quiet=0;A.drone(.03,2);cut(0);cap(S.fam===15?'He left me out here with them.':'He left me out here with ... who are these people?',0,5)}
/* one firefly stayed. It takes you back to his door */
const BKZ=fz(4),bkP=v=>{if(v<39){const x=43-v;return[x,fz(min(x,42))+.7*sin(v*.35)]}const z=min(BKZ+v-39,48.7);return[z>47?.7:path(z)+.25*sin(z),z]},BKM=39+48.7-BKZ,bkFly=v=>{const p=bkP(v);return{a:0,on:1,n:0,k:0,l:[0,0,0,0],t:0,w:2,v,x:p[0],y:1.3,z:p[1]}};
function backTick(dt){let q=S.ff;if(S.rip>1){if(!q)S.ff={on:0,n:0,l:[0,0,0,0],w:0};return}if(!q)q=S.ff=bkFly(pl.x>20?3:39);const d=hypot(q.x-pl.x,q.z-pl.z),e=q.v>=BKM&&d<3.4;q.w=clamp(q.w+(e?-dt*1.4:dt),0,3);q.t+=dt;if(!q.c&&q.t>7&&q.w>1){q.c=1;cap('There\'s only the one now.',0,4)}
if(d<6.5&&q.w>1.2)q.v=min(BKM,q.v+dt*(d<4.5?4.6:3.3));const p=bkP(q.v),k=min(1,dt*1.6);q.x=lerp(q.x,p[0],k);q.y=lerp(q.y,1.25+.3*sin(tm*.8),k);q.z=lerp(q.z,p[1],k)}
"""+s[b:]
r("const b=abs(angd(pl.yaw,PI/2));\n/* you have to stand there","const b=abs(angd(pl.yaw,PI/2));\n/* you have to stand there") 
r("function flyTick(dt){const q=S.ff||","function flyTick(dt){if(S.rip){S.fw=lerp(S.fw||0,clamp((pl.x-4.5)/8),min(1,dt*1.5));backTick(dt);return}const q=S.ff||")
s=s.replace("on:()=>S.ff&&S.ff.n>","on:()=>S.rip||S.ff&&S.ff.n>")
# ---- the cabin, after
r("if(to==='out'){S.ff=S.si=null;S.sw=S.fw=0}","if(to==='out'){S.ff=S.si=null;S.sw=S.fw=0}if(to==='cab'){real.hide=S.rip?1:0;S.wd=S.rc=S.rip?1:0;if(S.rip===1){S.rip=2;save()}}")
r("f:()=>go('cab',0,2.1,PI,S.cab?'':'Somebody\\'s breathing in there.')","f:()=>go('cab',0,2.1,PI,S.rip===1?'He\\'s gone.':S.cab?'':'Somebody\\'s breathing in there.')")
r("l:()=>'Look under the cot',f:()=>tinLook()}","l:()=>'Look under the cot',f:()=>S.rip?note(S.tb?'The tin\\'s gone too.':'There\\'s a clean square in the dust. Something used to sit there.'):tinLook()},{x:2.3,z:1.25,r:1.6,l:()=>S.rip?'Look in the closet':'Try the closet',f:()=>S.rip?note('Empty. It smells like cologne.'):(A.lock(),note('Locked.'))},{x:1.7,z:-1.2,r:1.6,l:()=>'Look at the cot',on:()=>S.rip,f:()=>note('Just his wrappings.')}")
r("{x:1.9,z:-1.15,r:2,l:()=>canFeed()","{x:1.9,z:-1.15,r:2,on:()=>!S.rip,l:()=>canFeed()")
# ---- Mr. Sly has heard of him
r("while(1){const L=[];if(S.vq&&!S.pot)","while(1){const L=[];if(S.rip&&!S.aq.rip)L.push(['Who was the man in the cabin?','rip']);if(S.vq&&!S.pot)")
r("if(k==='lit')await q(","""if(k==='rip'){S.quiet=1;const s0=p.smile;await q('What\\'d he look like?',['Red coat. Red hat. Black cane']);await tween(.7,t=>p.smile=lerp(s0,0,t));await wait(1.3);await q('That\\'s '+RIPN+'.');await q('I\\'ve known every kind of bad there is, and I\\'d cross the street from him.');await q('He\\'s got a nice face and nice manners. A family will set him a place at the table. Come morning there\\'s nobody left to clear it.');await q('Thankfully, nobody\\'s seen him in a good long while.');await wait(1.2);await q('Something the matter?',['No']);S.quiet=0;tween(1,t=>p.smile=s0*t)}
if(k==='lit')await q(""")
r("['The bottle and the cabin','Give it to the wrong man.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,pot:1,fam:15,tb:1},()=>go('cab',0,2.1,PI)],","['The bottle and the cabin','Give it to the wrong man.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,pot:1},()=>go('cab',0,2.1,PI)],\n['Ask Mr. Sly about him','The man in the cabin got away.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,pot:2,rip:2},()=>go('cel',0,1.6,PI)],")
r("const ACC={\n","const ACC={\nslick:(p,t,hd,k)=>{if(p.wrapK>.72)return;draw(MS.ball,'fur',mul(hd,T(0,.062,-.026),Sc(.1165,.118,.121)),k);draw(MS.ball,'fur',mul(hd,T(-.03,.142,.058),RZ(.22),RX(.35),Sc(.082,.034,.056)),k.map(v=>v*1.25));draw(MS.ball,'fur',mul(hd,T(.058,.128,.052),RZ(-.75),RX(.3),Sc(.045,.028,.05)),k);for(const q of[-1,1])draw(MS.ball,'fur',mul(hd,T(q*.112,.03,.022),Sc(.012,.045,.022)),k)},\n")
r("if(scn==='cab')li.push([-1.9,1.2,1.1,4.6,1.5*fl,1.1*fl,.55*fl]","if(scn==='cab')li.push(...(S.wd>0?[[1.2,1.9,.9,3.1,1.05*fl,.78*fl,.45*fl]]:[]),[-1.9,1.2,1.1,4.6,1.5*fl,1.1*fl,.55*fl]")
open(p,'w').write(s)
