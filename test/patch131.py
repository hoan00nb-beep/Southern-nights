p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# an arm that's given a short pose never loses the rest of itself
rep("arm8=a=>a.length>7?a:REST.map((v,i)=>a[i]??v)","arm8=a=>a.length>7?a.some(v=>v!==v)?a.map((v,i)=>v===v?v:REST[i]):a:REST.map((v,i)=>a[i]===a[i]?a[i]??v:v)")
rep("D.aR=a1.map((v,i)=>lerp(v,[.25,.75,.12][i],t))});D.dead=1","D.aR=a1.map((v,i)=>lerp(v,DLA[i],t))});D.dead=1")
rep("WNT=-.9;const SLZ","WNT=-.9,DLA=[.25,.75,.12,0,.06,0,.34,0];const SLZ")

# ---------- tiny dot eyes ----------
rep("if(p.hat)dr(MS[p.hat],'cloth',mul(hd,","dots(p,hd);if(p.hat)dr(MS[p.hat],'cloth',mul(hd,")
rep("const RIPN='Crimson Jack'","""/* eyes: two tiny black dots. Him, Nobody, and anybody without a face go without. Nobody gets his when he gets his own face. You can't see the doctor's when the light's on his glasses */
let SLYE=0;const noDot=p=>p===rider||p===MP[4]&&!S.sv||p.noeyes||p.specs&&p.lens>.45||p.f===FC.raw||p===kell&&p.f===KF[1]&&!SLYE,
dots=(p,hd)=>{if(noDot(p))return;const f=p.f,o=xf(hd,[0,.01,0]),D=hypot(cam.x-o[0],cam.y-o[1],cam.z-o[2]),g=.0048*clamp(D/2.6,1,2.3),k=p.dt_??=random()*9,sh=p.blink||p.dead||p===MP[4]&&S.peel>0||(tm+k)%(3.4+k*.3)<.13,X=[hd[0],hd[1],hd[2]],Y=[hd[4],hd[5],hd[6]],Z=[hd[8],hd[9],hd[10]],L=p.look||(p.stare?[cam.x,cam.y,cam.z]:null);let gx=0,gy=0;
if(L&&!sh){const d=norm(sub(L,o)),u=v=>{const n=norm(v);return d[0]*n[0]+d[1]*n[1]+d[2]*n[2]};if(u(Z)>.2){gx=clamp(u(X),-.6,.6)*.0085;gy=clamp(u(Y),-.6,.6)*.006}}
for(const q of[-1,1]){const ex=f.rx*.365+q*gx,ey=(p.specs?f.eyes[0][1]-.003:.012)+gy,z=f.rz*sqrt(max(.1,1-(ex/f.rx)**2-(ey/f.ry)**2)),M=mul(hd,T(q*ex,ey,z),RY(q*atan2(ex/f.rx**2,z/f.rz**2)),RX(-.05),T(0,0,.001));draw(MS.ball,'white',sh?mul(M,Sc(g*2,g*.3,g*.7)):mul(M,Sc(g,g,g*.8)),[.014,.011,.012])}};
const RIPN='Crimson Jack'""")
# ---------- Nobody stays out at the cabin ----------
rep("const canGive=()=>S.nm!==1&&S.pot===1&&!S.sv&&!S.conf,nobOut=()=>canGive()&&(!S.hp||S.nh>0);","""const canGive=()=>S.nm!==1&&S.pot===1&&!S.sv&&!S.conf,atCab=()=>S.nm!==1&&!S.sv&&!S.conf&&(S.cab>0||canGive()),
/* he's out here with him from now on. He gets up when you talk to him, and he sits back down after */
cabUp=async n=>{const yc=()=>atan2(pl.x-n.x,pl.z-n.z),up=n.pose!=='sit';if(!up){n.aR=[1.18,.62,.02,0,0,0,.8,0];await tween(.35,t=>n.lean=.22-.2*t)}{const h=clamp(angd(n.yaw,yc()),-1.35,1.35);await tween(.55,t=>n.hy=h*t)}if(!up){S.cup=0;A.s('glass',.6,.9);n.sr=5;n.pose='stand';n.aR=n.aL=null}n.stare=1;const y0=n.yaw,h0=n.hy,x0=n.x,z0=n.z,p0=n.hp,l0=n.lean,X=up?x0:1.0,Z=up?z0:-.6;await tween(.75,t=>{n.yaw=y0+angd(y0,yc())*t;n.hy=h0*(1-t);n.x=lerp(x0,X,t);n.z=lerp(z0,Z,t);n.hp=p0*(1-t);n.lean=lerp(l0,.02,t)});n.sr=0},
cabSit=async n=>{const y0=n.yaw,x0=n.x,z0=n.z,h0=n.hp,r=S.rip;n.stare=0;n.look=null;n.scr=0;n.hr=0;n.aR=n.aL=null;if(r){await tween(.8,t=>{n.yaw=y0+angd(y0,NRIP.yaw)*t;n.hp=lerp(h0,NRIP.hp,t)});return}n.sr=5;await tween(.7,t=>{n.yaw=y0+angd(y0,PI/2+.2)*t;n.x=lerp(x0,1.22,t);n.z=lerp(z0,-.98,t);n.hp=h0*(1-t)});n.pose='sit';await tween(.7,t=>{n.lean=.22*t;n.hp=.18*t});S.cup=1;n.aR=[1.18,.62,.02,0,0,0,.8,0];n.aL=[.92,1.15,.02];n.sr=0},NRIP={x:1.15,z:-.75,yaw:PI/2+.25,hp:.34};
const cabEnd=async(me,n)=>{if(run!==me||S.chase||scn!=='cab'||n.hide)return;S.quiet=0;await cabSit(n);if(run===me)S.nd=0};
async function cabTalk(){const n=MP[4],me=run;S.nd=1;cut(1);await cabUp(n);if(run!==me)return;await faceoff(n);await cabEnd(me,n)}
/* he got his name back while he was sitting out here */
async function nobName(){const me=run,n=MP[4];await go('cab',0,2.1,PI,'');if(run!==me)return;S.nd=1;cut(1);S.quiet=1;S.hz=2;save();const c={x:-.05,y:1.5,z:1.7};await camTo(1.1,{...c,...aim(c,S.rip?headPos(n):[1.6,1.0,-1.05]),fov:42});A.t(196,2.4,.09,'sine',196);A.t(294,2.4,.06,'sine',294,.5);await wait(1.2);await cabUp(n);await camTo(.6,{...aim(cam,headPos(n)),fov:36,sy:-.12});await wait(.5);await say(n.name,'I remember.');A.drone(.25,2);await say(n.name,'What did you do? I gave that name away on purpose.');await tween(.35,t=>n.hy=1.05*t);await wait(.7);await tween(.3,t=>n.hy=lerp(1.05,-.8,t));await wait(.45);await tween(.3,t=>n.hy=-.8*(1-t));
await say(n.name,'I had your job once. He couldn\\'t find me as long as I was nobody. Now he can.');if(S.hp===1&&S.pot!==2){await say(n.name,'You said you\\'d help me. So hurry.');A.drone(0,.5);cam.sy=0;await back(.5);cut(0);await cabEnd(me,n);return}
await say(n.name,S.rip?'And you let him walk right out of here. So you know what I am.':'And you\\'ve been out here before. So you know what I am.');await confront();await cabEnd(me,n)}""")
a=s.index("/* he won't touch it in here */");b=s.index("/* ============ following Nobody ============ */");s=s[:a]+s[b:]
rep("S.nc=1;S.cup=1;Object.assign(real,{J:null,pose:'sit',x:2.05,z:-1.15,y:.02,yaw:-PI/2,wrapK:1,noeyes:1,hp:-.12,lean:.12,hr:0,stare:0,aR:null,aL:null})}","S.nc=1;S.cup=1;if(S.rip){S.cup=0;Object.assign(n,{...NRIP,pose:'stand',lean:.05,aR:null,aL:null});return}Object.assign(real,{J:null,pose:'sit',x:2.05,z:-1.15,y:.02,yaw:-PI/2,wrapK:1,noeyes:1,hp:-.12,lean:.12,hr:0,stare:0,aR:null,aL:null})}")
rep("S.nc=0;if(S.tl===1&&!S.cab||canGive())setNob()}","S.nc=S.nd=0;if(S.tl===1&&!S.cab||canGive()||atCab()&&S.nb){setNob();if(S.nb&&S.cab&&!canGive()&&t===''&&S.hz!==1)t=S.rip?'Nobody\\'s still here.':'Nobody\\'s sitting with him.'}}if(to==='town'&&S.cab)S.nb=1;")
rep("(S.conf||S.tl===1&&!S.cab||nobOut())","(S.conf||S.tl===1&&!S.cab||atCab())")
rep("(MP[4].hide=S.conf||nobOut()?1:0,wakeUp())","(MP[4].hide=!S.sv&&(S.conf||atCab())?1:0,wakeUp())")
rep("S.tl===1&&!S.cab||canGive()?nobCab():go('cab',0,2.1,PI,","S.tl===1&&!S.cab||canGive()?nobCab():S.hz===1&&atCab()&&S.nb?nobName():go('cab',0,2.1,PI,")
rep("l:()=>m===MP[4]&&canGive()?'Give him the bottle':'Talk to '","l:()=>'Talk to '")
rep("f:()=>m===MP[4]&&canGive()?notHere():m===MP[4]&&S.cab","f:()=>m===MP[4]&&S.cab")
rep("cab:[{x:1.9,z:-.28,r:1.7,","cab:[{get x(){return MP[4].x},get z(){return MP[4].z},r:1.7,l:()=>MP[4].known||S.said.name||S.cab?'Talk to Nobody':'Talk to him',on:()=>S.nc&&!S.nd&&!MP[4].hide,f:cabTalk},{x:1.9,z:-.28,r:1.7,")
rep(":S.cab?note(S.conf?'He writes,",":S.nc?note('He won\\'t write anything with Nobody sitting there.'):S.cab?note(S.conf?'He writes,")
rep("if(/sal|bsh|hall|doc|cel|dep/.test(scn))for(const p of scn==='sal'?","if(/sal|bsh|hall|doc|cel|dep|cab/.test(scn))for(const p of scn==='cab'?S.nc?[MP[4]]:[]:scn==='sal'?")
rep("await say(n.name,ok&&S.nh?'Let me see it.':'What\\'s that in your pocket?');","await say(n.name,ok?'You found something. Let me see it.':'What\\'s that in your pocket?');")
rep("nh:S.nh,","nb:S.nb,")
# old saves start in town, so he's had time to walk back out there
rep("if(S.sv)ownFace(S.sv);if(S.pen&&!S.slept)","if(S.sv)ownFace(S.sv);if(S.cab)S.nb=1;if(S.pen&&!S.slept)")
# he only sits back down on his own feet when he's in the saloon
rep("if(n.z>1)walkP(n,[[-3.1,-.7]","if(scn==='sal'&&n.z>1)walkP(n,[[-3.1,-.7]")
# the deputy
rep("Then what\\'s that sitting down at the bar?","Then what\\'s been sitting down at the bar?")
# what you know
rep("if(S.pot&&S.nh)return scn==='sal'?'Nobody\\'s not in his spot.':'I bet I know where Nobody is.';if(S.pot)return scn==='sal'?'Nobody\\'s waiting on this.':'I ought to get this to Nobody.';","if(S.pot)return scn==='sal'?'Nobody\\'s not in his spot.':'I bet I know where Nobody is.';")
rep("const out=S.debt&&!S.conf?S.cab?'Nobody was always scratching at his neck.':","const out=S.debt&&!S.conf?S.cab?'I bet I know where Nobody is.':")
rep("sal:()=>S.cab&&!S.conf&&!S.sv&&(S.debt||S.rump===2)?'Nobody keeps scratching at his neck.':","sal:()=>S.cab&&!S.conf&&!S.sv&&(S.debt||S.rump===2)?'Nobody\\'s not in his spot.':")
rep("cab:()=>S.cab?'I need to get back to town.':","cab:()=>S.cab?S.nc&&(S.debt||S.rump===2)?'Nobody\\'s always scratching at his neck.':'I need to get back to town.':")
rep(":canGive()?'There\\'s a light on out there.':S.cab?'I need to get back to town.':cabOK()",":canGive()||atCab()&&S.nb&&(S.debt||S.rump===2||S.hp===1&&S.pot===2)?'There\\'s a light on out there.':S.cab?'I need to get back to town.':cabOK()")
rep("return['I gave the bottle away. Nobody\\'s still waiting on it.','Nobody\\'s still waiting on me.'];if(S.pot)return S.nh?['Nobody wouldn\\'t take the bottle in the saloon. He left for the cabin, south past the gate.','I bet I know where Nobody is.']:['I\\'ve got the bottle. Take it to Nobody.','I ought to get this to Nobody.'];","return['I gave the bottle away. Nobody\\'s still waiting on it, out at the cabin.','Nobody\\'s still waiting on me.'];if(S.pot)return['I\\'ve got the bottle. Nobody\\'s out at the cabin, south past the gate. Take it to him.','I bet I know where Nobody is.'];")
rep("['Nobody wears other people\\'s faces. Go ask him about his neck.','Nobody was always scratching at his neck.']","['Nobody wears other people\\'s faces. He\\'s out at the cabin. Go ask him about his neck.','I bet I know where Nobody is.']")
# skips
rep("""['Nobody\\'s bottle','He asked you for help, and you found something. He won\\'t take it here.',""","""['Nobody\\'s bottle','He asked you for help, and you found something.',""")
rep("rump:2,jn:1,board:1,cab:1,hp:1,hd:1,pot:1},()=>go('sal',0,4.6,PI)]","rump:2,jn:1,board:1,cab:1,hp:1,hd:1,pot:1},()=>go('out',0,OZ-2.2,0)]")
rep("""['Nobody\\'s stitches','Back from the cabin. Go ask about his neck.',""","""['Nobody\\'s stitches','He\\'s out at the cabin. Go ask about his neck.',""")
rep("rump:2,jn:1,debt:1,board:1,cab:1},()=>go('sal',0,4.6,PI)]","rump:2,jn:1,debt:1,board:1,cab:1},()=>go('out',0,OZ-2.2,0)]")
rep("[28,'Offer Nobody the bottle in the saloon']","[28,'Bring Nobody the bottle']")
rep("[29,'Ask Nobody about his stitches']","[29,'Ask Nobody about his stitches, or run from him']")
# ---------- he runs you down in the woods ----------
a=s.index("async function startChase(){");b=s.index("/* out the doors, one look back */");
s=s[:a]+"""async function startChase(){const n=MP[4];cut(1);scn='out';S.tail=S.ff=S.si=S.wx=null;S.sw=S.fw=0;S.nc=S.nd=0;S.chase=1;S.go2=0;S.quiet=1;S.ct=0;S.cz=OZ;S.lost=0;hud();if(A.c)A.wg.gain.value=.15;Object.assign(n,{J:null,rawh:1,hglv:null,cw:1,x:0,z:OZ-.85,y:0,h:1.1,tip:0,fl:null,yaw:PI,pose:'stand',gape:.1,mo:1,smile:1.35,aR:null,aL:null,stare:1,hp:0,hr:.34,lean:0,walk:0,hide:0,still:0,sr:0,scr:0});
"""+s[b:]
a=s.index("/* out the doors, one look back */");b=s.index("function chase(dt){")
s=s[:a]+"""/* out the door, one look back */
const X=path(OZ-4.4),Z=OZ-4.4,Y=atan2(path(Z-4)-X,-4),y0=atan2(-X,Z*0+3.5);Object.assign(cam,{x:X,z:Z,y:1.62,yaw:y0,pitch:.02,roll:0,fov:52,sx:0,sy:0});A.drone(.35,.2);laugh(12,240);const lk=()=>{n.gape=.1+.1*abs(sin(tm*21));n.hr=.34*(calm?1:sin(tm*5))};fade(0,.25);await tween(1.7,t=>{lk();cam.fov=lerp(52,44,t)},t=>t);
await tween(.55,t=>{lk();cam.yaw=y0+angd(y0,Y)*t;cam.pitch=.02*(1-t);cam.fov=lerp(44,66,t)});Object.assign(cam,{yaw:Y,pitch:0,fov:66});cut(0);cap('I need to get back to town.',0,3)}
"""+s[b:]
rep("/* quick while he's far off, no faster than you once he's on your heels */\nconst sp=clamp(3.5+(d-2)*.6,3.5,8.6);n.yaw+=angd(n.yaw,atan2(pl.x-n.x,pl.z-n.z))*min(1,dt*7);","""/* quick while he's far off, no faster than you once he's on your heels. The road's the only way out: leave it, or turn around, and he's got you */
S.cz=min(S.cz,pl.z);const off=pl.z<OZ-5&&abs(pl.x-path(pl.z))>3.3||pl.z>S.cz+2.2;if(off&&!S.lost){S.lost=1;cap('I can\\'t lose the road.',0,2.4)}else if(!off)S.lost=0;
const sp=off?8.4:clamp(3.5+(d-2)*.6,3.5,8.6),on=!off&&n.z>pl.z+4.5,tx=on?path(n.z-2.5):pl.x,tz=on?n.z-2.5:pl.z;n.yaw+=angd(n.yaw,atan2(tx-n.x,tz-n.z))*min(1,dt*7);""")
rep("if(d<.95){caught();return}if(pl.z>12.9)hunted()}","if(d<.95){caught();return}if(pl.z<-.9)hunted()}")
rep("function outTick(dt){if(pl.z<-.9)","function outTick(dt){if(S.chase){chase(dt);return}if(pl.z<-.9)")
rep("if(S.tail&&!MP[4].hide){person(MP[4])","if((S.tail||S.chase)&&!MP[4].hide){person(MP[4])")
rep("for(const u of USE[scn]){if(u.on&&!u.on())continue;","for(const u of USE[scn]){if(S.chase&&scn==='out'&&u.z!==OZ-.1||u.on&&!u.on())continue;")
# the judge, on the town side
a=s.index("/* the judge has been waiting behind the fence */");b=s.index("/* the smile first. He takes his time with it */")
s=s[:a]+"""/* the judge has been waiting on the town side of that fence */
async function hunted(){cut(1);cap('');shake=0;const n=MP[4],j=rider,tall=innerHeight>innerWidth,F=v=>tall?v+14:v;await fade(1,.12);scn='town';hud();if(A.c)A.wg.gain.value=.12;S.lit=1;Object.assign(n,{J:null,walk:1,x:.1,z:29,yaw:PI,gape:.2,hr:0});Object.assign(j,{J:null,hide:0,x:5.6,y:0,z:15.9,yaw:-PI/2,pose:'stand',smile:.2,mo:0,gape:0,hold:'lantern',aR:[.75,1.2,0],aL:null,lean:0,hp:.1,hr:0,walk:0,stare:1,still:0});
/* in through the gate, and you look back, because you can't help it */
Object.assign(cam,{x:.1,z:20.6,y:1.62,yaw:PI,pitch:0,roll:0,fov:66,sx:0,sy:0});fade(0,.2);const nr=()=>{n.z=max(21.2,n.z-3.1*dtNow);n.ph+=dtNow*9;n.walk=n.z>21.3?1:0;n.gape=.2+.1*sin(tm*11)};let st=0;await tween(1.25,t=>{nr();cam.z=lerp(20.6,15.5,t);cam.y=1.62+(calm?0:.05*abs(sin(t*9)));const f=floor(t*4.4);if(f!==st){st=f;A.step(.5)}},t=>t*(1.6-.6*t));
await tween(.45,t=>{nr();cam.yaw=PI-PI*t;cam.fov=lerp(66,50,t)});await tween(1.3,nr,t=>t);A.bell();A.drone(.12,.2);
/* he steps out from behind it */
const jh=()=>aim(cam,headPos(j));await Promise.all([camTo(.7,{...jh(),fov:F(54)}),walkP(j,[[4.4,15.75]],1.75)]);await walkP(j,[[1.95,15.35]],1.75,()=>{nr();const a=jh();cam.yaw+=angd(cam.yaw,a.yaw)*.2;cam.pitch+=(a.pitch-cam.pitch)*.2});j.yaw=atan2(cam.x-j.x,cam.z-j.z);await camTo(.45,{...jh(),fov:F(46)});await wait(.7);await say(j.name,'Step aside.');
const s=-1,o={x:.2+s*1.75,z:23.8,y:1.5};await fade(1,.18);Object.assign(j,{x:.7,z:15.2,yaw:0});Object.assign(n,{z:21.6,x:.2,yaw:PI,walk:0,gape:0,mo:.2,smile:.2,hr:0,lean:0,aR:null,aL:null,look:null});Object.assign(cam,{...o,...aim(o,[.2,1.45,19]),fov:F(52),sx:0,sy:0,roll:0});fade(0,.3);const mid=(k=.5)=>()=>{const h=headPos(j),q=headPos(n),a=aim(cam,[lerp(h[0],q[0],k),lerp(h[1],q[1],k)-.35,lerp(h[2],q[2],k)]);cam.yaw+=angd(cam.yaw,a.yaw)*.3;cam.pitch+=(a.pitch-cam.pitch)*.3};
tween(1.6,t=>{n.z=lerp(n.z,20.9,.1);n.yaw+=angd(n.yaw,PI)*.15});await walkP(j,[[.2,17.5]],1.5,mid());j.yaw=0;await tween(.6,mid(),t=>t);j.still=1;n.aR=[1.3,1.6,.2];n.aL=[1.3,1.6,.2];
"""+s[b:]
rep("{const c={x:.2-s*.3,y:1.62,z:12.35};","{const c={x:.2-s*.3,y:1.62,z:19.25};")
rep("Object.assign(cam,{...o,...aim(o,[.2,1.4,12.2]),fov:52});await tween(.55","Object.assign(cam,{...o,...aim(o,[.2,1.4,19]),fov:F(52)});await tween(.55")
rep("const g=j.hand||[.2,1.5,13.6];","const g=j.hand||[.2,1.5,18];")
rep("n.x=nx+(calm?0:sin(tm*6.5)*.24*t);n.z=nz-.2*t+sin(tm*4.1)*.12;","n.x=nx+(calm?0:sin(tm*6.5)*.24*t);n.z=nz+.2*t+sin(tm*4.1)*.12;")
rep("n.aR=[.4,.6,.3];n.aL=[.4,.6,.3];const y0=n.yaw;await fall(n,'face',{k:.85,on:(j,t,w)=>{n.gape=.35*(1-w);char(.8+.2*w);","n.aR=[.4,.6,.3];n.aL=[.4,.6,.3];{const y0=n.yaw,d=angd(y0,PI);await tween(.3,t=>{n.yaw=y0+d*t;S.fire.x=n.x;S.fire.z=n.z;pop()})}await fall(n,'face',{k:.85,on:(j,t,w)=>{n.gape=.35*(1-w);char(.8+.2*w);")
rep("/* he watches it burn, and then he looks at you */\nj.still=0;const jy=j.yaw,","/* he watches it burn, and then he looks at you */\n{const c={x:-.95,y:1.62,z:14.3},h=headPos(j);Object.assign(cam,{...c,...aim(c,[h[0],h[1]-.2,h[2]]),fov:F(50)})}await tween(1.5,()=>pop(),t=>t);j.still=0;const jy=j.yaw,")
rep("unburn();n.hide=1;await wait(1.6);Object.assign(j,{hide:1,aR:null,hr:0,still:0,gape:0,mo:0,smile:.1,hs:1.14,lean:0,y:0});Object.assign(pl,{x:0,z:9,yaw:PI,pitch:0});Object.assign(cam,{x:0,z:9,","unburn();n.hide=1;await wait(1.6);Object.assign(j,{hide:1,aR:null,hr:0,still:0,gape:0,mo:0,smile:.1,hs:1.14,lean:0,y:0});Object.assign(pl,{x:-.6,z:12.6,yaw:PI,pitch:0});Object.assign(cam,{x:-.6,z:12.6,")
# what's left of him: you see it through the gate, and you walk past it on the road
rep("if(S.conf&&!S.chase){const[x,z]=S.burnt||[.2,10.2];draw(","if(S.conf&&!S.chase)scar(...(S.burnt||[.2,20]))}\nfunction scar(x,z){draw(")
rep("i%3?0:.5+.4*sin(tm*2+i))}}}","i%3?0:.5+.4*sin(tm*2+i))}}")
rep("swDraw();flyDraw();hezDraw();","swDraw();flyDraw();hezDraw();if(S.conf&&!S.chase)scar(path(5)+.2,4.6);")

# ---------- the first time you talk to Nobody ----------
rep("t:['Hello. Which one of us are you talking to?','He asks everybody the same question. It doesn\\'t much matter what you tell him.','He doesn\\'t care what Oscar is. He just needs somebody to say it out loud. Then he\\'s allowed.']","t:['No face and no name. No face and no name.']")
rep("await tellNext(m,m.k,m.t);m.yaw=y0;m.stare=0;","if(m===MP[4]){await noFace(m);m.yaw=y0;m.stare=0;await back(.35);cut(0);return}\nawait tellNext(m,m.k,m.t);m.yaw=y0;m.stare=0;")
rep("async function tellNext(m,k,t){","""/* he's holding on to himself, and he can't keep still, and that's all there is to him */
async function noFace(n){let on=1;n.known=1;n.stare=0;n.scr=0;n.look=null;const w=tm;void tween(90,()=>{if(!on)return;const k=min(1,(tm-w)*2.2),s=calm?0:1;{const H=bodyM(n).hd,q=(e,w)=>{const a=rch(n,xf(H,[e*.118,-.075+s*.004*sin(tm*w),.075]),e,.42);return[lerp(.1,a[0],k)+s*.02*sin(tm*w),lerp(.25,a[1],k)+s*.02*sin(tm*w*.9),a[2]*k,a[3]*k,0,0,.24,0]};n.aR=q(-1,31);n.aL=q(1,28)}n.hr=s*.028*sin(tm*24)*k;n.hp=(.26+s*.016*sin(tm*37))*k;n.hy=s*.03*sin(tm*19)*k;n.lean=(.07+s*.007*sin(tm*41))*k},t=>t);await wait(.7);await say(n.name,n.t[0]);S.said[n.k]=1;save();on=0;tw=tw.filter(q=>q.d!==90);n.aR=n.aL=null;const a=[n.hp,n.lean];await tween(.35,t=>{n.hp=a[0]*(1-t);n.lean=a[1]*(1-t);n.hr=n.hy=0})}
async function tellNext(m,k,t){""")
# the very top of the sky is the same color as the rest of it
rep("gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);","{const k=scn==='town'&&!S.fin?dark:0;gl.clearColor(.085*k,.028*k,.042*k,1)}gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);")

# ---------- give it to the wrong man, and Nobody's waiting where you wake up ----------
rep("cam.roll=0;if(run!==me)return;S.quiet=0;A.drone(.03,2);cut(0);cap(S.fam===15?'He left me out here with them.'","cam.roll=0;if(run!==me)return;if(!S.conf&&!S.sv){await famShort();if(run===me)await clrNob();return}S.quiet=0;A.drone(.03,2);cut(0);cap(S.fam===15?'He left me out here with them.'")
rep("/* one firefly stayed. It takes you back to his door */","""/* who they are, if you hadn't found them already, and who did it */
async function famShort(){const see=async(c,a,f,d)=>{const C={x:c[0],y:c[1],z:c[2]};await camTo(d,{...C,...aim(C,a),fov:f,sy:-.14})},knew=S.fam===15;if(S.ff)S.ff.w=3;A.drone(.12,2);
await see([42.2,1.5,22.4],[43.7,.15,24.4],54,1.5);await wait(.5);await say('',knew?'He left me out here with them.':'He left me out here with ... who are these people?');
if(!knew){A.s('beat',1);await see([42,1.05,22.8],[43.1,.15,23.5],40,1.2);await wait(.9);A.s('beat',1.1);await see([42.1,1.25,23.5],[43,.14,24.55],44,1.2);await wait(.9);S.fam=15;S.fs=1;save();await see([40.6,1.85,22.3],[44.1,.2,24.8],56,1.6);await wait(.4);await say('','A whole family. Somebody took a little something from every one of them.');if(S.tb)await say('','It\\'s all in the tin under that man\\'s cot.')}
A.s('sting',.5);await say('','It was him. The man in the bandages.');await wait(.4)}
/* he ran out of that cabin, but he didn't go far */
async function clrNob(){const me=run,n=MP[4],tall=innerHeight>innerWidth,F=v=>tall?v+12:v,P={x:42.4,y:1.62,z:22.9},N=[45.1,18.9];cut(1);scn='out';S.quiet=1;S.clr=1;S.fw=1;S.sw=0;S.tail=null;S.wx=null;if(!S.ff)S.ff=bkFly(2.2);S.ff.w=3;goHome(n);const ty=()=>atan2(cam.x-n.x,cam.z-n.z);Object.assign(n,{J:null,hide:0,x:N[0],y:0,z:N[1],yaw:atan2(P.x-N[0],P.z-N[1]),pose:'stand',f:FC.raw,h:1.1,tip:0,fl:null,rawh:1,hglv:null,seam:0,open:0,cw:1,mo:0,gape:0,smile:.12,es:.0175,eem:.7,hr:0,hp:.2,hy:0,lean:.06,stare:1,look:null,aR:[.06,.2,.12],aL:[.06,.2,.12],walk:0,scr:0,sr:0});S.peel=0;
const lt=()=>{const d=hypot(cam.x-n.x,cam.z-n.z)||1,e=min(1.3,d*.5)/d;S.hugL=[lerp(n.x,cam.x,e)+.3,2.0,lerp(n.z,cam.z,e),4.4,1.15,.82,.6]};await camTo(.6,{...P,yaw:cam.yaw,pitch:-.05,fov:F(56),sy:0});A.n(.035,.6,2600,500);A.n(.06,.35,900,200,'bandpass',.07);await wait(.8);lt();
/* you hear him before you see him */
await camTo(1.0,{...aim(P,headPos(n)),fov:F(44)});A.s('sting',.6);A.drone(.3,.4);rumble(300,.5,.6);await wait(1.2);await walkP(n,[[lerp(N[0],P.x,.3),lerp(N[1],P.z,.3)]],1.0,()=>{lt();track(n,.14)()});
/* he points, and you look */
const BD=[44.2,.2,24.9],bd=()=>rch(n,[BD[0],1.0,BD[2]],n.x<BD[0]?1:-1,.35),y0=n.yaw,yb=y0+angd(y0,atan2(BD[0]-n.x,BD[2]-n.z))*.45;await tween(.6,t=>{const a=rch(n,[BD[0],1.0,BD[2]],1,.3);n.aL=[a[0]*t,a[1]*t,a[2]*t,a[3]*t,0,0,.75,1];n.yaw=lerp(y0,yb,t);track(n,.1)()});await say(VIS,'Look at the bodies.');
{const c0={yaw:cam.yaw,pitch:cam.pitch,fov:cam.fov};await camTo(.9,{...aim(P,[43.7,.2,24.9]),fov:F(56)});A.s('beat',1.1);await wait(1.1);n.aL=[.06,.2,.12];await camTo(.7,{...aim(P,headPos(n)),fov:F(42)})}
await tween(.4,t=>{n.yaw=lerp(yb,atan2(P.x-n.x,P.z-n.z),t);n.hp=lerp(.2,-.05,t);track(n,.14)()});await say(VIS,'You just let that guy go.');
await walkP(n,[[lerp(N[0],P.x,.52),lerp(N[1],P.z,.52)]],.9,()=>{lt();track(n,.16)()});await tween(.8,t=>{n.lean=.06+.16*t;n.hr=.16*t;track(n,.14)()});await say(VIS,'This is your fault.');await wait(.5);
await tween(.6,t=>{n.smile=lerp(.12,1.35,t);n.mo=t;n.lean=lerp(.22,.05,t);track(n,.14)()});await cackle(1.7,n);n.gape=0;n.hp=0;const f0=cam.fov;await tween(1,t=>{n.hr=.34*t;cam.fov=lerp(f0,F(34),t);track(n,.2)()});await say(VIS,'You better run.');laugh(9,250);await tween(.35,t=>{n.mo=1;n.gape=.18*t;dark=1-t;track(n,.3)()});$('#fade').style.opacity=1;dark=1;await wait(.35);if(run===me)await startChase(1)}
/* one firefly stayed. It takes you back to his door */""")
rep("async function startChase(){const n=MP[4];cut(1);scn='out';S.tail=S.ff=S.si=S.wx=null;S.sw=S.fw=0;","async function startChase(clr){const n=MP[4];cut(1);scn='out';S.clr=clr?1:0;S.hugL=S.tail=S.si=S.wx=null;S.ff=clr?bkFly(7.6):null;S.sw=0;S.fw=clr?1:0;S.cx=99;")
rep("/* out the door, one look back */\nconst X=path(OZ-4.4),Z=OZ-4.4,Y=atan2(path(Z-4)-X,-4),y0=atan2(-X,Z*0+3.5);","/* out the door, one look back */\nif(clr)Object.assign(n,{x:44.3,z:19.6,yaw:atan2(41.9-44.3,22.2-19.6)});const X=clr?41.9:path(OZ-4.4),Z=clr?22.2:OZ-4.4,Y=clr?atan2(37-X,fz(37)-Z):atan2(path(Z-4)-X,-4),y0=atan2(n.x-X,n.z-Z);")
rep("S.cz=min(S.cz,pl.z);const off=pl.z<OZ-5&&abs(pl.x-path(pl.z))>3.3||pl.z>S.cz+2.2;if(off&&!S.lost){S.lost=1;cap('I can\\'t lose the road.',0,2.4)}","""const CL=S.clr===1&&pl.x>4.6;if(S.clr){S.fw=lerp(S.fw||0,clamp((pl.x-4.5)/8),min(1,dt*1.5));const q=S.ff;if(q){const g=pl.x>4?43-pl.x:39+max(0,BKZ-pl.z),e=39+BKZ-1;q.v=min(e,max(q.v,g+6.5));q.w=3;q.on=1;const v=q.v,z=v<39?0:BKZ-(v-39),p=v<39?bkP(v):[path(z),z],k=min(1,dt*6);q.x=lerp(q.x,p[0],k);q.y=lerp(q.y,1.35+.2*sin(tm*1.3),k);q.z=lerp(q.z,p[1],k)}}
if(CL)S.cx=min(S.cx,pl.x);else{if(S.clr===1){S.clr=2;S.cz=pl.z+.8}S.cz=min(S.cz,pl.z)}
const off=CL?hypot(pl.x-FCX,pl.z-FCZ)>7.3&&abs(pl.z-fz(pl.x))>3.4||pl.x>S.cx+3:pl.z<OZ-5&&abs(pl.x-path(pl.z))>3.3&&!(S.clr&&pl.x>0&&pl.x<5&&abs(pl.z-BKZ)<4)||pl.z>S.cz+2.2;if(off&&!S.lost){S.lost=1;cap(CL?'I have to get back to the road.':'I can\\'t lose the road.',0,2.4)}""")
rep("on=!off&&n.z>pl.z+4.5,tx=on?path(n.z-2.5):pl.x,tz=on?n.z-2.5:pl.z;","tr=!off&&S.clr&&n.x>5&&pl.x<n.x-4.5,on=!off&&n.z>pl.z+4.5,tx=tr?n.x-2.5:on?path(n.z-2.5):pl.x,tz=tr?fz(n.x-2.5):on?n.z-2.5:pl.z;")
rep("if((S.tail||S.chase)&&!MP[4].hide)","if((S.tail||S.chase||S.clr)&&!MP[4].hide)")
rep("S.te?[osc,MP[4]]:S.chase||S.tw||S.tail?[MP[4]]","S.te?[osc,MP[4]]:S.chase||S.tw||S.tail||S.clr?[MP[4]]")
rep("S.conf=1;S.chase=0;save();","S.conf=1;S.chase=S.clr=0;S.ff=null;if(S.rip===1)S.rip=2;save();")
# get caught out there, and you wake up out there
rep(":f==='face'&&S.tail?'Follow him again'",":f==='face'&&S.tail?'Follow him again':f==='face'&&S.clr?'Wake back up'")
rep("go('out',0,.6,0,'There he is.')}:again0;","go('out',0,.6,0,'There he is.')}:f==='face'&&S.clr?()=>{$('#again').onclick=again0;resume();$('#fade').style.opacity=1;tw=[];scn='out';rider.hide=1;fade(0,1.2);void clrNob()}:again0;")

rep("rump:2,jn:1},()=>go('room',-2,2.2,PI-.5)]];","rump:2,jn:1},()=>go('room',-2,2.2,PI-.5)],\n['You gave it to him','The bandaged man left you in the woods.',{...DONE,doc:1,cutr:1,cel:1,door:4,tl:2,board:1,cab:1,rump:2,jn:1,hp:1,hd:1,pot:2,rip:1},()=>{cut(1);$('#fade').style.opacity=1;return comeTo()}]];")
rep("[28,'Bring Nobody the bottle'],","[28,'Bring Nobody the bottle'],[40,'Wake up after you gave it to the bandaged man'],")

# Nobody doesn't play cards
rep("while(MP[S.mi%MP.length].hide)S.mi++;","while(MP[S.mi%MP.length].hide||MP[S.mi%MP.length]===MP[4])S.mi++;")
a=s.index(",hi:'I don\\'t remember sitting down.");b=s.index("shootl:'He asked me to do this.'",a)+len("shootl:'He asked me to do this.'");s=s[:a]+s[b:]

# ---------- he sends you to the deputy, and he's got the key ----------
rep("Find out who it is.');S.od=1;save();await back(.5);cut(0);cap('There\\'s a light on down the street now.',0,6)}","""Find out who it is.');S.od=1;save();await toHale();S.jl='dep';await back(.5);cut(0);cap(S.tr?'What does that deputy know?':S.key?'This key goes to the room across from mine.':'Somebody\\'s in that locked room. I\\'ve got to get that key.',0,6)}
/* he knows who's seen something, and he's got the only key to him */
async function toHale(){const p=rider;await wait(.5);if(S.tr){await say(p.name,'Ask that deputy you\\'ve been talking to. He\\'s seen something.');return}
await say(p.name,'Go talk to the deputy. He\\'s seen something.');await say(p.name,'He locked himself in the room across from yours.');if(S.key){await say(p.name,'You already bought his key.');return}
const s0=p.smile;await tween(.7,t=>{p.smile=lerp(s0,.7,t);track(p,.1)()});S.show='key';A.s('chain',.5,1.3);const i=await say('','A brass key, with the number filed off.',['Buy it for $'+KEYP,'Not right now']);S.show=0;
if(i===0&&S.money>=KEYP){S.money-=KEYP;A.cash();hud();S.key=1;save();await say(p.name,'He stopped paying. Then he stopped coming out.')}else if(i===0){await say(p.name,'You\\'re short.');await say(p.name,'It\\'ll be here.')}else await say(p.name,'It\\'ll be here.');await tween(.4,t=>p.smile=lerp(.7,s0,t))}""")
rep("if(!S.key)return['The room across from mine is always locked. '+heUC()+' sells things people left behind. Ask him what he\\'s got.','There\\'s a door at the hotel I\\'ve never seen open.'];if(!S.tr&&!S.sk)return['I bought a brass key off '+heU()+'. Try it on the room across from mine.','This key has to go to something at the hotel.'];","if(!S.key)return['The deputy\\'s seen something, and he\\'s locked himself in the room across from mine. '+heUC()+' has the key. He wants $50 for it.','The man upstairs has the key to that room.'];if(!S.tr&&!S.sk)return['The deputy\\'s locked himself in the room across from mine, and I bought the key. Go ask him what he\\'s seen.','This key goes to the room across from mine.'];")
rep("['dep',()=>S.tr||S.sk||S.badge?","['dep',()=>S.od||S.tr||S.sk||S.badge?")

# ---------- Crimson Jack's eyes ----------
rep("let SLYE=0;const noDot=","""for(const s of[-1,1])tex('cat'+(s<0?'R':'L'),48,24,(x,W,H)=>{x.clearRect(0,0,W,H);x.save();if(s<0){x.translate(W,0);x.scale(-1,1)}const sh=()=>{x.beginPath();x.moveTo(5,14.5);x.quadraticCurveTo(20,3.5,44,8.5);x.quadraticCurveTo(29,20.5,5,14.5);x.closePath()};x.lineWidth=2.4;x.lineJoin='round';x.strokeStyle='#0d0405';sh();x.stroke();x.fillStyle='#080203';x.fill();x.save();x.clip();const g=x.createRadialGradient(24,12,1,24,12,8);g.addColorStop(0,'#ffb02a');g.addColorStop(.35,'#ff3a10');g.addColorStop(1,'#8a0505');x.fillStyle=g;x.beginPath();x.arc(24,12,7,0,7);x.fill();x.fillStyle='#050102';x.beginPath();x.ellipse(24,12,1.4,6,0,0,7);x.fill();x.fillStyle='rgba(20,0,0,.45)';x.fillRect(0,0,W,8);x.restore();x.restore()},false);
/* a patch that follows the curve of a face */
const EYEQ=mk(g=>{const N=6,z=t=>-.0052*t*t;for(let i=0;i<N;i++){const a=-1+2*i/N,b=-1+2*(i+1)/N,q=[[a*.0225,-.0112,z(a)],[b*.0225,-.0112,z(b)],[b*.0225,.0112,z(b)],[a*.0225,.0112,z(a)]],uv=[[i/N,1],[(i+1)/N,1],[(i+1)/N,0],[i/N,0]];for(const j of[0,1,2,0,2,3])g.v.push(...q[j],0,0,1,...uv[j],1,1,1)}});
let SLYE=0;const noDot=""")
rep("RX(-.05),T(0,0,.001));draw(MS.ball","RX(-.05),T(0,0,.001));if(f===FC.rip){if(q<0)p.eyG=[];if(!sh){draw(EYEQ,q<0?'catR':'catL',mul(M,T(-q*gx,0,.0062),Sc(CATE,CATE,CATE*.8)),ONE,.75+.25*clamp(D-1));if(hd[8]*(cam.x-o[0])+hd[9]*(cam.y-o[1])+hd[10]*(cam.z-o[2])>.12*D*hypot(...Z))p.eyG.push(xf(M,[-q*gx,0,.02]));continue}}draw(MS.ball")
rep("const noDot=p=>","const CATE=1.1,noDot=p=>")
# the further off he is, the more they glow
rep("if(scn==='cab'){person(real);","if(scn==='cab'){person(real);if(real.f===FC.rip&&!real.hide)jackGlow(real);")
rep("const RIPN='Crimson Jack'","function jackGlow(p){if(!p.eyG||!p.eyG.length||p.wrapK>.02)return;gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.depthMask(false);for(const e of p.eyG){const a=aim(cam,e),D=hypot(e[0]-cam.x,e[1]-cam.y,e[2]-cam.z),k=clamp((D-.5)/2.2),b=calm?1:.94+.06*sin(tm*2.3);for(const[z,c]of[[.036+.016*D,[1,.16,.05]],[.09+.05*D,[.34,.03,.01]]])draw(haloM,'halo',mul(T(...e),RY(a.yaw+PI),RX(a.pitch),Sc(z)),c.map(v=>v*b*(.16+.84*k)),1)}gl.depthMask(true);gl.disable(gl.BLEND)}\nconst RIPN='Crimson Jack'")
#@@MORE
open(p,'w').write(s)
