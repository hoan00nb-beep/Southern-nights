p='/home/claude/game/index.html';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("""await cackle(1.5,n);await say(n.name,'I like yours.');
A.wail();const c0={...cam};await tween(.4,t=>{n.gape=.7*t;cam.fov=lerp(c0.fov,30,t);dark=1-t;track(n,.3)()});$('#fade').style.opacity=1;dark=1;startChase()}""",
"""await cackle(1.5,n);await say(n.name,'I like yours.');
/* he gives you a head start, because it's funnier that way */
n.gape=0;n.hr=0;n.hp=0;const c0={...cam};await tween(1.1,t=>{n.hr=.34*t;n.smile=lerp(1.35,1.5,t);cam.fov=lerp(c0.fov,34,t);track(n,.2)()});await say(n.name,'You better run.');laugh(9,250);await tween(.35,t=>{n.mo=1;n.gape=.18*t;dark=1-t;track(n,.3)()});$('#fade').style.opacity=1;dark=1;await wait(.25);A.door();await wait(.35);startChase()}""")
a=s.index("function startChase(){");b=s.index("async function caught(){")
s=s[:a]+"""const HEAD=3.4; /* seconds he waits before he comes after you */
async function startChase(){const n=MP[4];cut(1);scn='town';S.chase=1;S.go2=0;S.quiet=1;S.ct=0;S.arrow=null;hud();if(A.c)A.wg.gain.value=.12;Object.assign(n,{J:null,x:0,z:-13.1,y:0,h:1,tip:0,yaw:0,pose:'stand',gape:.1,mo:1,smile:1.35,aR:null,aL:null,stare:1,hp:0,hr:.34,lean:0,walk:0,hide:0,still:0});Object.assign(rider,{J:null,hide:1,x:5.1,y:0,z:18,yaw:-PI/2,pose:'stand',smile:.2,mo:0,gape:0,hold:'lantern',aR:[.75,1.2,0],aL:null,lean:0,hp:.1,hr:0,walk:0,stare:1,still:0});S.lit=1;
/* out the doors, one look back */
Object.assign(cam,{x:0,z:-9.6,y:1.62,yaw:PI,pitch:.02,roll:0,fov:52,sx:0,sy:0});A.drone(.35,.2);laugh(12,240);const lk=()=>{n.gape=.1+.1*abs(sin(tm*21));n.hr=.34*(calm?1:sin(tm*5))};fade(0,.25);await tween(1.7,t=>{lk();cam.fov=lerp(52,44,t)},t=>t);
await tween(.55,t=>{lk();cam.yaw=PI*(1-t);cam.pitch=.02*(1-t);cam.fov=lerp(44,66,t)});Object.assign(cam,{yaw:0,pitch:0,fov:66});cut(0);cap('I need to get out of this town.',0,3)}
function chase(dt){const n=MP[4];S.arrow=null;S.ct+=dt;const d=hypot(pl.x-n.x,pl.z-n.z);
if(S.ct<HEAD){n.yaw+=angd(n.yaw,atan2(pl.x-n.x,pl.z-n.z))*min(1,dt*4);n.gape=.1+.1*abs(sin(tm*21));n.hr=.34*(calm?1:sin(tm*5));if(S.ct<HEAD-1&&random()<dt*1.5)laugh(5,240);if(d<2.2)S.ct=HEAD}
else{if(!S.go2){S.go2=1;A.wail();A.drone(.6,.2);shake=calm?0:.012;tween(.5,()=>0).then(()=>shake=0);Object.assign(n,{aR:[1.2,.5,.2],aL:[1.5,.25,.15],lean:.22,smile:1.45})}
/* quick while he's far off, no faster than you once he's on your heels */
const sp=clamp(3.5+(d-2)*.42,3.5,7.6);n.yaw+=angd(n.yaw,atan2(pl.x-n.x,pl.z-n.z))*min(1,dt*7);n.x+=sin(n.yaw)*sp*dt;n.z+=cos(n.yaw)*sp*dt;n.walk=1;if(gait(n,sp,dt))A.step(clamp(.75-d*.05,.12,.65));n.hr=calm?0:sin(tm*9)*.2;n.gape=.25+.2*sin(tm*11);if(random()<dt*1.6)laugh(5,R(220,330))}
if(d<.95){caught();return}if(pl.z>12.9)hunted()}
"""+s[b:]
a=s.index("/* the judge has been standing at the gate the whole time */");b=s.index("/* and he eats it */")
s=s[:a]+"""/* the judge has been waiting behind the fence */
async function hunted(){cut(1);cap('');shake=0;const n=MP[4],j=rider;n.walk=0;n.gape=.2;n.x=pl.x*.3;n.z=min(n.z,pl.z-3.4);A.bell();A.drone(.12,.2);Object.assign(j,{hide:0,J:null,x:4.9,z:17.75,yaw:-PI/2});
/* his hat comes along the top of the fence first */
const c1={x:clamp(pl.x,-1.6,1.2),z:min(pl.z,13)};await camTo(.4,{...c1,...aim({...cam,...c1},headPos(j)),fov:50});await wait(.25);await walkP(j,[[2.2,17.9],[.2,17.5],[.2,16.3]],1.75,track(j,.16));j.yaw=PI;await camTo(.45,{...aim(cam,headPos(j)),fov:42});await wait(.7);await say(j.name,'Step aside.');
const s=pl.x>=.2?1:-1,o={x:.2+s*2.9,z:10.9,y:1.45};camTo(1.5,{...o,fov:56});const look=()=>{const h=headPos(j),k=headPos(n),a=aim(cam,[(h[0]+k[0])/2,(h[1]+k[1])/2-.15,(h[2]+k[2])/2]);cam.yaw+=angd(cam.yaw,a.yaw)*.3;cam.pitch+=(a.pitch-cam.pitch)*.3};n.gape=0;n.mo=.2;n.smile=.2;n.hr=0;n.lean=0;n.aR=n.aL=null;n.look=null;
tween(1.6,t=>{n.z=lerp(n.z,10.8,.1);n.x=lerp(n.x,.2,.1);n.yaw+=angd(n.yaw,0)*.15});await walkP(j,[[.2,12.15]],1.5,look);j.yaw=PI;await tween(.8,look,t=>t);j.still=1;n.aR=[1.3,1.6,.2];n.aL=[1.3,1.6,.2];
"""+s[b:]
open(p,'w').write(s)
