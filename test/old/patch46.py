import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
# he doesn't eat anybody. He smiles, and it keeps going
i=s.index("/* ============ the swallowing ============ */");j=s.index("function over(f){")
s=s[:i]+r"""/* ============ the smile. It gets bigger, and then it's over ============ */
async function grinKill(fate,o={}){const m=run;S.quiet=1;A.drone(.4,.6);const p=rider,s0=p.smile,h0=p.hs,l0=o.lean0??p.lean,f0=cam.fov;p.gape=0;let k=0;
await tween(o.fast?1.5:2.9,t=>{p.smile=lerp(s0,2.25,t);p.mo=clamp(t*1.7-.15);p.hs=lerp(h0,1.32,t);p.hr=(o.roll??.3)*ease(clamp(t*1.5-.4));p.lean=lerp(l0,o.lean??p.lean,t);cam.fov=lerp(f0,31,t);if(floor(t*9)!==k){k=floor(t*9);A.n(.03,.3+.4*t,R(900,2400),300,'bandpass')}if(!calm&&t>.55)dark=floor(tm*10)%4===0?.35:1;track(p,.2)()},t=>t*t*(3-2*t));
dark=1;shake=0;A.drone(0,.05);await tween(o.fast?.5:1.1,track(p,.2));const h=headPos(p),c={...cam},x0=p.x,z0=p.z,d=hypot(h[0]-cam.x,h[2]-cam.z),q=max(0,1-.34/d);
A.crack();rumble(400,1,.8);await tween(.15,t=>{cam.x=lerp(c.x,lerp(c.x,h[0],q),t);cam.y=lerp(c.y,h[1]-.03,t);cam.z=lerp(c.z,lerp(c.z,h[2],q),t);const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.5;cam.pitch+=(a.pitch-cam.pitch)*.5},t=>t*t);
$('#fade').style.opacity=1;A.n(.07,1,2600,700,'bandpass');await wait(.35);A.n(.3,.8,240,60);A.t(52,.4,.4,'sine',36);await wait(1.7);if(run===m)over(fate)}
"""+s[j:]
s=s.replace("swallow('","grinKill('");assert "swallow(" not in s
s=s.replace("['Swallowed',","['Dead',")
r("Then you\\'re guessing. I don\\'t eat guesses.","Then you\\'re guessing. I\\'ve got no use for a guess.")
r("It\\'s warm in there. That\\'s all I\\'ll say.","Don\\'t let him see you looking. That\\'s all I\\'ll say.")
r("p.ill?[.86,.93,.88]:ONE","p.tn||(p.ill?[.86,.93,.88]:ONE)")
# Nobody burns
i=s.index("const s=pl.x>=.2?1:-1,o={x:.2+s*2.9,z:10.9,y:1.45}");j=s.index("await say(j.name,'That\\'s one.');")
s=s[:i]+r"""const s=pl.x>=.2?1:-1,o={x:.2+s*3.5,z:12.5,y:1.5};camTo(1.4,{...o,fov:58});const mid=(k=.5)=>()=>{const h=headPos(j),q=headPos(n),a=aim(cam,[lerp(h[0],q[0],k),lerp(h[1],q[1],k)-.35,lerp(h[2],q[2],k)]);cam.yaw+=angd(cam.yaw,a.yaw)*.3;cam.pitch+=(a.pitch-cam.pitch)*.3};n.gape=0;n.mo=.2;n.smile=.2;n.hr=0;n.lean=0;n.aR=n.aL=null;n.look=null;
tween(1.6,t=>{n.z=lerp(n.z,10.7,.1);n.x=lerp(n.x,.2,.1);n.yaw+=angd(n.yaw,0)*.15});await walkP(j,[[.2,14.1]],1.5,mid());j.yaw=PI;await tween(.6,mid(),t=>t);j.still=1;n.aR=[1.3,1.6,.2];n.aL=[1.3,1.6,.2];
/* the smile first. He takes his time with it */
{const c={x:.2-s*.3,y:1.62,z:12.35};await camTo(.5,{...c,...aim(c,headPos(j)),fov:40})}S.quiet=1;let ck=0;await tween(2.7,t=>{j.smile=lerp(.2,2.2,t);j.mo=clamp(t*1.6-.1);j.hs=1.14*(1+.12*t);j.hr=.26*t;cam.fov=lerp(40,31,t);if(floor(t*9)!==ck){ck=floor(t*9);A.n(.03,.4,R(900,2400),300,'bandpass')}track(j,.2)()});await wait(.7);
/* and then the lantern */
Object.assign(cam,{...o,fov:58});mid()();{const h=headPos(j),q=headPos(n);Object.assign(cam,aim(cam,[.2,1.35,(h[2]+q[2])/2]))}await tween(.55,t=>{j.aR=[lerp(.75,-1.1,t),lerp(1.2,.7,t),.1];j.lean=-.14*t;j.hr=.26*(1-t)});tween(.2,t=>{j.aR=[lerp(-1.1,1.75,t),lerp(.7,.1,t),0];j.lean=lerp(-.14,.22,t)});await wait(.13);const g=j.hand||[.2,1.5,13.6];j.hold=null;A.n(.25,.4,1500,300,'bandpass');
await tween(.42,t=>{S.lan=[lerp(g[0],n.x,t),lerp(g[1],1.15,t)+.75*sin(t*PI),lerp(g[2],n.z+.15,t),t*13]},t=>t);S.lan=null;A.s('glass',1.3)||A.n(.2,.9,5000,2000,'highpass');A.n(1.3,1,900,90);rumble(700,1,.5);S.fire={x:n.x,z:n.z,t:tm,k:0};S.burnt=[n.x,n.z];tween(.35,t=>S.fire.k=t);A.wail();n.aR=n.aL=null;
const nx=n.x,nz=n.z,K=n.coat0=n.coat0||[n.coat,n.pants,n.shirt];let cr=0;const fly=(v,t)=>v.map(q=>q*(1-.93*t)),char=t=>{n.coat=fly(K[0],t);n.pants=fly(K[1],t);n.shirt=fly(K[2],t);n.tn=[1-.88*t,1-.92*t,1-.93*t]},pop=()=>{if((cr-=dtNow)<0){cr=R(.03,.13);A.n(.03,R(.1,.4),R(1200,4000),600,'bandpass')}};
await tween(3.1,t=>{n.x=nx+(calm?0:sin(tm*6.5)*.24*t);n.z=nz-.55*t+sin(tm*4.1)*.12;n.yaw+=dtNow*(2.6+sin(tm*3)*3);n.aR=[1.7+sin(tm*17)*.8,.5+.4*sin(tm*23),.4];n.aL=[1.7+sin(tm*15+2)*.8,.5+.4*sin(tm*19),.4];n.gape=.35+.2*sin(tm*21);n.mo=1;n.hr=sin(tm*13)*.3;n.lean=.15*sin(tm*7);S.fire.x=n.x;S.fire.z=n.z;char(t*.8);pop();mid(.55)();if(random()<dtNow*1.2)A.s('wail',.5,R(.9,1.35))},t=>t);
n.aR=[.4,.6,.3];n.aL=[.4,.6,.3];const y0=n.yaw;await tween(.75,t=>{n.tip=1.5*t;n.y=.12*t;n.lean=0;n.gape=.35*(1-t);char(.8+.2*t);S.fire.low=t;pop();mid(.55)()},t=>t*t);A.n(.35,.8,260,60);n.gape=0;j.lean=0;j.aR=null;await tween(1.6,t=>{pop();S.fire.k=1-.3*t;j.lean=.22*(1-t);mid(.5)()},t=>t);
/* he watches it burn, and then he looks at you */
j.still=0;const jy=j.yaw,ty=atan2(cam.x-j.x,cam.z-j.z);await tween(1.8,t=>{j.yaw=jy+angd(jy,ty)*t;j.smile=lerp(2.2,1.5,t);const a=aim(cam,headPos(j));cam.yaw+=angd(cam.yaw,a.yaw)*.12;cam.pitch+=(a.pitch-cam.pitch)*.12;cam.fov=lerp(cam.fov,36,.03);pop()});"""+s[j:]
r("n.h=1.1;n.tip=0;n.y=0;await wait(1.6);Object.assign(j,{hide:1,still:0,gape:0,","unburn();n.hide=1;await wait(1.6);Object.assign(j,{hide:1,aR:null,hr:0,still:0,gape:0,")
r("/* the judge's real name. One place to change it */",r"""const unburn=()=>{const n=MP[4];if(n.coat0)[n.coat,n.pants,n.shirt]=n.coat0;n.tn=null;n.h=1.1;n.tip=0;n.y=0;S.fire=S.lan=null};
/* fire, the old way: a pile of tongues that climb and shrink */
const FLM=mk(g=>g.lathe([[.001,0],[.42,.16],[.34,.45],[.12,.8],[.001,1]],5)),FT=Array.from({length:34},(_,i)=>[i*2.4,R(.1,.34),R(0,1),R(.8,1.5),R(.75,1.25)]);
function fireDraw(){if(S.lan){const[x,y,z,a]=S.lan,M=mul(T(x,y,z),RX(a),RZ(a*.6),T(0,.13,0),Sc(1.3));draw(MS.lan,'white',M);draw(MS.flame,'white',M,[1,.86,.5],1)}
const F=S.fire;if(F){const w=F.low||0,H=lerp(1.75,.45,w);for(const[a,q,o,v,z]of FT){const u=(o+(tm-F.t)*v*(calm?.5:1))%1,rr=lerp(q*(1+w*1.7),q*.35,u),e=(1-u*.8)*z*F.k;if(e<.02)continue;const px=F.x+sin(a+u)*rr,pz=F.z+cos(a+u)*rr*(1+w*1.1)+w*.55;draw(FLM,'white',mul(T(px,u*H,pz),RY(a+tm*3),Sc(.34*e,.62*e,.34*e)),u<.25?[1,.88,.42]:u<.6?[1,.5,.1]:[.72,.16,.05],1)}}
/* what's left on the road */
if(S.conf&&!S.chase){const[x,z]=S.burnt||[.2,10.2];draw(MS.ball,'white',mul(T(x,.0,z+.5),Sc(.75,.035,1.05)),[.05,.035,.035]);for(let i=0;i<9;i++){const a=i*2.4,q=.12+(i%4)*.17;draw(MS.cube,'white',mul(T(x+sin(a)*q,.02,z+.5+cos(a)*q*1.6),RY(a*3),RZ(.4),Sc(.09+.05*(i%3),.03,.05)),i%3?[.09,.06,.055]:[.9,.24,.06],i%3?0:.5+.4*sin(tm*2+i))}}}
/* the judge's real name. One place to change it */""")
r("person(rider);yardDraw();","person(rider);yardDraw();fireDraw();")
r("if((mode==='cut'||mode==='over')&&S.quiet&&rider.gape>0","if(S.fire&&town){const q=S.fire.k*(calm?1:.85+.2*sin(tm*17)*sin(tm*11)+.1*sin(tm*31));li[0]=[S.fire.x,1.25,S.fire.z+.3,11,3.4*q,1.7*q,.45*q];li[1]=[S.fire.x,.5,S.fire.z+.3,4,1.6*q,.8*q,.2*q]}\nif(S.dg)li[0]=[rider.x-1.6,2.3,rider.z+.9,4.5,.85,.72,.72];\nif((mode==='cut'||mode==='over')&&S.quiet&&rider.gape>0")
r("doc:0,cutr:0,stone:0","fire:null,lan:null,burnt:null,doc:0,cutr:0,stone:0")
# no lantern after that
r("lean:0,walk:0,hold:'lantern',aR:[1,1.1,.1],aL:null,stare:1});if(S.fin)","lean:0,walk:0,...LANT([1,1.1,.1]),aL:null,stare:1});if(S.fin)")
r("mo:0,smile:1,walk:0,hold:'lantern',aR:[.45,.5,.15],","mo:0,smile:1.7,walk:0,...LANT([.45,.5,.15]),")
r("aR:[.35,.5,.12]});","aR:S.conf?null:[.35,.5,.12]});")
r("const GONE={","const LANT=a=>S.conf?{hold:null,aR:null}:{hold:'lantern',aR:a};/* he threw it at Nobody */\nconst GONE={")
r("li.push([.75,2.25,.55,5,1.9*fl,1.4*fl,.75*fl],[-.4,1.5,.3,2.4,.4,.28,.2])","li.push([.6,2.4,.3,5,1.65,1.35,1.15],[-.4,1.5,.3,2.4,.4,.3,.26])")
r("if(scn==='room')li.push([-.2,1.7,-2.2,4.4,1.1,.34,.2],[-2.2,1.7,-.2,3.4,.6,.4,.3]);","if(scn==='room')li.push([-.2,1.7,-2.2,4.4,1.1,.34,.2],[-2.2,1.7,-.2,3.4,.6,.4,.3],...(S.conf?[[.9,1.9,-.6,3.2,.75,.42,.32]]:[]));")
# the end smile
r("p.smile=lerp(s0,1.25,t);p.mo=.35*t;track(p,.2)()","p.smile=lerp(s0,2.1,t);p.mo=.8*t;p.hr=.22*t;track(p,.2)()")
r("smile:1.3,mo:.3,hold:null","smile:1.7,mo:.6,hold:null");r("p.smile=lerp(1.3,1.5,j/7)","p.smile=lerp(1.7,2.2,j/7)")
r("A.s('settle',.9,.8);p.look=null;","A.s('settle',.9,.8);p.look=null;tween(1.6,t=>p.hr=.22*(1-t));")
r("for(const k in PE)PE[k].hide=0;kell.hide=0;","for(const k in PE)PE[k].hide=0;kell.hide=0;unburn();")
open(p,'w').write(s);open('/tmp/a.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
