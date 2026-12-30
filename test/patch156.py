# v109 (Noah, 29 Dec): the woman in the swamp asks for help. She wants the man in black's lantern. Say no and she drowns you;
# say yes and the lantern's for sale upstairs from then on. If you bought it and Nobody chases you to the gate, the man in black breaks his neck.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("let LAMPW=1,SLYB=1,CABN=1;","let LAMPW=1,SLYB=1,CABN=1,SIRQ=1;")
rep("const snap=()=>({lmp:S.lmp,","const snap=()=>({lmp:S.lmp,hq:S.hq,snp:S.snp,")
rep("burnt:null,doc:0,","burnt:null,hq:0,snp:0,doc:0,")
# she asks
rep("if(q.up&&q.k>.8&&S.lmp===1&&d<4.4){void herLamp();return}if(q.up&&q.k>.8&&d<3.15){void pullUnder();return}}",
"if(q.up&&q.k>.8&&S.lmp===1&&d<4.4){void herLamp();return}if(SIRQ&&q.up&&q.k>.8&&d<4.4&&!S.hq&&!S.lmp&&S.nm!==1){void herAsk();return}if(SIRQ&&S.hq===1&&!S.lmp){if(q.up&&q.k>.8&&d<4.4&&!q.told){q.told=1;cap('She\\'s waiting on that lantern.',0,4)}return}if(q.up&&q.k>.8&&d<3.15){void pullUnder();return}}")
rep("/* which of her hands is nearer the lantern */const HS=1;","""/* which of her hands is nearer the lantern */const HS=1,HER='Woman in the water';
/* she quits singing, and asks */
async function herAsk(){const me=run,q=S.si;cut(1);S.quiet=1;const L=()=>aim(cam,[q.x,.14,q.z]),look=()=>{const a=L();cam.yaw+=angd(cam.yaw,a.yaw)*.12;cam.pitch+=(a.pitch-cam.pitch)*.12};void tween(1.4,t=>{look();cam.fov=lerp(62,40,t)});await wait(.7);
SING.stop(1.6);await tween(1.9,t=>{q.smile=lerp(q.smile,0,t);q.mo*=.9;q.hr*=.94;q.hp=-.04*t;look()});await wait(.9);if(run!==me)return;
const tk=async(t,o)=>{let on=1;void tween(61,()=>{if(on)q.mo=.1+.09*sin(tm*10.5)*sin(tm*3.1)},t=>t);const r=await say(HER,t,o);on=0;tw=tw.filter(w=>w.d!==61);q.mo=0;return r};
await tk('Help me.');await tween(.5,t=>q.hr=.12*t);await tk('The man in black took my lantern.');await tween(.5,t=>q.hr=.12*(1-t));const k=await tk('Bring it back to me.',['I\\'ll get it','No']);if(run!==me)return;
if(k!==0){cam.fov=62;return pullUnder()}
S.hq=1;save();/* and back down she goes, without a ripple of hurry */await wait(.4);ripple(q.x,q.z,1);await tween(1.6,t=>{q.k=1-1.02*t;look()});q.up=0;q.k=0;q.s=0;q.t=0;q.told=1;await back(.8);S.quiet=0;cut(0);cap('The man upstairs carries a lantern.',0,5)}""")
rep("const KEYP=50,lanSale=()=>S.sv>1&&S.el<2&&!S.lmp&&S.od&&!S.fin;","const KEYP=50,lanSale=()=>(SIRQ&&S.hq===1||S.sv>1&&S.el<2&&S.od)&&!S.lmp&&!S.fin;")
# the gate, and no lantern to throw
a=s.index('async function hunted()');b=s.index('const unburn=',a);h=s[a:b]
def hrep(x,y):
    global h
    assert h.count(x)==1,(h.count(x),x[:80]);h=h.replace(x,y)
hrep("hold:'lantern',aR:[.75,1.2,0],","hold:SIRQ&&S.lmp?null:'lantern',aR:SIRQ&&S.lmp?null:[.75,1.2,0],")
hrep("/* and then the lantern */\n","""let pop=()=>{};
if(SIRQ&&S.lmp){/* he sold the lantern. He's still got his hands */
Object.assign(cam,{...o,...aim(o,[.2,1.4,19]),fov:F(52)});await wait(.4);const z0=n.z,Z1=j.z+.66,g0=[.2,.3,.1],hug=(k=.105)=>{const hh=bodyM(n).hd;j.aR=[...reach(j,xf(hh,[k,-.03,.03])),0,0,0,.35];j.aL=[...reachL(j,xf(hh,[-k,-.03,.03])),0,0,0,.35]};
A.wail();n.walk=1;n.aR=[1.6,.2,-.1,0,0,0,.1];n.aL=[1.6,.2,-.1,0,0,0,.1];n.gape=.3;n.mo=1;j.hr=0;j.hp=0;j.lean=0;
await tween(.5,t=>{n.z=lerp(z0,Z1,t);n.ph+=.4;if(t>.55){const u=(t-.55)/.45;hug(.2-.09*u);j.aR=j.aR.map((v,i)=>i<3?lerp(g0[i],v,u):v);j.aL=j.aL.map((v,i)=>i<3?lerp(g0[i],v,u):v)}mid()()},t=>t);
/* he's got him by the head, and everything stops */
n.walk=0;hug();A.n(.12,.9,900,160);rumble(200,1,.5);shake=calm?0:.02;A.drone(.35,.2);await wait(.12);shake=0;n.gape=.12;j.hp=.32;
{const c={x:.2-s*1.9,y:1.72,z:j.z+.8};Object.assign(cam,{...c,...aim(c,[.2,1.98,j.z+.3]),fov:F(50)})}
await tween(1.9,t=>{hug();const e=1-t*.6;n.aR=[1.5+(calm?0:.25*sin(tm*17)*e),.9+.3*sin(tm*13)*e,-.1,0,0,0,.4+.4*sin(tm*15)];n.aL=[1.45+(calm?0:.25*sin(tm*15+2)*e),.95+.3*sin(tm*12)*e,-.1,0,0,0,.4+.4*sin(tm*14)];cam.fov=lerp(cam.fov,F(43),.03);j.hp=.32},t=>t);await wait(.5);
/* like it's nothing */
A.hit('neck',1.4);rumble(500,1,1);await tween(.11,t=>{n.hy=1.75*t;n.hr=.5*t;n.hp=.1*t;hug()},t=>t);n.aR=[.05,.12,.05,0,0,0,.4];n.aL=[.05,.12,.05,0,0,0,.4];n.gape=.18;n.stare=0;n.still=1;A.drone(0,.05);await tween(1.7,t=>{hug();n.lean=.12*t;n.hr=lerp(.5,.72,t)},t=>t);
/* and he lets go */
j.aR=[.6,.6,.35,0,0,0,.6];j.aL=[.6,.6,.35,0,0,0,.6];{const c={x:.2-s*2.3,y:1.5,z:j.z+2.2};Object.assign(cam,{...c,...aim(c,[.2,1.05,j.z+.5]),fov:F(60)})}{const hy=n.hy,hr=n.hr;await fall(n,'back',{k:.8,on:()=>{n.hy=hy;n.hr=hr}})}j.aR=j.aL=null;j.hp=0;S.snp=1;await wait(1.2)}
else{/* and then the lantern */
""")
hrep("},pop=()=>{if((cr-=dtNow)<0)","};pop=()=>{if((cr-=dtNow)<0)")
hrep("mid(.5)()},t=>t);\n/* he watches it burn, and then he looks at you */","mid(.5)()},t=>t)}\n/* he watches it burn, and then he looks at you */")
hrep("unburn();n.hide=1;await wait(1.6);Object.assign(j,{hide:1","unburn();n.hide=1;Object.assign(n,{hy:0,hr:0,hp:0,lean:0,still:0,aR:null,aL:null,gape:0,stare:0});await wait(1.6);Object.assign(j,{hide:1")
s=s[:a]+h+s[b:]
rep("if(S.conf&&!S.chase)scar(","if(S.conf&&!S.snp&&!S.chase)scar(",2)
rep("if(S.conf)return{d:heUC()+' burned Nobody at the gate.'};","if(S.conf)return{d:heUC()+(S.snp?' broke Nobody\\'s neck at the gate.':' burned Nobody at the gate.')};")
open(p,'w').write(s);print('p156 ok')
