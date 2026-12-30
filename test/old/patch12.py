p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# ---- faces: one with nothing on it, and what is under the stolen one
r("const soft=(a,b,r,c,sy=1)=>{const[X,Y]=Q(a,b);","if(o.blank){for(let i=0;i<9;i++){x.strokeStyle='rgba(120,60,50,.35)';x.lineWidth=1.4;x.beginPath();x.moveTo(R(200,310),R(70,90));x.lineTo(R(200,310),R(150,190));x.stroke()}spk(x,w,h,2200,.14);return}\nconst soft=(a,b,r,c,sy=1)=>{const[X,Y]=Q(a,b);")
r("nob:F('#d6cfc0'","blank:F('#cdb9a8','',{blank:1,nose:.12,gaunt:.15,chin:.4,brow:0}),raw:face({rx:.106,ry:.158,rz:.12,nose:.12,gaunt:1.3,taper:.75,chin:.8,skin:'#8f2f26',hairc:'',bald:1,mouth:1,sock:25,sd:.92,old:3,U:40,V:50}),\nnob:F('#d6cfc0'")
r("const SC={};","""const real=mkP({name:'Man in the cabin',f:FC.blank,x:2.05,z:-1.15,y:.02,yaw:-PI/2,pose:'sit',coat:[.36,.33,.28],pants:[.22,.19,.16],shirt:[.6,.56,.48],lean:.25,hp:.2,noeyes:1,wrapK:1,hide:0});
/* the board: every face it ever wore */
tex('tin',64,80,(x,w,h)=>{fill(x,'#2a2119',w,h);x.fillStyle='#b9a88a';x.fillRect(4,4,56,72);x.save();x.beginPath();x.ellipse(32,40,24,32,0,0,7);x.clip();fill(x,'#4a3b2a',w,h);x.drawImage(FC.nob.cv,186,34,140,170,8,6,48,62);x.fillStyle='rgba(110,80,40,.28)';x.fillRect(0,0,w,h);x.restore();spk(x,w,h,160,.25)},false);
const BP=[[.09,.26],[.19,.68],[.29,.3],[.38,.74],[.47,.28],[.55,.66],[.65,.3],[.78,.62],[.915,.36]];
tex('board',512,256,(x,w,h)=>{fill(x,'#6d4c2f',w,h);spk(x,w,h,2600,.35,3);x.strokeStyle='#2c1a10';x.lineWidth=10;x.strokeRect(0,0,w,h);for(let i=0;i<9;i++){x.fillStyle=pick(['#cbbd98','#d8cba8']);x.save();x.translate(R(30,480),R(25,230));x.rotate(R(-.3,.3));x.fillRect(-22,-14,44,28);x.fillStyle='#5a4a3a';for(let k=0;k<4;k++)x.fillRect(-18,-9+k*6,R(18,36),1.5);x.restore()}
const G=['#b98a68','#9c6a4c','#cf9c78','#c9a58a','#a87a58','#d8b29a','#8a5c42'].map((k,i)=>F(k,pick(['#20140e','#4a2c14','#77706a','#1a1210']),{beard:i%3===1,stash:i%3===2,longh:i%2,old:1+i%4,brow:R(-.6,1),nose:R(.7,1.5)}).cv);
BP.forEach(([u,v],i)=>{x.save();x.translate(u*w,v*h);x.rotate([-.08,.05,.1,-.05,.07,-.1,.04,-.03,.09][i]);x.fillStyle='#d9ceb0';x.fillRect(-25,-32,50,64);x.fillStyle='#3a2d20';x.fillRect(-21,-28,42,50);x.save();x.beginPath();x.rect(-21,-28,42,50);x.clip();if(i<8)x.drawImage(i<7?G[i]:FC.nob.cv,190,38,132,166,-19,-26,38,48);else{x.fillStyle='#6a5236';x.fillRect(-21,-28,42,50);x.fillStyle='#15100c';x.fillRect(-15,2,30,24);x.beginPath();x.ellipse(0,-5,9,11,0,0,7);x.fill();x.fillRect(-16,-13,32,4);x.fillRect(-9,-22,18,10)}x.fillStyle='rgba(120,84,40,.3)';x.fillRect(-21,-28,42,50);x.restore();if(i<7){x.strokeStyle='#a01812';x.lineWidth=5;x.lineCap='round';x.beginPath();x.moveTo(-17,-24);x.lineTo(17,20);x.moveTo(17,-25);x.lineTo(-16,19);x.stroke()}x.restore()});
x.strokeStyle='#c0201a';x.lineWidth=2.2;x.beginPath();BP.forEach(([u,v],i)=>x[i?'lineTo':'moveTo'](u*w,v*h-30));x.stroke();for(const[a,b]of[[0,3],[2,5],[1,4],[4,7],[3,6]]){x.lineWidth=1.2;x.beginPath();x.moveTo(BP[a][0]*w,BP[a][1]*h-30);x.lineTo(BP[b][0]*w,BP[b][1]*h-30);x.stroke()}for(const[u,v]of BP){x.fillStyle='#d8b23a';x.beginPath();x.arc(u*w,v*h-30,3.4,0,7);x.fill()}},false);
const SC={};""")
# ---- drawing extras: bandages, seam, collar, a head that comes off
r("for(const q of[-1,1])draw(MS.ball,'white',mul(hd,T(q*p.f.rx*1.0,.012,-.008)","if(p.wrapK>0){for(let i=0;i<9;i++){if(i/9>=p.wrapK)break;draw(bandM,'cloth',mul(hd,T(0,-.115+i*.03,0),RZ(sin(i*2.1)*.13),RX(cos(i*1.7)*.1),Sc(1.05*sqrt(max(.12,1-((-.115+i*.03)/.185)**2)),1,1.12*sqrt(max(.12,1-((-.115+i*.03)/.185)**2)))),i%2?[.86,.82,.72]:[.78,.73,.62])}}\nif(p.seam){draw(MS.tube,'cloth',mul(t,T(0,.665,-.018),Sc(.155,.13,.165)),p.coat.map(v=>v*.82));for(let i=0;i<15;i++){const a=(i/14-.5)*3.6;draw(MS.cube,'white',mul(t,T(sin(a)*.0535,.672-cos(a)*.012,cos(a)*.056-.018),RY(a),RZ(i%2?.5:-.5),Sc(.004,.024,.004)),[.12,.03,.03])}}\nif(!p.noeyes&&!(p.f===FC.raw))for(const q of[-1,1])draw(MS.ball,'white',mul(hd,T(q*p.f.rx*1.0,.012,-.008)")
r("for(const e of p.f.eyes){const E=xf(hd,e)","if(!p.noeyes)for(const e of p.f.eyes){const E=xf(hd,e)")
r("const HO=mk(","const bandM=mk(g=>g.soft([[.112,-.02],[.121,-.012],[.122,.012],[.112,.022]],14,ONE,3));\nconst HO=mk(")
r("const MP=MK.map((d,i)=>PE['m'+i]=mkP({...d,...KN[i],left:d.wal,sus:0,hands:0}));","const MP=MK.map((d,i)=>PE['m'+i]=mkP({...d,...KN[i],left:d.wal,sus:0,hands:0}));MP[4].seam=1;MP[4].f0=MP[4].f;")
# ---- the cabin
r("const curt=mk(","""SC.cab=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),d=[.26,.16,.1];w.quad([-3,0,3],[3,0,3],[3,0,-3],[-3,0,-3],[.32,.22,.15],5,6);w.quad([-3,2.5,-3],[3,2.5,-3],[3,2.5,3],[-3,2.5,3],[.2,.13,.09],5,6);
for(const[a,b,c,e]of[[-3,-3,3,-3],[3,-3,3,3],[3,3,-3,3],[-3,3,-3,-3]])w.quad([a,0,b],[c,0,e],[c,2.5,e],[a,2.5,b],[.42,.28,.18],4,2.4);for(let i=0;i<7;i++)for(const x of[-2.96,2.96])w.box(x,.12+i*.36,0,.1,.09,6,[.24,.15,.1],1);
G('board').quad([-2.25,.85,-2.95],[1.05,.85,-2.95],[1.05,2.35,-2.95],[-2.25,2.35,-2.95],[1,1,1]);
w.box(2.35,.28,-1.2,1.05,.14,2.3,d,1);for(const z of[-2.25,-.15])for(const x of[1.9,2.8])w.box(x,0,z,.09,.3,.09,d);G('cloth').box(2.35,.42,-1.2,1,.12,2.25,[.44,.38,.3],2);G('cloth').box(2.4,.54,-2,.8,.12,.4,[.6,.55,.45],1);for(let i=0;i<7;i++)W.box(1.9+((i*37)%10)*.08,.545,-1.6+((i*53)%14)*.1,.09,.006,.07,[.35,.05,.04]);col(1.75,3,-2.45,.05);
w.box(-1.9,.7,1.1,1.2,.07,.8,d,1);for(const q of[-1,1])for(const z of[.8,1.4])w.box(-1.9+q*.5,0,z,.07,.7,.07,d);at(T(-1.9,.77,1.1),()=>{W.lathe([[.09,0],[.07,.04],[.03,.06],[.03,.12]],8,[.5,.4,.2]);W.lathe([[.05,.12],[.075,.2],[.04,.32]],8,[2.4,1.9,1])});col(-2.5,-1.3,.7,1.5);
for(let i=0;i<4;i++)w.box(-2.94,1+i*.22,-.9,.06,.17,1.1,[.36,.25,.17],1);w.box(1.7,0,2.4,.8,1.1,.6,[.3,.2,.13],1);col(1.3,2.1,2.1,2.7);for(let i=0;i<6;i++)G('cloth').box(-2.6+((i*31)%7)*.2,.0,-2.3+((i*17)%6)*.2,.3,.03,.12,[.7,.64,.54],1);
w.box(0,0,2.97,1.2,2.15,.06,d);w.box(0,.05,2.93,1,2.05,.06,[.38,.22,.14],1.4);col(-4,-3,-4,4);col(3,4,-4,4);col(-4,4,-4,-3);col(-4,4,3,4)});
const curt=mk(""")
r("bsh:[[.62,.7,.66],","cab:[[.56,.42,.28],[.38,.27,.18],[.06,.04,.025],.03],bsh:[[.62,.7,.66],")
r("if(scn==='lob')li.push(","if(scn==='cab')li.push([-1.9,1.2,1.1,4.6,1.5*fl,1.1*fl,.55*fl],[-.6,1.9,-1.7,3.2,.9*fl,.7*fl,.4*fl],[1.4,1.5,-.9,2.6,.7,.55,.36]);\nif(scn==='lob')li.push(")
r("if(scn==='lob'||scn==='hall')person(rec);","if(scn==='lob'||scn==='hall')person(rec);if(scn==='cab'){person(real);if(real.tin)draw(tinM,'tin',mul(T(...real.grip),RY(real.yaw),RX(-.12),T(0,-.02,.03)),ONE,.2)}")
r("const holeM=mk(","const tinM=mk(g=>g.quad([-.075,-.02,0],[.075,-.02,0],[.075,.17,0],[-.075,.17,0]));\nconst holeM=mk(")
r("[osc,rec])])p.hide","S.chase?[MP[4]]:[osc,rec,real])])p.hide")
r("person(rider);if(cam.fov>20)","person(rider);if(S.chase){person(MP[4]);if(S.peel>0)peel(MP[4])}if(cam.fov>20)")
r("{ripDraw(p,S.sp);continue}","{ripDraw(p,S.sp);continue}if(p===MP[4]&&S.peel>0){person(p);peel(p);continue}")
# ---- state
r("rump:0,debt:0,","rump:0,debt:0,board:0,cab:0,conf:0,chase:0,peel:0,ct:0,");r("debt:S.debt,","debt:S.debt,board:S.board,cab:S.cab,conf:S.conf,")
r("said:['Swallowed',","face:['Gone','Something in Mercy is wearing your face.'],hunt:['To be continued','You led the judge his monster.'],said:['Swallowed',")
r("['man','lou','door'].includes(f)","['man','lou','door','hunt'].includes(f)")
r("if(S.rump===2){LM.hide=1;S.hole=1}","if(S.rump===2){LM.hide=1;S.hole=1}if(S.conf)MP[4].hide=1;")
r("for(const m of MP){goHome(m);","MP[4].f=MP[4].f0;MP[4].seam=1;Object.assign(MP[4],{mo:0,gape:0,smile:0,hr:0,lean:0,es:0});Object.assign(real,{J:null,wrapK:1,tin:0,aR:null,aL:null,lean:.25,hp:.2,hr:0,hy:0});for(const m of MP){goHome(m);")
r("const m=S.mark=MP[S.mi++%MP.length];","while(MP[S.mi%MP.length].hide)S.mi++;const m=S.mark=MP[S.mi++%MP.length];")
# ---- he sends you
r("await say(n.name,'So you owe me. And you\\'re going to work it off.');","await say(n.name,'So you owe me. There\\'s a man hiding in a cabin past the gate. He\\'s hurt already. Go finish him.');")
r("cap('You owe Nobody.',0,5)}","cap('A cabin, south, past the gate.',0,5)}")
r("const ARR={town:()=>","const ARR={cab:()=>S.board?S.cab?null:[1.75,1.9,-1.15]:[-.6,2.45,-2.3],town:()=>S.debt&&!S.conf?S.cab?[0,3.4,-11.8]:[0,2.7,15.4]:")
r("sal:()=>S.door===2?","sal:()=>S.cab&&!S.conf?[MP[4].x,2.15,MP[4].z]:S.door===2?")
r("if(S.ch2){if(pl.z>14.6){pl.z=14.3;note(","if(S.chase){chase(dt);return}if(S.ch2){if(pl.z>14.6&&S.debt&&!S.conf){go('cab',0,2.1,PI,S.cab?'':'A cabin. Somebody\\'s breathing in there.');return}if(pl.z>14.6){pl.z=14.3;note(")
r("bsh:[{x:.2,z:3.9,r:1.6,","cab:[{x:0,z:2.9,r:1.5,l:()=>'Leave',f:()=>go('town',0,13.2,PI)},{x:-.6,z:-2.9,r:2.6,l:()=>'Look at the board',f:board},{x:1.9,z:-1.15,r:2,l:()=>S.cab?'Check on him':'Go to him',f:()=>S.cab?note('He just keeps holding up the picture.'):S.board?theReal():note('His whole head is wrapped up. He\\'s watching you anyway. He\\'s pointing at the wall.')}],\nbsh:[{x:.2,z:3.9,r:1.6,")
r("on:()=>S.mark!==m,f:()=>chat(m)})","on:()=>S.mark!==m&&!m.hide,f:()=>m===MP[4]&&S.cab&&!S.conf?confront():chat(m)})")
r("scn==='town'?3.1:2.3","S.chase?3.95:scn==='town'?3.1:2.3")
# ---- the scenes
r("/* the judge's real name. One place to change it */","""/* ============ the cabin, and the thing with somebody else's face ============ */
const bp=i=>[-2.25+BP[i][0]*3.3,2.35-BP[i][1]*1.5,-2.95];
async function board(){cut(1);const see=async(i,d,z=.95,f=46)=>{const q=bp(i),c={x:q[0],y:q[1]+.02,z:-2.95+z};await camTo(d,{...c,yaw:PI,pitch:0,fov:f,sy:-.16})};await see(0,1,1.05);await wait(.5);A.drone(.12,2);for(let i=1;i<7;i++){A.n(.05,.12,1500,500);await see(i,.62)}await say('','They\\'re all crossed out.');await see(7,1,.75);A.bell();await wait(.5);await say('','All but him. That\\'s Nobody.');await see(8,1.5,.7);A.drone(.35,.4);await wait(.6);await say('','The string keeps going. The last one is me.');S.board=1;save();await back(.6);A.drone(.06);cut(0);cap('Behind you, the man on the cot is trying to sit up.',0,4)}
async function theReal(){cut(1);const m=real;m.stare=1;const c={x:.75,y:1.32,z:-1.0};await camTo(.9,{...c,...aim(c,headPos(m)),fov:50,sy:-.12});await wait(.5);
/* he holds up a picture */
m.tin=1;m.aR=[.95,1.35,-.05];A.n(.2,.15,900,300);await wait(1.2);await camTo(.8,{...aim(c,[m.grip[0],m.grip[1]+.08,m.grip[2]]),fov:27});await wait(.9);await say('','Nobody\\'s face again.');await camTo(.8,{...aim(c,headPos(m)),fov:38});
/* and unwraps */
m.aL=[1.45,2.0,-.1];A.drone(.2,3);await tween(3.4,t=>{m.wrapK=1-t;m.hr=(calm?0:sin(t*22)*.05);if(random()<.12)A.n(.05,.1,2600,1200);track(m,.08)()},t=>t);m.aL=null;m.hr=0;A.t(1180,3,.05,'sine',1240);await camTo(1.8,{fov:25});await wait(.9);await say('','There\\'s nothing there. Somebody took it.');S.cab=1;save();await back(.6);A.drone(.06);cut(0);cap('Go back to the saloon. Get close to Nobody. Look at his neck.',0,6)}
/* peeling: the skin he had on, sliding off into his hand */
function peel(p){const k=S.peel,{hd}=bodyM(p),h=xf(hd,[0,0,0]),g=p.grip,q=ease(clamp(k*1.15)),P=[0,1,2].map(i=>lerp(h[i],g[i],q)),n=[sin(p.yaw),0,cos(p.yaw)],M=mul(T(P[0]+n[0]*(.05+.05*sin(q*PI)),P[1]-.05*q,P[2]+n[2]*(.05+.05*sin(q*PI))),RY(p.yaw+q*.5),RZ(-q*.75+(calm?0:sin(tm*7)*.04*q)),RX(.35*q),Sc(p.h*p.hs),Sc(1.05*(1-.12*q),1+.32*sin(q*PI)+.12*q,lerp(1.04,.3,min(1,q*2.2)))),c=[P[0]-n[0]*.02*(1-q),P[1],P[2]-n[2]*.02*(1-q)];
gl.uniform4f(U.cp,n[0],n[1],n[2],-(n[0]*c[0]+n[2]*c[2]));draw(p.f0.m,p.f0.t,M);for(const e of p.f0.eyes)draw(MS.ball,'white',mul(M,T(e[0],e[1],e[2]+.004),Sc(.017,.014,.012)),[.03,.0,.0]);gl.uniform4f(U.cp,0,0,0,1)}
async function confront(){cut(1);S.quiet=1;const n=MP[4];n.stare=1;const y0=n.yaw;await tween(.4,t=>n.yaw=y0+angd(y0,atan2(pl.x-n.x,pl.z-n.z))*t);n.aR=null;await faceUp(n,.6,.95,40);await wait(.6);
/* the neck */
const nk=xf(bodyM(n).t,[0,.665,.05]);await camTo(1.4,{...aim(cam,nk),fov:13,sy:0});A.t(1180,2,.05,'sine',1230);await wait(.8);await say('','Stitches. All the way around.');await camTo(.35,{...aim(cam,headPos(n)),fov:38,sy:-.14});await say(n.name,'You went and talked to him.');cam.sy=0;A.drone(.35,1);await wait(.7);
const q={x:cam.x+sin(n.yaw)*.45,z:cam.z+cos(n.yaw)*.45};await camTo(.9,{...q,fov:48});n.aR=[1.55,2.05,-.35];n.aL=[1.5,2.1,-.3];await wait(.9);
/* off it comes */
Object.assign(n,{f:FC.raw,mo:0,gape:0,smile:.5,es:.0175,eem:.7});S.peel=.001;for(let i=0;i<14;i++)A.n(.09,.3,R(500,1800),R(150,500),'bandpass',i*R(.1,.16));A.t(95,2,.3,'sawtooth',50);await tween(2.1,t=>{S.peel=max(.001,t);n.hr=(calm?0:sin(t*30)*.07)-.12*sin(t*PI);n.aR=[lerp(1.55,.95,t),lerp(2.05,1.2,t),lerp(-.35,.35,t)];n.aL=[lerp(1.5,.3,t),lerp(2.1,.5,t),lerp(-.3,.1,t)];track(n,.12)()},t=>t);n.seam=0;await wait(.6);
await tween(.5,t=>{n.smile=lerp(.5,1.35,t);n.mo=t});await cackle(2.4,n);await say(n.name,'That one was wearing out anyway.');await cackle(1.5,n);await say(n.name,'I like yours.');
A.wail();const c0={...cam};await tween(.4,t=>{n.gape=.7*t;cam.fov=lerp(c0.fov,30,t);dark=1-t;track(n,.3)()});$('#fade').style.opacity=1;dark=1;startChase()}
const cackle=async(d,q)=>{laugh(floor(d/.135),260);await tween(d,t=>{const w=sin(tm*42);q.mo=.75+.25*w;q.gape=.12+.12*w;q.hr=sin(tm*7)*.3;q.hp=-.15+.12*w;track(q,.12)()},t=>t);q.mo=1;q.gape=.04};
function startChase(){const n=MP[4];scn='town';S.chase=1;S.quiet=1;S.ct=0;S.arrow=null;hud();if(A.c)A.wg.gain.value=.12;Object.assign(n,{J:null,x:0,z:-13.1,yaw:0,pose:'stand',gape:.3,mo:1,smile:1.35,aR:[1.2,.5,.2],aL:[1.5,.25,.15],stare:1,hp:0,hr:0,lean:.22,walk:0,hide:0});Object.assign(rider,{J:null,hide:0,x:.2,y:0,z:16.6,yaw:PI,pose:'stand',smile:.2,mo:0,gape:0,hold:'lantern',aR:[.75,1.2,0],aL:null,lean:0,hp:.1,hr:0,walk:0,stare:1,still:0});S.lit=1;
Object.assign(cam,{x:0,z:-10.6,y:1.62,yaw:0,pitch:0,roll:0,fov:66,sx:0,sy:0});fade(0,.25);cut(0);cap('RUN.',1,1.6);A.drone(.55,.2)}
function chase(dt){const n=MP[4];S.arrow=null;S.ct+=dt;const d=hypot(pl.x-n.x,pl.z-n.z);if(S.ct>.7){const sp=clamp(3.35+(d-3)*.16,3.2,4.3);n.yaw+=angd(n.yaw,atan2(pl.x-n.x,pl.z-n.z))*min(1,dt*7);n.x+=sin(n.yaw)*sp*dt;n.z+=cos(n.yaw)*sp*dt;n.walk=1;if(gait(n,sp,dt))A.step(clamp(.6-d*.05,.1,.55));n.hr=calm?0:sin(tm*9)*.2;n.gape=.25+.2*sin(tm*11);if(random()<dt*1.6)laugh(5,R(220,330))}
if(d<.95){caught();return}if(pl.z>10.6)hunted()}
async function caught(){cut(1);const n=MP[4];n.walk=0;await camTo(.22,{...aim(cam,headPos(n)),fov:44});n.aR=[1.6,.2,-.1];n.aL=[1.6,.2,-.1];A.wail();shake=calm?0:.02;await tween(.8,t=>{n.gape=.3+.6*t;cam.fov=lerp(44,24,t);track(n,.35)()});shake=0;$('#fade').style.opacity=1;A.drone(0,.05);for(let i=0;i<8;i++)A.n(.09,.3,R(500,1500),R(150,400),'bandpass',i*.13);await wait(2.2);over('face')}
/* the judge has been standing at the gate the whole time */
async function hunted(){cut(1);const n=MP[4],j=rider;n.walk=0;n.x=pl.x*.3;n.z=min(n.z,pl.z-3.2);A.bell();A.drone(.15,.3);const c={x:pl.x,z:pl.z};await camTo(.7,{...aim(cam,headPos(j)),fov:40});await wait(1.1);await say(j.name,'Step aside.');
const s=pl.x>=.2?1:-1,o={x:.2+s*2.5,z:11.4,y:1.55};camTo(1.5,{...o,fov:56});const look=()=>{const h=headPos(j),k=headPos(n),a=aim(cam,[(h[0]+k[0])/2,(h[1]+k[1])/2-.15,(h[2]+k[2])/2]);cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.1};n.gape=0;n.mo=.2;n.smile=.2;n.hr=0;n.lean=0;n.aR=n.aL=null;n.look=null;
tween(1.6,t=>{n.z=lerp(n.z,8.4,.08);n.x=lerp(n.x,.2,.08);n.yaw+=angd(n.yaw,0)*.15});await walkP(j,[[.2,9.75]],1.35,look);j.yaw=PI;await tween(.8,look,t=>t);j.still=1;n.aR=[1.3,1.6,.2];n.aL=[1.3,1.6,.2];
/* and he eats it */
A.crack();const nz=n.z,nx=n.x;await tween(2,t=>{j.smile=lerp(.2,1.2,t);j.mo=clamp(t*2.5);j.gape=1.15*t;j.hs=1.14*(1+.55*t);j.lean=.35*t;n.lean=-.25*t;n.hr=calm?0:sin(tm*30)*.06*t;look()});A.wail();shake=calm?0:.015;await tween(.75,t=>{const m=mouthPos(j);n.x=lerp(nx,m[0],t);n.z=lerp(nz,m[2]+.05,t);n.y=lerp(0,m[1]-.25,t);n.h=lerp(1,.12,t);n.tip=1.2*t;look()},t=>t*t);n.hide=1;A.gulp();shake=0;await tween(.35,t=>{j.gape=1.15*(1-t);j.hs=1.14*(1+.55*(1-t));look()});j.mo=0;await wait(.5);await tween(1.1,t=>{j.lean=.35*(1-t);j.smile=lerp(1.2,.35,t);look()});await wait(.8);j.still=0;
const jy=j.yaw,ty=atan2(cam.x-j.x,cam.z-j.z);j.yaw=jy;await tween(1.6,t=>{j.yaw=jy+angd(jy,ty)*t;const a=aim(cam,headPos(j));cam.yaw+=angd(cam.yaw,a.yaw)*.12;cam.pitch+=(a.pitch-cam.pitch)*.12;cam.fov=lerp(cam.fov,38,.03)});await say(j.name,'That\\'s one.');S.conf=1;S.chase=0;save();await wait(.3);$('#fade').style.opacity=1;A.drone(0,.05);n.h=1;n.tip=0;await wait(1.6);over('hunt')}
/* the judge's real name. One place to change it */""")
# the tell, from the very first night: he keeps touching his neck
r("function salTick(dt){","function salTick(dt){{const n=MP[4];if(n!==S.mark&&!n.hide&&!(n.walk>0))n.aR=tm%7.5<2.7?[1.3+sin(tm*13)*.07,2.25,-.5]:null}")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
