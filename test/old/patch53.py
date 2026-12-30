p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
r("chase:0,peel:0,ct:0,nameK:0,jn:0,","chase:0,peel:0,ct:0,nameK:0,jn:0,fam:0,tb:0,kn:0,")
r("nameK:S.nameK,jn:S.jn};","nameK:S.nameK,jn:S.jn,fam:S.fam,tb:S.tb};")
# you can always walk back out there once you've had a reason to
r("if(pl.z>14.6&&!S.conf&&(S.debt||S.sct===1||S.sct===2))","if(pl.z>14.6&&!S.conf&&(S.debt||S.sct||S.cab))")
r("halo","halo",s.count("halo"))
r("tex('scale',64,64","tex('halo',64,64,(x,w,h)=>{const g=x.createRadialGradient(32,32,0,32,32,31);g.addColorStop(0,'#fff');g.addColorStop(.12,'#aab0b4');g.addColorStop(.4,'#2c3034');g.addColorStop(1,'#000');x.fillStyle=g;x.fillRect(0,0,64,64)},false);\ntex('scale',64,64")
# ---- the woods on the left
r("swHole=(x,z,k=1.08)=>","""FCX=44,FCZ=24,fz=x=>24-9*sin((x-2)*.075),fHole=(x,z,k=2.3)=>x>2.6&&x<42&&abs(z-fz(x))<k||hypot(x-FCX,z-FCZ)<(k>3?k+3:7.6),fOK=(x,z)=>x<=8.5||hypot(x-FCX,z-FCZ)<6.8||x<42&&abs(z-fz(x))<3.7,swHole=(x,z,k=1.08)=>fHole(x,z)||""")
r("const swG=(G,col)=>{const w=G('wood'),W=G('white');","""/* the woods on the left. They look like they go on forever */
const fwG=(G,col)=>{const w=G('wood'),W=G('white'),c=G('cloth');
for(let i=0,n=0;i<170&&n<74;i++){const x=9.5+((i*.6180339)%1)*46,z=fz(min(x,42))+(i%2?1:-1)*(2.5+((i*.7548777)%1)*9);if(fHole(x,z,2.45)||z>45||x<16&&abs(x-path(z))<15&&i%3)continue;tree(w,x,z,5.4+(i*11)%5,i+3);if(fOK(x,z))col(x-.2,x+.2,z-.2,z+.2);n++}
for(let i=0;i<26;i++){const a=i/26*2*PI,q=7.9+(i%3)*1.3,x=FCX+cos(a)*q,z=FCZ+sin(a)*q;if(x<42&&abs(z-fz(x))<2.6)continue;tree(w,x,z,6+(i*7)%4,i)}
/* leaves. They've been here since the leaves came down */
for(let i=0;i<210;i++){const a=i*2.39996,q=sqrt(i/210)*6.6,x=FCX+cos(a)*q,z=FCZ+sin(a)*q;at(mul(T(x,.012+(i%4)*.006,z),RY(i*1.3),RX(((i*7)%5-2)*.09)),()=>W.box(0,0,0,.13+(i%3)*.05,.006,.09,[[.36,.2,.1],[.42,.27,.12],[.28,.17,.1],[.33,.22,.15]][i%4]))}
/* what they were carrying */
at(mul(T(46.9,0,23.2),RY(.7)),()=>{w.box(0,0,0,1,.42,.56,[.36,.24,.16],1);at(mul(T(0,.42,-.28),RX(-1.9)),()=>w.box(0,0,.28,1,.1,.56,[.34,.22,.15],1));W.box(-.49,.14,0,.03,.05,.58,[.5,.42,.2]);W.box(.49,.14,0,.03,.05,.58,[.5,.42,.2])});col(46.4,47.4,22.8,23.7);
for(const[x,z,a,k]of[[46,23.9,.4,[.62,.56,.48]],[46.3,24.5,1.2,[.34,.4,.46]],[45.8,22.7,2.1,[.5,.3,.28]]])at(mul(T(x,.0,z),RY(a)),()=>c.box(0,0,0,.52,.06,.34,k,1));
at(mul(T(42.1,.1,27.6),RY(-.4),RX(PI/2)),()=>w.lathe([[.001,-1.8],[.26,-1.8],[.2,1.7],[.001,1.7]],8,[.24,.18,.15]))};
const swG=(G,col)=>{const w=G('wood'),W=G('white');""")
r("swG(G,col);\n/* something to finish him with */","swG(G,col);fwG(G,col);\n/* something to finish him with */")
# movement
r("else if(scn==='out'){pl.x=min(pl.x,9);","""else if(scn==='out'){if(pl.x>8.5&&!fOK(pl.x,pl.z)){const e=hypot(pl.x-FCX,pl.z-FCZ);if(pl.x>39&&e<9.5){pl.x=FCX+(pl.x-FCX)/e*6.8;pl.z=FCZ+(pl.z-FCZ)/e*6.8}else if(pl.x<42&&abs(pl.z-fz(pl.x))<5.2)pl.z=clamp(pl.z,fz(pl.x)-3.7,fz(pl.x)+3.7);else pl.x=min(pl.x,8.5)}""")
# the dead don't breathe
r("br=sin(tm*1.15+p.h*9)*.006","br=p.dead?0:sin(tm*1.15+p.h*9)*.006")
r("sir:face({","fam:F('#8a8f7c','#2e2822',{gaunt:1.7,stash:1,old:4,brow:.4,frown:1}),mum:F('#8d917f','#4a3524',{gaunt:1.6,longh:1,old:2}),rip:F('#c9a488','#2a1d14',{gaunt:.25,brow:.15,nose:1.05,chin:.7,smirk:1,old:0,rx:.112}),sir:face({")
r("const real=mkP({","""const DEAD=[mkP({name:'dead1',dead:1,f:FC.fam,x:45.3,z:26,y:.13,yaw:2.5,tip:-1.5,hr:.5,hy:.35,coat:[.3,.3,.27],pants:[.24,.22,.2],shirt:[.5,.48,.42],aR:[.15,.35,.75],aL:[.3,1.7,.15,-.7,0,0,.5],h:1.05,w:.95}),
mkP({name:'dead2',dead:1,f:FC.mum,x:42.5,z:25.9,y:.1,yaw:2.75,tip:1.5,hr:.15,hy:.6,coat:[.34,.27,.3],pants:[.3,.24,.27],shirt:[.4,.34,.35],dress:[.33,.26,.29],bun:[.24,.17,.12],aR:[.2,.4,.4],aL:[2.75,.25,.1,0,0,0,.15],h:.98,w:.84,limb:.88})];
const real=mkP({""")
# reset + save
r("Object.assign(real,{J:null,","Object.assign(real,{f:FC.blank,sk:null,stare:0,hold:null,pose:'sit',x:2.05,z:-1.15,J:null,")
# models
r("const KEYM=mk(","const KEYM=mk(") if s.count("const KEYM=mk(") else None
r("function showDraw(){","""const TINM=mk(g=>{const k=[.42,.4,.36],K=[.3,.28,.26];g.box(0,-.05,0,.56,.02,.36,K);for(const e of[-1,1]){g.box(e*.28,-.05,0,.015,.11,.36,k);g.box(0,-.05,e*.18,.56,.11,.015,k)}
/* a watch */g.lathe([[.001,-.028],[.062,-.026],[.068,-.012],[.062,.0],[.001,.002]],14,[.86,.68,.3]);})
,WATM=mk(g=>{g.lathe([[.001,-.014],[.06,-.012],[.066,0],[.06,.012],[.052,.014]],16,[.86,.68,.3]);g.lathe([[.052,.0135],[.001,.0135]],16,[.93,.9,.8]);g.box(.0,.013,-.018,.005,.004,.036,[.1,.08,.06]);g.box(.012,.013,0,.026,.004,.005,[.1,.08,.06]);g.box(0,-.006,-.074,.02,.012,.02,[.86,.68,.3])}),
TRAY=mk(g=>{const k=[.45,.43,.38],K=[.26,.24,.22];g.box(0,-.05,0,.6,.015,.4,K);for(const e of[-1,1]){g.box(e*.3,-.05,0,.014,.1,.41,k);g.box(0,-.05,e*.2,.6,.1,.014,k)}}),
RIBM=mk(g=>{const k=[.62,.12,.14];for(const e of[-1,1]){g.quad([0,0,-.018],[e*.09,.02,-.035],[e*.09,.02,.035],[0,0,.018],k,1,1);g.quad([0,.0,-.014],[e*.1,-.004,.09],[e*.13,-.004,.075],[0,0,.014],k.map(v=>v*.8),1,1)}g.box(0,-.008,0,.028,.02,.03,k.map(v=>v*1.2))}),
BEAR=mk(g=>{const k=[.46,.32,.2],K=[.6,.47,.33],b=(x,y,z,r,c=k,q=1)=>at(mul(T(x,y,z),Sc(r,r*q,r)),()=>g.lathe(sph(8,6),9,c));b(0,.15,0,.12,k,1.15);b(0,.36,.01,.1);b(0,.335,.09,.045,K);for(const e of[-1,1]){b(e*.075,.44,0,.036);b(e*.12,.2,.05,.045,k,1.5);b(e*.075,.05,.13,.052,k);b(e*.075,.05,.175,.03,K);b(e*.036,.375,.097,.011,[.04,.03,.03])}b(0,.35,.133,.014,[.06,.04,.04]);b(0,.15,.09,.07,K)}),
DOLL=mk(g=>{const sk=[.86,.76,.66],d=[.4,.46,.56],h=[.5,.32,.16],b=(x,y,z,r,c,q=1)=>at(mul(T(x,y,z),Sc(r,r*q,r)),()=>g.lathe(sph(8,6),9,c));g.lathe([[.15,0],[.12,.08],[.055,.2],[.045,.23],[.001,.23]],10,d);b(0,.3,0,.068,sk,1.1);b(0,.325,-.016,.074,h,1.02);for(const e of[-1,1]){at(mul(T(e*.05,.21,0),RZ(e*1.0)),()=>g.lathe([[.016,-.13],[.02,0]],6,d));b(e*.155,.135,0,.02,sk);b(e*.05,.0,.13,.026,[.16,.12,.1]);b(e*.026,.305,.06,.008,[.05,.04,.04]);at(T(e*.068,.27,-.01),()=>g.lathe([[.012,-.1],[.026,0],[.01,.03]],6,h))}});
function showDraw(){""")
a=s.index("const TINM=mk(");b=s.index(",WATM=mk(",a);s=s[:a]+"const "+s[b+1:]
r("draw(S.show==='key'?KEYM","""if(S.show==='tin'){const m=mul(T(...P),RY(cam.yaw+PI+sin(tm*.7)*.14),RX(-cam.pitch+.95),Sc(.7));draw(TRAY,'white',m,ONE,.12);draw(WATM,'white',mul(m,T(-.17,-.02,-.06),RY(.5)),ONE,.3);draw(MS.ring,'white',mul(m,T(-.13,-.034,.12),Sc(1.1)),[.95,.76,.34],.4);draw(RIBM,'cloth',mul(m,T(.05,-.02,.09),RY(-.4),Sc(1.15)),ONE,.3);draw(MS.shoe,'white',mul(m,T(.17,.0,-.03),RY(2.6),Sc(.95,.75,.75)),[.52,.3,.24],.22);return}
draw(S.show==='key'?KEYM""")
# ---- the firefly
r("/* ============ the swamp ============ */","""/* ============ the firefly ============ */
const FLYP=[[43.1,.8,23.45],[45.2,.85,21.9],[42.75,.85,24.75],[44.75,.9,26.75]],TOY=[[43.1,23.5],[45.2,21.9]];
function flyTick(dt){const q=S.ff||(S.ff={a:0,on:0,u:12,x:0,y:1.3,z:0,k:0,n:S.fam?4:0,l:S.fam?[1,1,1,1]:[0,0,0,0],t:0,w:S.fam?9:0});if(S.fam&&!q.x)[q.x,q.y,q.z]=FLYP[0];S.fw=lerp(S.fw||0,clamp((pl.x-4.5)/8),min(1,dt*1.5));
const b=abs(angd(pl.yaw,PI/2));
/* you have to stand there and look for a while */
if(!q.on){if(S.fam===15)return;if(pl.x<8.4&&pl.x>-3&&pl.z>10&&pl.z<36&&b<.8)q.a+=dt;else q.a=max(0,q.a-dt*.35);if(q.a>3.6){q.on=1;q.u=12.5;q.x=pl.x+12;q.z=lerp(pl.z,fz(13),.45);q.y=1.5;q.w=0;A.t(1318,1.6,.02,'sine',1320)}return}
q.w+=dt;const d=hypot(q.x-pl.x,q.z-pl.z);if(!q.c&&q.w>2.2&&b<.9){q.c=1;cap('Is that a firefly?',0,3.6)}
let to;if(q.n){to=FLYP[0]}else{/* it keeps ahead of you, and waits when you fall behind */
if(d<6.5&&q.w>1.5)q.u+=dt*(d<4.5?4.6:3.3);else if(d>15&&q.u>pl.x+13)q.u-=dt*2;q.u=max(q.u,12.5);to=[q.u,1.25+.3*sin(tm*.8),fz(min(q.u,42))+.9*sin(q.u*.35)];if(q.u>40.5&&hypot(pl.x-FCX,pl.z-FCZ)<8.5){q.n=1;q.t=0}}
const sp=min(1,dt*(q.n?.9:1.5));q.x=lerp(q.x,to[0],sp);q.y=lerp(q.y,to[1],sp);q.z=lerp(q.z,to[2],sp);
if(q.n){q.t+=dt;q.l[0]=1;for(let i=1;i<4;i++)if(q.n===i&&q.t>1.5*i+.6){q.n=i+1;A.t([1175,988,880][i-1],2.6,.035,'sine')}for(let i=1;i<4;i++)q.l[i]=min(1,q.l[i]+(q.n>i?dt*.7:0))}}
const flyAt=i=>{const q=S.ff,p=i?FLYP[i]:[q.x,q.y,q.z],a=i*2.1;return[p[0]+.1*sin(tm*1.7+a)+.04*sin(tm*5.3+a),p[1]+.07*sin(tm*2.3+a),p[2]+.1*cos(tm*1.4+a)]},flyB=i=>{const q=S.ff;return(i?q.l[i]:clamp(q.w/1.8))*(calm?1:clamp(.72+.55*sin(tm*(1.5+i*.23)+i*2)+.12*sin(tm*9+i)))};
function flyDraw(){if(cam.x>30){for(const p of DEAD)person(p);draw(DOLL,'cloth',mul(T(TOY[0][0],.03,TOY[0][1]),RY(-2.2),RX(-.5)),ONE);draw(BEAR,'fur',mul(T(TOY[1][0],.0,TOY[1][1]),RY(-1.2),RZ(.16),Sc(1.05)),[1.5,1.45,1.4]);draw(MS.shoe,'white',mul(T(TOY[1][0]-.38,.045,TOY[1][1]+.12),RY(.9),Sc(.62)),[.52,.3,.24]);
/* leaves on top of them */for(let i=0;i<34;i++){const p=DEAD[i%2],a=i*2.4,q=.1+(i%7)*.13;draw(MS.cube,'white',mul(T(p.x+sin(p.yaw)*(i%2?1:-1)*q*1.1+sin(a)*.17,.27-abs(sin(a))*.13,p.z+cos(p.yaw)*(i%2?1:-1)*q*1.1+cos(a)*.17),RY(a),RX(.2*sin(a))
,Sc(.14,.007,.1)),[[.36,.2,.1],[.42,.27,.12],[.28,.17,.1]][i%3])}}
const q=S.ff;if(!q||!q.on&&!q.n)return;gl.uniform1f(U.fd,.0);for(let i=0;i<(q.n||1);i++){const p=flyAt(i),b=flyB(i);if(b<.03)continue;const d=hypot(p[0]-cam.x,p[1]-cam.y,p[2]-cam.z),k=max(1,d/9),a=aim(cam,p);draw(MS.ball,'white',mul(T(...p),Sc(.011*k*(.6+.4*b))),[1,1,.96],1);
gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.depthMask(false);draw(haloM,'halo',mul(T(...p),RY(a.yaw+PI),RX(a.pitch),Sc(.42*k*(.7+.3*b))),[.85*b,.95*b,.9*b],1);gl.depthMask(true);gl.disable(gl.BLEND)}gl.uniform1f(U.fd,lerp(.05,.085,S.fw||0))}
const haloM=mk(d=>{for(const v of[[-1,-1],[1,-1],[1,1],[-1,-1],[1,1],[-1,1]])d.v.push(v[0]*.5,v[1]*.5,0,0,0,1,v[0]*.5+.5,v[1]*.5+.5,1,1,1)});
/* what's under each of them. bit, what you see */
async function look4(b,x,y,z,t){cut(1);const c={x:pl.x,y:1.35,z:pl.z},a=[x,y,z];await camTo(.8,{...c,...aim(c,a),fov:40});await say('',t);const all=(S.fam|b)===15&&S.fam!==15;S.fam|=b;save();if(all){S.quiet=1;await wait(.7);if(S.tb){A.s('sting',.45);await say('','I\\'ve seen what\\'s missing. It\\'s in his tin.')}else await say('','Somebody took a little something from every one of them.');S.quiet=0}await back(.5);cut(0)}
/* ============ the man in the cabin ============ */
async function tinLook(){cut(1);const c={x:.95,y:.75,z:.15};A.n(.4,.2,500,200,'bandpass');await camTo(1,{...c,...aim(c,[1.98,.06,-.32]),fov:44});A.n(.12,.3,2400,900,'bandpass');await wait(.4);S.show='tin';await say('','A pocket watch. A wedding ring. A red ribbon. One little shoe.');S.show=0;const n=S.tb;S.tb=1;save();
if(S.fam===15){S.quiet=1;A.s('sting',.5);await say('','They\\'re from the clearing.');S.quiet=0}real.stare=1;const h=headPos(real),y0=real.hy,p0=real.hp;await tween(.5,t=>{real.hy=lerp(y0,.55,t);real.hp=lerp(p0,.32,t)});await camTo(.9,{...c,...aim(c,h),fov:36});await wait(1.1);if(!n)await say('','He\\'s stopped moving.');await back(.6);tween(1.5,t=>{real.hy=lerp(.55,0,t);real.hp=lerp(.32,.2,t)});cut(0);if(!n&&S.fam!==15)cap('Who keeps one shoe?',0,4)}
const canFeed=()=>S.pot===1&&S.cab&&!S.sv;
async function feedReal(){const me=run,m=real,N='Man in the cabin';cut(1);m.stare=1;const c={x:.75,y:1.32,z:-1.0};await camTo(.9,{...c,...aim(c,headPos(m)),fov:44,sy:-.14});S.show='bot';const k=await say('','You hold out the bottle.',['Give it to him','Keep it']);S.show=0;if(k!==0){await back(.5);cut(0);return}
S.quiet=1;if(m.wrapK>0){const w0=m.wrapK;m.aL=[1.45,2.0,-.1];await tween(1.8,t=>{m.wrapK=w0*(1-t);if(random()<.12)A.n(.05,.1,2600,1200)},t=>t);m.aL=null;m.wrapK=0}await say('','He writes something. "What does it do?"',['It\\'s a new face. It\\'s permanent']);await wait(.8);const lip=()=>reach(m,xf(bodyM(m).hd,[-.03,-.18,.16]));await tween(1,t=>{const b=lip(),a=[.4,.9,.1];m.aR=a.map((v,i)=>lerp(v,b[i],t))});await tween(.9,t=>{m.hp=lerp(.2,-.35,sin(t*PI*.9));m.aR=lip()});A.gulp();await tween(.5,t=>{m.aR=[lerp(1.6,.4,t),lerp(2,.6,t),.1]});m.aR=null;await wait(1);
A.t(98,3,.3,'sawtooth',62);A.drone(.3,1);let j=0;await tween(1.6,t=>{m.hr=calm?0:sin(tm*34)*.09*t;m.lean=.25+.2*t;m.aR=[1.5*t,2.05*t,-.35*t];m.aL=[1.45*t,2.1*t,-.3*t];if(floor(t*8)!==j){j=floor(t*8);A.crack()}track(m,.14)()});dark=.03;await wait(.5);Object.assign(m,{f:FC.rip,sk:null,J:null,noeyes:0,hr:0,lean:.4,hp:.5,aR:[1.5,2.05,-.35],aL:[1.45,2.1,-.3]});A.drone(0,.6);dark=1;await wait(.6);
/* he sits up, and he's nobody you'd look at twice */
await tween(2.2,t=>{m.lean=lerp(.4,.04,t);m.hp=lerp(.5,0,t);m.aR=[lerp(1.5,.6,t),lerp(2.05,1.1,t),lerp(-.35,.05,t)];m.aL=[lerp(1.45,.5,t),lerp(2.1,1.0,t),lerp(-.3,.05,t)];track(m,.12)()});m.aR=m.aL=null;await camTo(.7,{fov:34});await wait(.7);await say(N,'There he is.');await say(N,'You don\\'t know how hard it is, knocking on a door without a face.');
/* the tin */
await camTo(.7,{fov:50,sy:-.1});await tween(.9,t=>{m.lean=lerp(.04,.75,t);m.aR=[lerp(.3,.5,t),.3,.1]});A.n(.4,.25,500,200,'bandpass');await wait(.3);await tween(.9,t=>{m.lean=lerp(.75,.06,t);m.aR=[lerp(.5,.75,t),lerp(.3,1.3,t),-.05]});S.show='tin';if(S.fam===15){A.s('sting',.5);await say('','The watch. The ring. The ribbon. The little shoe.')}else await say('','A pocket watch. A wedding ring. A red ribbon. One little shoe.');S.show=0;await camTo(.6,{...aim(cam,headPos(m)),fov:36,sy:-.14});await say(N,'I like to keep something from everybody I stay with.');
await say(N,S.fam===15?'You found them, didn\\'t you? I can always tell.':'Nice people. They\\'ll open up to a kind face.');await say(N,'Now, what have you got that I\\'d want?',['...']);
/* and up he gets */
S.kn=1;A.n(.35,.5,6800,3200,'highpass');m.aR=[.55,1.5,.2,0,0,0,1,0];await wait(.8);A.drone(.35,.6);m.pose='stand';m.sr=2.2;await tween(1.5,t=>{m.x=lerp(2.05,1.55,t);track(m,.16)()});await wait(.4);A.n(.25,.4,900,120);S.dk=1;dark=.0;await wait(1.3);A.step(.3);await wait(.55);A.step(.45);await wait(.5);
Object.assign(cam,{...c,x:.4});S.kn=2;m.x=cam.x+.95;m.z=cam.z-.05;m.yaw=-PI/2;m.lean=.12;m.hp=.1;Object.assign(cam,aim(cam,headPos(m)));cam.fov=64;cam.pitch+=.12;cam.sy=0;m.J=null;m.aR=[2.55,1.0,.2,0,0,0,1,0];dark=.75;A.s('beat',1.4);await wait(.55);A.n(.3,1,7200,1800,'highpass');rumble(500,1,1);m.aR=[1.0,.35,-.15,0,0,0,1,0];await tween(.13,t=>{m.lean=.12+.3*t});$('#fade').style.opacity=1;dark=1;S.kn=S.dk=0;A.gulp();A.drone(0,.05);await wait(1.9);if(run===me)over('ripper')}
/* ============ the swamp ============ */""")
r("swTick(dt);if(mode!=='play')return;","swTick(dt);if(mode!=='play')return;flyTick(dt);")
r("siren:['Drowned',","ripper:['Cut','He had such a kind face.'],siren:['Drowned',")
r("f==='siren'?'Back to the road'","f==='siren'?'Back to the road':f==='ripper'?'Back to his door'")
r(":again0;el('#over',1)",":f==='ripper'?()=>{$('#again').onclick=again0;resume();$('#fade').style.opacity=1;go('out',0,OZ-1.8,0)}:again0;el('#over',1)")
# uses
r("const USE={out:[","""const USE={out:[{x:43.1,z:23.5,r:1.9,l:()=>'Look at the doll',on:()=>S.ff&&S.ff.n>1,f:()=>look4(1,43.1,.2,23.5,'Somebody\\'s doll. The ribbon\\'s been pulled out of her hair.')},{x:45.2,z:21.9,r:1.9,l:()=>'Look at the bear',on:()=>S.ff&&S.ff.n>2,f:()=>look4(2,45.0,.15,21.95,'A teddy bear, and one little shoe. There\\'s only the one.')},{x:42.85,z:24.75,r:2,l:()=>'Look at her',on:()=>S.ff&&S.ff.n>2,f:()=>look4(4,43,.12,24.45,'She was reaching for something. There\\'s a pale mark where her ring used to be.')},{x:44.75,z:26.7,r:2.1,l:()=>'Look at him',on:()=>S.ff&&S.ff.n>3,f:()=>look4(8,44.6,.2,26.95,'There\\'s a watch chain on his vest. No watch on the end of it.')},""")
r("cab:[{x:0,z:2.9,r:1.5","cab:[{x:1.9,z:-.28,r:1.7,l:()=>'Look under the cot',f:()=>tinLook()},{x:0,z:2.9,r:1.5")
r("l:()=>S.cab?'Check on him':'Go to him',f:()=>S.cab?","l:()=>canFeed()?'Offer him the bottle':S.cab?'Check on him':'Go to him',f:()=>canFeed()?feedReal():S.cab?")
# light
r("const k=S.sw||0,m=(a,b)=>a.map((v,i)=>lerp(v,b[i],k)),q=S.si;","const k=S.sw||0,fw=S.fw||0,m=(a,b,c=[.2,.21,.25])=>a.map((v,i)=>lerp(lerp(v,b[i],k),c[i],fw)),q=S.si;")
r("m([.36,.25,.25],[.52,.58,.5])","m([.36,.25,.25],[.52,.58,.5],[.31,.32,.38])");r("m([.17,.11,.11],[.23,.27,.22])","m([.17,.11,.11],[.23,.27,.22],[.14,.145,.18])");r("m([.3,.22,.2],[.26,.32,.27])","m([.3,.22,.2],[.26,.32,.27],[.2,.21,.26])");r("m(OFC,SFC)","m(OFC,SFC,FFC)")
r("gl.uniform1f(U.fd,lerp(.05,.068,k));li.push(","gl.uniform1f(U.fd,lerp(lerp(.05,.068,k),.085,fw));if(S.ff&&(S.ff.on||S.ff.n))for(let i=0;i<(S.ff.n||1);i++){const p=flyAt(i),b=flyB(i);li.push([...p,3.6,.75*b,.85*b,.8*b])}li.push(")
r("SFC=[.15,.19,.155]","SFC=[.15,.19,.155],FFC=[.15,.16,.19]")
r("draw(m,t);gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(-3,-60);draw(mudM","draw(m,t);gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(-3,-60);draw(mudM")
s=s.replace("gl.uniform1f(U.fd,lerp(.05,.068,S.sw||0))","gl.uniform1f(U.fd,lerp(lerp(.05,.068,S.sw||0),.085,S.fw||0))")
r("swDraw();if((S.sw||0)<.6){","swDraw();flyDraw();if((S.sw||0)<.6&&(S.fw||0)<.6){")
r("if(scn==='out'&&S.sw){","if(scn==='out'&&S.fw){v*=1-.8*S.fw;n*=1-.75*S.fw}\nif(scn==='out'&&S.sw){")
# the closed tin, under the cot, and his knife
r("if(scn==='dep')person(MP[3]);if(scn==='room')","if(scn==='cab'){if(S.show!=='tin'){draw(MS.cube,'white',mul(T(1.98,.05,-.32),RY(.25),Sc(.4,.1,.27)),[.36,.34,.3]);draw(MS.cube,'white',mul(T(1.98,.098,-.32),RY(.25),Sc(.415,.018,.285)),[.46,.43,.37])}if(S.kn&&real.grip){const h=real.grip,H=real.hand,M=mul(T(...h),RY(real.yaw),RX(S.kn>1?-.75:-2.5));draw(MS.cube,'white',mul(M,T(0,-.2,0),Sc(.044,.32,.012)),[.84,.9,.96],.6);draw(MS.cube,'wood',mul(M,T(0,.02,0),Sc(.036,.13,.028)),[.22,.14,.1])}}if(scn==='dep')person(MP[3]);if(scn==='room')")
# skip list
r("['Mr. Sly and the badge',","['The firefly','Off to the left of the road. Look into the trees a while.',{...DONE,key:1,tr:3,sct:1},()=>go('out',path(17),17,PI/2-.25)],\n['Mr. Sly and the badge',")
r("['The little man','Guess his name.'","['The bottle and the cabin','Give it to the wrong man.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,pot:1,fam:15,tb:1},()=>go('cab',0,2.1,PI)],\n['The little man','Guess his name.'")
r("await fade(1,.45);scn=to;","await fade(1,.45);scn=to;if(to==='out'){S.ff=S.si=null;S.sw=S.fw=0}")
open(p,'w').write(s)
