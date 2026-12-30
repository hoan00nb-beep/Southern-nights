p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("tl:0,nm:0,","tl:0,el:0,cat:0,ud:0,nm:0,")
r("tl:S.tl,nm:S.nm","tl:S.tl,el:S.el,cat:S.cat,nm:S.nm")
# ======== running
r('<button id="act" hidden></button>','<button id="act" hidden></button>\n<button id="run" hidden>Run</button><div id="stam" hidden><i></i></div>')
r("#stick{position:absolute;","#run{position:absolute;right:14px;bottom:calc(max(24vh,172px) + 68px);width:66px;height:66px;min-height:0;padding:0;border-radius:50%;font-size:19px;opacity:.8;z-index:3}#run.on{background:var(--ink);color:#160a09}\n#stam{position:absolute;left:50%;bottom:10px;width:min(180px,44vw);height:9px;transform:translateX(-50%);border:2px solid #efe6d2aa;background:#0b0506b8;pointer-events:none}#stam i{display:block;height:100%;width:100%;background:var(--tallow);transform-origin:0 0}#stam.out i{background:#9c2b1c}\n#stick{position:absolute;")
r("@media(max-height:440px){","@media(max-height:440px){#run{bottom:88px}")
r("function move(dt){","""/* running. You can't do it for long */
const RUN={s:1,v:0,w:0,out:0,on:0,tg:0,b:-1,sh:-1};
function runTick(dt,ok){const key=K.Space||PAD.run,want=(key||RUN.tg)&&ok;if(!ok)RUN.tg=0;RUN.on=0;
if(want&&!RUN.out){RUN.on=1;RUN.w=.8;RUN.s-=dt/3.8;if(RUN.s<=0){RUN.s=0;RUN.out=1;RUN.tg=0;for(let i=0;i<4;i++){A.n(.28,.16,1500,700,'bandpass',i*.62);A.n(.3,.1,700,420,'bandpass',i*.62+.3)}}}
else if((RUN.w-=dt)<0){RUN.s=min(1,RUN.s+dt/5.5);if(RUN.out&&RUN.s>.35&&!key)RUN.out=0}RUN.v=lerp(RUN.v,RUN.on,min(1,dt*7))}
function runHud(){const sh=mode==='play'&&RUN.s<.995?1:0,b=touch&&!PAD.on&&mode==='play'&&!S.yg&&!S.demo?1:0;if(sh!==RUN.sh){RUN.sh=sh;el('#stam',sh)}if(b!==RUN.b){RUN.b=b;el('#run',b)}if(sh){$('#stam i').style.transform=`scaleX(${RUN.s})`;$('#stam').className=RUN.out?'out':''}if(b)$('#run').className=RUN.on?'on':''}
$('#run').addEventListener('click',()=>{RUN.tg=RUN.tg||RUN.out?0:1;$('#run').blur()});
function move(dt){""")
r("sp=wd>.02?3.1-1.7*min(1,wd/.6):S.yg?.52:S.chase?3.95:scn==='town'||scn==='out'?3.1:2.3,s=sin(pl.yaw)","sp=(runTick(dt,l>.3&&wd<=.02&&!S.yg),wd>.02?3.1-1.7*min(1,wd/.6):S.yg?.52:S.chase?3.95*(1+.25*RUN.v):scn==='town'||scn==='out'?3.1*(1+.65*RUN.v):2.3*(1+.5*RUN.v)),s=sin(pl.yaw)")
r("yaw:pl.yaw,pitch:pl.pitch,roll:0,fov:62,sx:0,sy:0})}","yaw:pl.yaw,pitch:pl.pitch,roll:0,fov:62+6*RUN.v,sx:0,sy:0})}")
r("PAD.my=PAD.on?clamp(ly+dy,-1,1):0;","PAD.my=PAD.on?clamp(ly+dy,-1,1):0;PAD.run=PAD.on&&b[2];")
r("PAD.on=v;if(!v){","PAD.on=v;if(!v){PAD.run=0;")
r("if(hit(0)||hit(2)||hit(7))useIt()","if(hit(0)||hit(7))useIt()")
r("Left stick walks, right stick looks, A to use.","Left stick walks, right stick looks, A to use, X to run.")
r("W A S D to walk, drag or arrows to look, E to use. Sound up.","W A S D to walk, drag or arrows to look, E to use, Space to run. Sound up.")
r("Left thumb walks, right thumb looks. Turn your sound up.","Left thumb walks, right thumb looks, tap Run to run. Turn your sound up.")
r("W A S D to walk. Drag or arrow keys to look. E to use.","W A S D to walk. Space to run. Drag or arrow keys to look. E to use.")
r("sticks walk and look, A uses and picks, B turns you around","sticks walk and look, A uses and picks, X runs, B turns you around")
r("function start(){GL=null;","function start(){Object.assign(RUN,{s:1,v:0,out:0,tg:0});GL=null;")
r("if(MG)mgTick(dt);\n","if(MG)mgTick(dt);if(scn==='town'&&S.cat)catTick(dt);runHud();\n")
# ======== same man, two sizes
r("asDoc=()=>Object.assign(kell,{J:null,name:GOOD,","asDoc=()=>Object.assign(kell,{J:null,...(S.cutr&&S.el<3?DOCB:DOCS),name:GOOD,")
r("asCut=()=>Object.assign(kell,{J:null,","asCut=()=>Object.assign(kell,{J:null,...SLYS,")
r("const asDoc=","/* what the bottle does to him. Small when he's good. In between when it's wearing off */\nconst DOCS={h:.95,w:.9,limb:.94,hs:1.13},DOCB={h:1.01,w:1.03,limb:1.04,hs:1.1},SLYS={h:1.19,w:1.26,limb:1.2,hs:1.06};\nconst asDoc=")
# ======== the errand
r("const Q=[['Why don\\'t you charge?'","if(S.doc&&S.cutr&&!S.hyde&&S.el<3&&await elixir(p))return;\nconst Q=[['Why don\\'t you charge?'")
r("/* you say it, and he stops doing the voice */","""/* he's run out of something, and it shows a little */
async function elixir(p){const q=(t,o)=>say(p.name,t,o);let sh=1;const shake=()=>{sh=1;void tween(120,()=>{if(sh)p.aR=[.62+(calm?0:.035*sin(tm*31)),1.5,.12+(calm?0:.03*sin(tm*37))]},t=>t)},calmed=()=>{sh=0;tw=tw.filter(w=>w.d!==120);p.aR=null},bye=async c=>{calmed();await back(.45);cut(0);if(c)cap(c,0,5);return 1};
if(!S.el){p.ges=0;shake();await wait(.5);await q('Could I trouble you for something?');const k=await q('There\\'s an elixir I take. The undertaker keeps it for me. I\\'ve let myself run out.',['What\\'s it for?','I\\'ll go get it']);if(k===0)await q('My nerves. I\\'m not myself without it.');await q('He\\'s right across the street. I\\'d go, but I\\'d rather not be out there tonight.');S.el=1;save();p.ges=1;return bye('His hand wouldn\\'t quit shaking.')}
if(S.el===1){p.ges=0;shake();await q('Is that you? Did he have it?',['Not yet']);await q('Please hurry.');p.ges=1;return bye()}
p.ges=0;shake();if(await q('Did you get it?',['Here you go','Not yet'])!==0){await q('Please hurry.');p.ges=1;return bye()}
S.show='elx';A.s('glass',.6,1.1);await wait(1.3);S.show=0;await q('Pardon me a moment.');calmed();
/* he'd rather you didn't watch */
S.quiet=1;const y0=p.yaw;await tween(1,t=>p.yaw=y0+PI*t);p.aR=[1.9,1.5,.1];await tween(.5,t=>p.hp=-.42*t);A.gulp();await wait(1.2);A.gulp();await wait(1);const a={...DOCB};A.crack();p.aR=null;await tween(1.5,t=>{p.lean=.34*sin(t*PI);p.hp=lerp(-.42,.25,min(1,t*1.6));p.hr=calm?0:sin(tm*38)*.05*sin(t*PI);for(const k in DOCS)p[k]=lerp(a[k],DOCS[k],t)});A.crack();await tween(.5,t=>p.hp=.25*(1-t));await wait(.8);S.quiet=0;await tween(1,t=>p.yaw=y0+PI*(1-t));Object.assign(p,{hr:0,hp:0,lean:0,ges:1,smile:.75});await q('Good lad.');S.money+=KEYP;S.el=3;A.cash();hud();save();await say('','He counts out $'+KEYP+'.');return bye('That was a lot more than a spoonful.')}
/* you say it, and he stops doing the voice */""")
r("S.show==='bot'?BOTM:STAR,","S.show==='bot'?BOTM:S.show==='elx'?ELXM:STAR,")
r("const STAR=mk(","/* some kind of fluid, in a jar */\nconst ELXM=mk(g=>{g.lathe([[.001,-.15],[.085,-.15],[.095,-.13],[.095,.04]],12,[.3,.62,.3]);g.lathe([[.095,.04],[.001,.042]],12,[.5,.85,.42]);g.lathe([[.096,.04],[.094,.075],[.07,.1]],12,[.34,.42,.38]);g.lathe([[.078,.095],[.078,.135],[.001,.138]],12,[.42,.38,.33]);for(let i=0;i<3;i++)g.box(0,-.045+i*.022,.1,.07-(i%2)*.018,.006,.002,[.2,.14,.12]);g.box(0,-.075,.094,.105,.1,.005,[.93,.88,.74])});\nconst STAR=mk(")
# ======== the undertaker's
r("SC.doc=scene(","""SC.und=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),C=G('cloth'),d=[.3,.2,.15],pine=[.56,.4,.26];w.quad([-3.4,0,3.2],[3.4,0,3.2],[3.4,0,-3.2],[-3.4,0,-3.2],[.34,.25,.2],6,6);w.quad([-3.4,2.7,-3.2],[3.4,2.7,-3.2],[3.4,2.7,3.2],[-3.4,2.7,3.2],[.2,.15,.13],6,6);roomWalls(G,[[-3.4,-3.2,3.4,-3.2],[3.4,-3.2,3.4,3.2],[3.4,3.2,-3.4,3.2],[-3.4,3.2,-3.4,-3.2]],2.7,[.36,.34,.4]);
/* a coffin: feet at the bottom, wide at the shoulders */
const box=(L,k,D=.34)=>{const P=[[.17,0],[.31,L*.7],[.19,L]];for(let i=0;i<2;i++){const[a,y]=P[i],[b,Y]=P[i+1];w.quad([-a,y,D],[a,y,D],[b,Y,D],[-b,Y,D],k,1,1);for(const e of[-1,1])e>0?w.quad([a,y,D],[a,y,0],[b,Y,0],[b,Y,D],k.map(v=>v*.7),1,1):w.quad([-a,y,0],[-a,y,D],[-b,Y,D],[-b,Y,0],k.map(v=>v*.7),1,1);w.quad([a,y,0],[-a,y,0],[-b,Y,0],[b,Y,0],k.map(v=>v*.6),1,1)}w.quad([-.19,L,D],[.19,L,D],[.19,L,0],[-.19,L,0],k.map(v=>v*1.1),1,1);W.box(0,L*.62,D,.05,.3,.012,k.map(v=>v*.45));W.box(0,L*.62+.17,D,.17,.05,.012,k.map(v=>v*.45))};
[[-2.75,1.98,0,pine],[-1.95,1.9,.04,[.34,.22,.16]],[-1.15,1.72,-.05,pine]].forEach(([x,L,a,k])=>at(mul(T(x,0,-2.86),RX(-.1),RZ(a)),()=>box(L,k)));col(-3.4,-.8,-3.2,-2.45);
/* one that's still being built */
for(const z of[-1.15,.05])for(const e of[-1,1])w.box(-1.75+e*.27,0,z,.06,.62,.08,d);for(const z of[-1.15,.05])w.box(-1.75,.6,z,.78,.07,.1,d);at(mul(T(-1.75,.67,.42),RX(-PI/2)),()=>box(1.92,[.62,.46,.3],.4));at(mul(T(-1.02,.04,-.4),RY(.12),RZ(1.33)),()=>w.box(0,0,0,.05,.5,1.7,[.6,.44,.29]));col(-2.15,-1.2,-1.55,.5);
for(let i=0;i<22;i++)w.box(-1.6+((i*37)%19)*.09-.4,.004+i*.0004,-.3+((i*53)%23)*.075-.5,.09,.01,.03,[.72,.55,.36]);
/* his shelf, his bench, his lamp */
for(const y of[1.05,1.5,1.95]){w.box(1.85,y,-3.05,2.3,.05,.28,d,1);for(let i=0;i<7;i++){if(y===1.5&&i===3)continue;at(T(.95+i*.3,y+.05,-3.05),()=>{const k=[[.3,.24,.2],[.34,.4,.36],[.42,.3,.16]][(i*2+floor(y*5))%3];W.lathe([[.07,0],[.07,.17],[.03,.22],[.03,.27],[.001,.27]],7,k);W.box(0,.05,.068,.07,.07,.01,[.62,.57,.46])})}}
w.box(1.98,0,-.55,2.84,.94,.5,[.27,.18,.14],1);w.box(1.98,.94,-.55,2.96,.07,.64,[.36,.24,.18],1);for(let i=0;i<4;i++)w.box(.95+i*.7,.12,-.29,.56,.68,.03,[.22,.14,.11],1);col(.5,3.4,-.85,-.23);
at(T(2.95,1.01,-.62),()=>{W.lathe([[.09,0],[.06,.05],[.025,.08],[.025,.18]],9,[.5,.38,.18]);W.lathe([[.05,.18],[.075,.28],[.035,.4]],9,[2.6,1.8,.8])});at(mul(T(1.2,1.01,-.55),RY(.5)),()=>{w.box(0,0,0,.1,.07,.3,[.36,.22,.14]);w.box(0,.07,.08,.03,.07,.06,d);W.box(0,.012,-.05,.06,.015,.02,[.7,.7,.72])});at(mul(T(2.05,1.01,-.5),RY(-.2)),()=>{W.box(0,0,0,.34,.03,.24,[.2,.08,.07]);W.box(0,.03,0,.32,.012,.22,[.78,.72,.58])});
/* a crate on the floor back there, packed with straw */
at(mul(T(2.35,0,-1.6),RY(.14)),()=>{const k=[.5,.37,.25];w.box(0,0,0,.72,.05,.56,k);for(const y of[.03,.17,.31])for(const e of[-1,1]){w.box(0,y,e*.27,.74,.12,.03,k.map(v=>v*(1-y*.3)));w.box(e*.36,y,0,.03,.12,.54,k.map(v=>v*(.92-y*.3)))}for(let i=0;i<46;i++)at(mul(T(((i*37)%23-11)*.027,.2+(i%5)*.012,((i*53)%19-9)*.025),RY(i*1.7),RX(.5*sin(i*3))),()=>W.box(0,0,0,.012,.01,.2,[.78,.62,.32]))});col(1.98,2.72,-1.9,-1.32);
/* his apron, by the door, and a saucer */
w.box(-3.3,1.75,1.7,.08,.06,.5,d);C.box(-3.28,.75,1.7,.05,1,.48,[.5,.47,.42],2);C.box(-3.25,.78,1.72,.01,.42,.3,[.3,.13,.11],1);at(T(.95,0,2.35),()=>{W.lathe([[.05,.004],[.12,.03],[.11,.026],[.001,.012]],11,[.8,.78,.72]);W.lathe([[.09,.022],[.001,.023]],11,[1,.98,.92])});
/* window's boarded, door's behind you */
w.box(0,0,3.17,1.25,2.35,.08,d);w.box(0,.05,3.12,1,2.2,.06,[.36,.2,.14],1.4);W.box(-.38,1.12,3.07,.06,.06,.06,[.7,.55,.28]);for(const x of[-2.1,2.1]){w.box(x,.95,3.17,1.2,1.45,.05,[.05,.03,.035]);for(let i=0;i<4;i++)w.box(x,1+i*.36,3.12,1.34,.25,.04,[.3,.22,.17],1)}
col(-5,-3.4,-5,5);col(3.4,5,-5,5);col(-5,5,-5,-3.2);col(-5,5,3.2,5)});
SC.doc=scene(""")
r("out:'woods',deep:'woods'}","out:'woods',deep:'woods',und:'under'}")
r("doc:[[1.35,1.28,1.14]","und:[[.62,.56,.52],[.42,.36,.34],[.055,.045,.045],.03],doc:[[1.35,1.28,1.14]")
r("if(scn==='cab')li.push(","if(scn==='und')li.push([2.6,1.25,-1.1,5.4,1.9*fl,1.35*fl,.65*fl],[-1.4,2.1,.6,4,.5,.42,.4],[1.6,2,-2.2,2.8,.6*fl,.5*fl,.32*fl]);\nif(scn==='cab')li.push(")
r("if(scn==='doc')person(kell);","if(scn==='doc')person(kell);if(scn==='und'&&S.el===1)draw(ELXM,'white',mul(T(2.35,.36,-1.6),RY(.5),RZ(.12)),ONE,.3);")
r("doc:[{x:0,z:3.3,r:1.6,","und:[{x:0,z:3,r:1.6,l:()=>'Leave',f:()=>go('town',11.7,9,-PI/2)},{x:2.35,z:-1.6,y:.3,r:1.6,l:()=>'Look in the crate',f:()=>S.el===1?takeElx():note('Just straw, and a round spot where the jar was.')},{x:1.85,z:-3.1,y:1.6,r:1.3,l:()=>'Look at the shelf',f:()=>note('Embalming fluid. He goes through a lot of it.')},{x:-2,z:-2.8,r:1.9,l:()=>'Look at the coffins',f:()=>note('Three more, already built. Nobody\\'s died this week.')},{x:-1.7,z:-.4,r:1.6,l:()=>'Look inside',f:()=>note('It\\'s not finished yet. It\\'s about my size.')},{x:-3.2,z:1.7,r:1.6,l:()=>'Look at the apron',f:()=>note('It\\'s still wet.')},{x:2.05,z:-.5,r:1.5,l:()=>'Look at the book',f:()=>note('Names, and what they paid. It stops in the middle of one.')},{x:.95,z:2.4,y:.2,r:1.4,l:()=>'Look at the saucer',f:()=>note('Milk. Somebody\\'s been feeding him.')}],\ndoc:[{x:0,z:3.3,r:1.6,")
r("{x:13.2,z:9,y:1.4,r:3,l:()=>'Try the door',f:()=>{A.lock();","{get x(){return CAT.x},get z(){return CAT.z},r:2,l:()=>'Talk to the cat',on:()=>S.cat&&!S.chase&&!S.yg,f:catTalk},{x:13.2,z:9,y:1.4,r:3,l:()=>S.el&&!S.fin?'Go in':'Try the door',f:()=>{if(S.el&&!S.fin)return S.cat?go('und',0,2.3,PI):undOpen();A.lock();")
# ---- thoughts
r("The man in the corner of the saloon has a lot of keys.':S.rump<2?","The man in the corner of the saloon has a lot of keys.':!S.el?'I ought to tell the doctor his bottles are on the way.':S.el===1?'The undertaker\\'s is right across from the doctor.':S.el===2?'The doctor\\'s waiting on that bottle.':S.rump<2?")
r("doc:()=>S.doc?out:'He looks like","und:()=>S.el===1?'Nobody\\'s here. It has to be around somewhere.':'I don\\'t like it in here.',doc:()=>S.doc?S.cutr&&S.el<2?'His hands are shaking.':out:'He looks like")
# ======== the cat
r("/* you know, and he can tell */","""/* ============ the undertaker's cat ============ */
const EARM=mk(g=>g.lathe([[.5,0],[.001,1]],4)),FURK=[.17,.16,.185];
/* where he likes to sit: x, z, which way he looks, how high, and where he steps down to */
const CSP=[{x:2.35,z:-12.5,a:.15,y:.18,o:[2.2,-9.6]},{x:-12.95,z:-.8,a:-PI/2,y:.8,o:[-10,-.8],up:1},{x:-12.3,z:7.95,a:PI/2,y:.18,o:[-9.9,8.5]},{x:-12.1,z:10.7,a:PI/2+.5,y:.18,o:[-9.8,10.7]},{x:-10.3,z:4.3,a:1.1,y:0,o:[-9.4,4.6]},{x:5.3,z:9.2,a:-2.4,y:0,o:[4.6,9.4]},{x:11.9,z:7.6,a:-PI/2,y:.18,o:[10,8]},{x:-3.4,z:3.5,a:.4,y:0,o:[-2.8,3]},{x:12.4,z:14.2,a:.4,y:0,o:[10.6,13.6]}],CV=[[0,3],[0,-6],[0,11],[-7.5,3],[7.8,3],[8,12]];
const CAT={x:2.35,z:-12.5,y:.18,yaw:0,k:1,ph:0,v:0,i:0,t:6,w:null,hy:0,hp:0,m:0,hold:0,bl:3,p:0};
const cClear=(a,b)=>{const l=hypot(b[0]-a[0],b[1]-a[1]),n=Math.ceil(l/.2);for(let i=0;i<=n;i++){const x=lerp(a[0],b[0],i/n),z=lerp(a[1],b[1],i/n);for(const[p,q,u,v]of SC.town.col)if(x>p-.22&&x<q+.22&&z>u-.22&&z<v+.22)return 0}return 1};
function cPath(a,b){if(cClear(a,b))return[b];let B=null,bd=1e9;for(const p of CV){if(cClear(a,p)&&cClear(p,b)){const d=hypot(p[0]-a[0],p[1]-a[1])+hypot(p[0]-b[0],p[1]-b[1]);if(d<bd){bd=d;B=[p,b]}}}if(B)return B;for(const p of CV)for(const q of CV)if(p!==q&&cClear(a,p)&&cClear(p,q)&&cClear(q,b))return[p,q,b];return[b]}
function catPut(i){const s=CSP[i];Object.assign(CAT,{i,x:s.x,z:s.z,y:s.y,yaw:s.a,k:1,v:0,w:null,t:R(6,16),hy:0,hp:0,hold:0})}
function catGo(j){const s=CSP[CAT.i],e=CSP[j];CAT.i=j;CAT.w=[...(CAT.k>.5?[s.o]:[]),...cPath(CAT.k>.5?s.o:[CAT.x,CAT.z],e.o),[e.x,e.z]]}
function catTick(dt){const c=CAT,d=hypot(pl.x-c.x,pl.z-c.z),to=atan2(pl.x-c.x,pl.z-c.z);if((c.bl-=dt)<-.12)c.bl=R(2,6);if(S.chase||S.tw)return;
if(c.w&&!c.hold){/* he stops to see who you are */if(d<1.6&&c.p<2.6&&mode==='play'){c.p+=dt;c.v=lerp(c.v,0,min(1,dt*8))}else{if(d>3)c.p=0;c.v=lerp(c.v,c.w.length===1&&CSP[c.i].up?.8:1.05,min(1,dt*4))}
const q=c.w[0],a=atan2(q[0]-c.x,q[1]-c.z),l=hypot(q[0]-c.x,q[1]-c.z);if(c.v>.1)c.yaw+=angd(c.yaw,a)*min(1,dt*6);c.x+=sin(a)*min(l,c.v*dt);c.z+=cos(a)*min(l,c.v*dt);c.ph+=c.v*dt*13;c.k=max(0,c.k-dt*2.4);if(l<.06){c.w.shift();if(!c.w.length){c.w=null;c.t=R(9,24);if(random()<.4&&d<12)A.meow(.05,R(.95,1.1))}}}
else{c.v=0;if(!c.hold){c.k=min(1,c.k+dt*1.7);c.yaw+=angd(c.yaw,CSP[c.i].a)*min(1,dt*3);if((c.t-=dt)<0&&d>1.8){let j;do j=floor(random()*CSP.length);while(j===c.i);catGo(j)}}}
const s=CSP[c.i],near2=!c.w||c.w.length===1&&hypot(s.x-c.x,s.z-c.z)<(s.up?.55:.9),yt=near2?s.y:c.x<-11.35&&(c.z<.7&&c.z>-6.7||c.z>5&&c.z<12)||c.x>11.35&&c.z>5.5&&c.z<12.5||c.z<-11.9?.18:0;c.y=lerp(c.y,yt,min(1,dt*(s.up?7:10)));
const look=d<4.2&&!(s.up&&!c.w&&d>2.2),hy=look?clamp(angd(c.yaw,to),-1.35,1.35):.35*sin(tm*.23)*sin(tm*.61);c.hy=lerp(c.hy,hy,min(1,dt*4));c.hp=lerp(c.hp,look?-clamp(1.1/max(d,.7),0,.75):0,min(1,dt*4))}
function catDraw(){const c=CAT,k=ease(c.k),M=mul(T(c.x,c.y,c.z),RY(c.yaw)),X=p=>xf(M,p),L=(a,b,r,t=1)=>limbD(X(a),X(b),r,FURK.map(v=>v*t),'fur',.03),w=min(1,c.v*1.2),sn=o=>sin(c.ph+o),hip=[0,lerp(.205,.1,k),lerp(-.15,-.1,k)],ch=[0,lerp(.215,.25,k)+.008*abs(sn(0))*w,lerp(.12,.05,k)],hd=[.012*sin(c.hy),lerp(.3,.385,k),lerp(.235,.11,k)];
L([hip[0],hip[1]+.015,hip[2]-.05],[ch[0],ch[1],ch[2]+.04],.078);draw(MS.ball,'fur',mul(M,T(...hip),Sc(lerp(.058,.074,k),lerp(.062,.088,k),.078)),FURK,.03);draw(MS.ball,'fur',mul(M,T(...ch),Sc(.055,.066,.062)),FURK,.03);L(ch,[hd[0],hd[1]-.02,hd[2]-.02],.05);
for(const e of[-1,1]){const f=sn(e>0?0:PI)*w,b=sn(e>0?PI*.6:PI*1.6)*w;L([e*.036,ch[1]-.03,ch[2]+.01],[e*.034,.012+.035*max(0,f),ch[2]+lerp(.02,.045,k)+.075*sn(e>0?PI/2:-PI/2)*w],.021);draw(MS.ball,'fur',mul(M,T(e*.034,.014+.035*max(0,f),ch[2]+lerp(.032,.058,k)+.075*sn(e>0?PI/2:-PI/2)*w),Sc(.02,.014,.028)),FURK,.03);
if(k<.6)L([e*.04,hip[1]-.01,hip[2]],[e*.04,.012+.035*max(0,b),hip[2]-.02+.075*sin(c.ph+(e>0?PI*1.1:PI*2.1))*w],.026);else{draw(MS.ball,'fur',mul(M,T(e*.066,.062,hip[2]+.035),Sc(.032,.058,.068)),FURK,.03);draw(MS.ball,'fur',mul(M,T(e*.062,.016,hip[2]+.12),Sc(.02,.015,.045)),FURK,.03)}}
/* tail */let p=[0,hip[1]+.02,hip[2]-.07];for(let i=0;i<6;i++){const u=(i+1)/6,s1=sin(tm*1.7-i*.7),st=[.05*s1*u,hip[1]+.03+.3*u*(1.15-.35*u)-.02,hip[2]-.09-.13*sin(u*2.4)],si=[.05+.13*sin(u*2.3)+(i>3?.025*s1:0),.022,hip[2]-.07+.24*u*u-.04*sin(u*PI)],q=[0,1,2].map(j=>lerp(st[j],si[j],k));L(p,q,.0185-.0015*i);p=q}
/* head */const H=mul(M,T(...hd),RY(c.hy),RX(c.hp-.05));draw(MS.ball,'fur',mul(H,Sc(.066,.058,.062)),FURK,.03);draw(MS.ball,'fur',mul(H,T(0,-.018,.047),Sc(.029,.021,.026)),FURK.map(v=>v*1.25),.03);draw(MS.ball,'white',mul(H,T(0,-.007,.073),Sc(.0065,.0045,.004)),[.4,.2,.2]);if(c.m>.05)draw(MS.ball,'white',mul(H,T(0,-.033-.008*c.m,.055),Sc(.013,.014*c.m,.014)),[.45,.14,.15]);
for(const e of[-1,1]){draw(EARM,'fur',mul(H,T(e*.037,.038,-.005),RZ(-e*.28),RY(PI/4),Sc(.045,.058,.03)),FURK,.03);if(c.bl>0){draw(MS.ball,'white',mul(H,T(e*.026,.009,.052),Sc(.0125,.0115,.007)),[.72,.78,.26],.85);draw(MS.cube,'white',mul(H,T(e*.027,.009,.0605),Sc(.0036,.018,.003)),[.02,.02,.02],1)}}}
async function catTalk(){const c=CAT;cut(1);c.hold=1;c.v=0;const y0=c.yaw,k0=c.k,a=atan2(pl.x-c.x,pl.z-c.z),cy=()=>{const h=[c.x+sin(c.yaw)*.1,c.y+.36,c.z+cos(c.yaw)*.1];return h},up=CSP[c.i].up&&!c.w;tween(.6,t=>{if(!up)c.yaw=y0+angd(y0,a)*t;c.k=lerp(k0,1,t)});const P={x:c.x+sin(a)*.92,y:c.y+.56,z:c.z+cos(a)*.92};await camTo(.8,{...P,...aim(P,[c.x,c.y+.33,c.z]),fov:innerHeight>innerWidth?46:38,sy:-.2});await wait(.35);const m=pick(['Meow.','Meow.','Mrow?','Mrrp.','Meeeow.']);A.meow(.3,m==='Mrow?'?1.14:R(.94,1.05),m==='Meeeow.'?1.5:m==='Mrrp.'?.55:1);tween(m==='Meeeow.'?.95:.62,t=>c.m=sin(t*PI)).then(()=>c.m=0);await say('Cat',m);await back(.45);c.hold=0;if(c.w)c.p=3;else c.t=max(c.t,3);cut(0)}
/* you get the door open, and somebody's been waiting on you to do it */
async function undOpen(){const me=run,c=CAT;cut(1);S.quiet=1;const C={x:10.7,y:1.35,z:8.1};await camTo(.9,{...C,...aim(C,[13.4,1.15,9]),fov:50});await wait(.3);A.s('door3',.8,.9)||A.door();await tween(1.7,t=>S.ud=t);A.drone(.1,.6);await wait(1.3);
Object.assign(c,{x:13.75,z:9.05,y:.18,yaw:-PI/2,k:0,v:.55,hold:1,w:null,hy:0,hp:0,m:0,i:2,p:0});S.cat=1;const go1=async(x,z,v)=>{const x0=c.x,z0=c.z,l=hypot(x-x0,z-z0),a=atan2(x-x0,z-z0);await tween(l/v,t=>{c.x=lerp(x0,x,t);c.z=lerp(z0,z,t);c.v=v;c.ph+=v*dtNow*13;c.yaw+=angd(c.yaw,a)*min(1,dtNow*7);c.y=lerp(c.y,c.x>11.35?.18:0,min(1,dtNow*9));const h=aim(cam,[c.x,c.y+.25,c.z]);cam.yaw+=angd(cam.yaw,h.yaw)*.09;cam.pitch+=(h.pitch-cam.pitch)*.09;cam.fov=lerp(cam.fov,38,.03)},t=>t);c.v=0};
A.drone(0,.3);await go1(12.05,8.75,.62);const y0=c.yaw,ty=atan2(cam.x-c.x,cam.z-c.z);await tween(.7,t=>{c.yaw=y0+angd(y0,ty)*t;c.k=t;c.hp=-.4*t});await wait(.6);A.meow(.3,1.02);tween(.62,t=>c.m=sin(t*PI)).then(()=>c.m=0);await say('Cat','Meow.');await tween(.35,t=>{c.k=1-t;c.hp=-.4*(1-t)});await go1(9.6,9.6,1.05);await go1(6.2,10.4,1.05);c.hold=0;c.k=0;c.i=2;c.w=[...cPath([c.x,c.z],CSP[2].o),[CSP[2].x,CSP[2].z]];save();S.quiet=0;if(run!==me)return;await wait(.4);await go('und',0,2.3,PI,'Hello?');S.ud=0}
async function takeElx(){cut(1);const c={x:lerp(pl.x,2.35,.45),y:1.25,z:lerp(pl.z,-1.6,.45)};if(hypot(c.x-2.35,c.z+1.6)<.3)c.x-=.35;await camTo(.8,{...c,...aim(c,[2.35,.34,-1.6]),fov:42});await wait(.5);A.s('glass',.6,1.15);S.show='elx';S.el=2;await wait(.5);await say('','"Abrams. One spoonful. No more than that."');S.show=0;save();await back(.5);cut(0)}
/* you know, and he can tell */""")
r("drift()}\nelse if(scn==='pit')","if(S.cat&&!S.chase&&!S.yg)catDraw();if(S.ud>0){draw(MS.cube,'white',mul(T(13.385,.3,9),Sc(.012,2.06,.96)),[0,0,0],1);const m=mul(T(13.36,.3,9.48),RY(-1.25*S.ud));draw(MS.cube,'wood',mul(m,T(0,0,-.48),Sc(.05,2.04,.95)),[.4,.2,.13]);draw(MS.cube,'white',mul(m,T(-.05,.95,-.85),Sc(.06,.06,.06)),[.8,.62,.32])}drift()}\nelse if(scn==='pit')")
r("if(to==='doc')asDoc();","if(to==='doc')asDoc();if(to==='town'&&S.cat){catPut(floor(random()*CSP.length));if(random()<.55)catGo(floor(random()*(CSP.length-1)+CAT.i+1)%CSP.length)}")
# a crate under the barber's window, for sitting on
r("w.box(-9.6,0,-9.8,1.2,1.1,1.2,[.4,.3,.22]);","w.box(-12.95,.18,-.8,.46,.62,.5,[.42,.31,.22]);w.box(-12.95,.42,-.8,.49,.06,.53,[.3,.21,.15]);w.box(-9.6,0,-9.8,1.2,1.1,1.2,[.4,.3,.22]);")
r("if(n>dl.b+2&&dl.who)","if(n>dl.b+2&&dl.who&&dl.who!=='Cat')")
r("bell(){if(this.s('bell',.75))return;","""/* a cat, more or less */
meow(v=.3,q=1,L=1){if(!this.c)return;const c=this.c,n=c.currentTime+.01,d=.62*L,g=c.createGain(),b1=c.createBiquadFilter(),b2=c.createBiquadFilter(),mx=c.createGain();b1.type=b2.type='bandpass';b1.Q.value=3.2;b2.Q.value=5;b1.frequency.setValueAtTime(620*q,n);b1.frequency.linearRampToValueAtTime(1500*q,n+d*.38);b1.frequency.linearRampToValueAtTime(760*q,n+d);b2.frequency.setValueAtTime(2300*q,n);b2.frequency.linearRampToValueAtTime(3100*q,n+d*.4);b2.frequency.linearRampToValueAtTime(2000*q,n+d);g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(v*2.6,n+d*.16);g.gain.linearRampToValueAtTime(v*2.2,n+d*.55);g.gain.exponentialRampToValueAtTime(.001,n+d);mx.gain.value=.5;
for(const[t,k,a]of[['sawtooth',1,1],['triangle',2.003,.4]]){const o=c.createOscillator(),e=c.createGain(),lf=c.createOscillator(),lg=c.createGain();o.type=t;e.gain.value=a;o.frequency.setValueAtTime(430*q*k,n);o.frequency.linearRampToValueAtTime(690*q*k,n+d*.3);o.frequency.linearRampToValueAtTime(610*q*k,n+d*.6);o.frequency.linearRampToValueAtTime(400*q*k,n+d);lf.frequency.value=7;lg.gain.value=9*k;lf.connect(lg).connect(o.frequency);o.connect(e);e.connect(b1);e.connect(b2);o.start(n);lf.start(n);o.stop(n+d+.05);lf.stop(n+d+.05)}b1.connect(g);b2.connect(mx).connect(g);g.connect(this.o)},
bell(){if(this.s('bell',.75))return;""")
# ======== skip list
r("['The deputy\\'s room','You bought the key off the judge.'","['The doctor\\'s errand','He\\'s out of something he needs.',{...DONE,doc:1,cutr:1,cel:1,door:4},()=>go('doc',0,2.6,PI)],\n['The undertaker\\'s','The door\\'s open. Something wants out.',{...DONE,doc:1,cutr:1,cel:1,door:4,el:1},()=>go('town',9.6,9,PI/2)],\n['The deputy\\'s room','You bought the key off the judge.'")
r("else{await tween(.4,t=>p.lens=1-t);await say(p.name,","else{await tween(.4,t=>p.lens=1-t);if(!(S.cutr&&S.el>0&&S.el<3))await say(p.name,")
r("P=[0,1,2].map(i=>[cam.x,cam.y,cam.z][i]+f[i]*D-up[i]*.0),M=mul(T(...P),RY(cam.yaw+PI+sin(tm*.9)*.45),RX(-cam.pitch*.6))","P=[0,1,2].map(i=>[cam.x,cam.y,cam.z][i]+f[i]*D-up[i]*.0),M=S.show==='elx'?mul(T(...P),RY(cam.yaw+PI),RX(cam.pitch),RY(sin(tm*.9)*.3)):mul(T(...P),RY(cam.yaw+PI+sin(tm*.9)*.45),RX(-cam.pitch*.6))")
r("if(S.dg)li[0]=","if(town&&S.ud>0)li[min(5,li.length)]=[11.2,1.9,8.2,5.4,3.4,2.5,1.9];\nif(S.dg)li[0]=")
# ======== the window out back
r("el:0,cat:0,","el:0,cat:0,pk:0,lb:null,")
r("el:S.el,cat:S.cat","el:S.el,cat:S.cat,pk:S.pk")
r("fence(-13.5,12,-13.5,17);","fence(-13.5,14,-13.5,17);fence(-23.9,14,-13.5,14);fence(-23.9,4.6,-23.9,14);fence(-23.9,4.6,-20.9,4.6);at(mul(T(-13.5,0,8.5),RY(PI/2)),()=>{w.box(0,.95,-7.03,1.66,1.42,.1,[.4,.38,.34]);w.box(0,.9,-7.12,1.8,.08,.16,[.36,.34,.3]);w.box(2.4,0,-7.4,.7,.85,.6,[.34,.25,.19])});col(-21.3,-20.5,10.5,11.3);")
r("pl.x=clamp(pl.x,-13,","pl.x=clamp(pl.x,pl.x<-13.2||pl.x<-12.6&&pl.z>12.1&&pl.z<14?-23.5:-13,")
r("if(S.cat&&!S.chase&&!S.yg)catDraw();","{const on=S.el===3&&!S.pk&&!S.fin,k=on?[1.25,1,.62].map(v=>v*fl):[.1,.075,.085];draw(MS.cube,'win',mul(T(-20.6,1.04,8.5),Sc(.03,1.22,1.42)),k,on?.9:.4);draw(MS.cube,'white',mul(T(-20.63,1.04,8.5),Sc(.03,1.22,.05)),[.2,.18,.16]);draw(MS.cube,'white',mul(T(-20.63,1.63,8.5),Sc(.03,.05,1.42)),[.2,.18,.16])}if(S.cat&&!S.chase&&!S.yg)catDraw();")
r("{x:13.2,z:9,y:1.4,r:3,l:()=>S.el&&!S.fin","{x:-20.7,z:8.5,y:1.5,r:2.4,l:()=>'Look inside',on:()=>pl.x<-20.9,f:()=>S.el===3&&!S.pk?peek():note(S.pk?'The lamp\\'s off. He\\'s gone.':'The curtain\\'s pulled.')},{x:13.2,z:9,y:1.4,r:3,l:()=>S.el&&!S.fin")
r("return{town:()=>out,","return{town:()=>S.el===3&&!S.pk&&!(S.debt&&!S.conf)&&!S.fin?pl.x<-13.2?'It\\'s coming from that window.':'There\\'s a light on around back of the doctor\\'s.':out,")
r("out:'woods',deep:'woods',und:'under'}","out:'woods',deep:'woods',und:'under',lab:'town'}")
r("und:[[.62,.56,.52]","lab:[[.88,.76,.64],[.56,.48,.43],[.05,.04,.045],.03],und:[[.62,.56,.52]")
r("if(scn==='und')li.push(","if(scn==='lab')li.push([1.9,1.35,.25,4.4,2.3*fl,1.6*fl,.8*fl],[.7,1.3,-.4,2.6,.6*fl,.5*fl,.36*fl],[-.5,1.7,.5,3,1.15,.85,.6],[-1.7,1.9,-.1,3,1.5,1.12,.8]);\nif(scn==='und')li.push(")
r("if(scn==='doc')person(kell);if(scn==='und'","if(scn==='lab')labDraw();if(scn==='doc')person(kell);if(scn==='und'")
r("SC.und=scene(","""SC.lab=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),C=G('cloth'),d=[.34,.24,.18];w.quad([-3,0,2.2],[3,0,2.2],[3,0,-2.2],[-3,0,-2.2],[.4,.3,.24],5,4);w.quad([-3,2.7,-2.2],[3,2.7,-2.2],[3,2.7,2.2],[-3,2.7,2.2],[.26,.21,.19],5,4);roomWalls(G,[[-3,-2.2,3,-2.2],[3,-2.2,3,2.2],[3,2.2,-3,2.2],[-3,2.2,-3,-2.2]].slice(1),2.7,[.5,.52,.5]);
/* the wall you're looking through */
const k=[.13,.115,.105];w.box(-2.1,0,-2.24,2.6,2.7,.1,k);w.box(2.1,0,-2.24,2.6,2.7,.1,k);w.box(0,0,-2.24,1.7,.96,.1,k);w.box(0,2.12,-2.24,1.7,.6,.1,k);for(const e of[-1,1])w.box(e*.8,.93,-2.2,.1,1.24,.14,[.24,.21,.19]);w.box(0,.9,-2.2,1.7,.08,.16,[.24,.21,.19]);
/* his bench */
w.box(1.25,.84,.1,1.9,.07,.7,[.42,.3,.21],1);for(const e of[-1,1])w.box(1.25+e*.85,0,.1,.1,.84,.6,d);w.box(1.25,.3,.1,1.7,.05,.56,d);at(T(1.95,.91,.12),()=>{W.lathe([[.09,0],[.06,.05],[.025,.08],[.025,.2]],9,[.6,.45,.2]);W.lathe([[.06,.2],[.085,.3],[.04,.42]],9,[2.7,2,1])});
at(T(.62,.91,.0),()=>{for(const e of[-1,1])W.box(e*.09,0,0,.015,.26,.015,[.3,.28,.26]);W.box(0,.25,0,.2,.015,.02,[.3,.28,.26]);W.lathe([[.001,.11],[.075,.13],[.08,.18],[.025,.27],[.025,.36]],9,[.62,.3,.5]);W.lathe([[.04,0],[.03,.05],[.001,.06]],7,[.9,.6,.25])});for(let i=0;i<4;i++)at(T(1.62+i*.1,.91,-.14),()=>W.lathe([[.03,0],[.03,.1+.02*(i%3)],[.012,.13+.02*(i%3)],[.001,.17]],7,[[.7,.4,.2],[.3,.5,.7],[.6,.6,.55],[.5,.25,.3]][i]));
/* shelves behind him */
for(const y of[1.35,1.8]){w.box(1.25,y,2.06,2.2,.05,.26,d,1);for(let i=0;i<8;i++)at(T(.35+i*.26,y+.05,2.04),()=>W.lathe([[.055,0],[.055,.16],[.022,.21],[.022,.26],[.001,.26]],7,[[.4,.62,.55],[.7,.45,.22],[.75,.75,.7],[.32,.4,.65]][(i*3+floor(y*7))%4]))}
/* the rack */
at(T(-2.05,0,1.25),()=>{w.lathe([[.03,0],[.025,1.85],[.05,1.9],[.001,1.95]],7,[.36,.25,.17]);for(let i=0;i<4;i++)at(RY(i*PI/2+.4),()=>{w.box(0,.03,.14,.04,.05,.3,[.36,.25,.17]);w.box(0,1.66,.09,.025,.025,.18,[.36,.25,.17])})});C.box(-2.05,.62,1.1,.42,1.02,.16,[.2,.06,.115],2);for(const e of[-1,1])C.box(-2.05+e*.24,.78,1.1,.1,.78,.14,[.18,.055,.1],2)});
SC.und=scene(""")
r("/* ============ the undertaker's cat ============ */","""/* ============ what he does when he's closed ============ */
function labDraw(){const p=kell,q=S.lb;if(!q)return;person(p);
/* the chest */const M=T(-.45,0,1.72),c=[.4,.27,.18],I=[.22,.2,.2];draw(MS.cube,'wood',mul(M,Sc(.86,.4,.5)),c);draw(MS.cube,'white',mul(M,T(0,.39,0),Sc(.78,.015,.42)),[.05,.035,.03]);for(const e of[-.32,.32])draw(MS.cube,'white',mul(M,T(e,0,-.255),Sc(.05,.4,.02)),I);const L=mul(M,T(0,.4,.25),RX(1.75*q.l));draw(MS.cube,'wood',mul(L,T(0,0,-.25),Sc(.88,.16,.52)),c.map(v=>v*1.1));for(const e of[-.32,.32])draw(MS.cube,'white',mul(L,T(e,.002,-.25),Sc(.05,.165,.53)),I);draw(MS.cube,'white',mul(L,T(0,-.05,-.515),Sc(.1,.12,.02)),[.6,.48,.24]);
/* the jar goes from mud to that green */const t=[lerp(1.7,1,q.f),lerp(.42,1,q.f),lerp(.35,1,q.f)];if(q.j===0)draw(ELXM,'white',T(1.12,1.06,-.02),t,.1+.35*q.f);else if(q.j===1&&p.grip)draw(ELXM,'white',mul(T(p.grip[0],p.grip[1]+.06,p.grip[2]),RY(p.yaw)),t,.5);else if(q.j===2)draw(ELXM,'white',T(-.45,.3,1.66),t,.4);
if(q.b>0)for(let i=0;i<9;i++){const u=(tm*.9+i*.111)%1;draw(MS.ball,'white',T(1.12+.05*sin(i*7),1.12+u*.3,-.02+.05*cos(i*5)).map((v,j)=>j===0||j===5||j===10?.012*(1-u)*q.b:v),[.5,.9,.45],.7)}
/* the flask he pours from */if(q.p>0&&p.grip){const g=p.grip,m=mul(T(g[0],g[1],g[2]),RY(p.yaw),RZ(1.9*q.p));draw(FLSK,'white',m,ONE,.2);if(q.p>.75){const o=xf(m,[0,.2,0]);for(let i=0;i<14;i++){const u=(i/14+tm*2.3)%1;draw(MS.cube,'white',mul(T(lerp(o[0],1.12,u),lerp(o[1],1.1,u*u),lerp(o[2],-.02,u)),Sc(.012,.028,.012)),[.62,.3,.6],.4)}}}
/* and the hat, until he takes it */if(q.h===0)draw(MS.hat,'cloth',mul(T(-2.05,1.74,1.2),RZ(.12),RX(-.12),Sc(1.02,.9,1.05)),SHAT);else if(q.h===1&&p.grip)draw(MS.hat,'cloth',mul(T(p.grip[0],p.grip[1]-.02,p.grip[2]),RY(p.yaw),RX(-.25)),SHAT)}
const SHAT=[.86,.76,.55],FLSK=mk(g=>{g.lathe([[.001,-.09],[.065,-.08],[.07,-.03],[.022,.07],[.022,.2],[.03,.21]],9,[.6,.32,.58])});
async function peek(){const me=run,p=kell,tall=innerHeight>innerWidth;cut(1);const W0={x:-21.15,y:1.62,z:8.5};await camTo(1.1,{...W0,yaw:PI/2,pitch:0,fov:46});await fade(1,.5);S.quiet=1;scn='lab';asDoc();S.lb={j:0,l:0,f:0,b:0,p:0,h:0};Object.assign(p,{x:1.2,z:.66,y:0,yaw:PI,look:null,stare:0,hp:.42,lean:.12,lens:0,smile:.2,ges:0});
const base={x:.12,y:1.5,z:-3.0},F=tall?50:35,see=(k=.06)=>()=>{const h=headPos(p),a=aim(base,[clamp(h[0],-1.8,1.25),1.12,h[2]]);cam.yaw+=angd(cam.yaw,a.yaw)*k;cam.pitch+=(a.pitch-cam.pitch)*k},hold=(d,f=()=>{})=>{const s=see();return tween(d,t=>{f(t);s()},t=>t)};Object.assign(cam,{...base,...aim(base,[1.15,1.2,.4]),fov:F,roll:0,sx:0,sy:0});await fade(0,.9);const q=S.lb,mixR=v=>A.n(.3,v,900,500,'bandpass');
/* he pours */
const up=()=>reach(p,[1.0,1.42,.1]);{const a0=[.4,.6,.1];await hold(.9,t=>{const b=up();q.p=.01+.15*t;p.aR=a0.map((v,i)=>lerp(v,b[i],t))})}await hold(.5,t=>{p.aR=up();q.p=.16+.84*t});for(let i=0;i<9;i++)A.n(.2,.12,R(900,1700),R(300,600),'bandpass',i*.2);await hold(1.9,t=>{p.aR=up();q.p=1;q.b=t;q.f=.45*t});await hold(.5,t=>{p.aR=up();q.p=1-.84*t});q.p=0;A.s('glass',.35,1.1);
/* stirs it */
for(let i=0;i<5;i++)A.s('glass',.12,R(1.5,1.8),i*.42);await hold(2.3,t=>{const a=tm*7;p.aR=reach(p,[1.12+.04*cos(a),1.3,-.0+.04*sin(a)]);q.f=.45+.55*t;q.b=1;p.hp=.42+.02*sin(tm*3)});q.b=0;
/* holds it up to the light */
q.j=1;A.s('glass',.3,1.25);{const a0=[...p.aR];await hold(.9,t=>{const b=reach(p,[1.0,1.62,.2]);p.aR=a0.map((v,i)=>lerp(v,b[i],t));p.hp=lerp(.42,-.05,t)})}await hold(1.3,()=>{p.aR=reach(p,[1.0+.01*sin(tm*3),1.62,.2])});{const a0=[...p.aR];await hold(.5,t=>{p.aR=a0.map((v,i)=>lerp(v,[1.1,.35,.1][i],t));p.hp=.1*t;p.lean=.12*(1-t)})}
/* puts it up */
await walkP(p,[[.1,.85],[-.42,.98]],1.0,see());{const y0=p.yaw;await hold(.4,t=>p.yaw=y0+angd(y0,0)*t)}A.s('settle',.5);await hold(.8,t=>{q.l=ease(t);p.lean=.35*t;p.hp=.35*t});const a1=[...p.aR];await hold(.7,t=>{const b=reach(p,[-.45,.42,1.6]);p.lean=.35+.4*t;p.aR=a1.map((v,i)=>lerp(v,b[i],t))});q.j=2;A.s('glass',.25,.9);await hold(.6,t=>{p.lean=.75-.35*t;p.aR=[lerp(p.aR[0],.4,t*.3),lerp(p.aR[1],.6,t*.3),.1]});await hold(.6,t=>{q.l=1-t*t});A.s('wood2',.8);p.aR=null;await hold(.5,t=>{p.lean=.4*(1-t);p.hp=.35*(1-t)});await hold(.5);
/* and goes to the rack */
await walkP(p,[[-1.0,.72],[-1.72,.62]],.95,see());{const y0=p.yaw,y1=atan2(-2.05-p.x,1.2-p.z);await hold(.45,t=>p.yaw=y0+angd(y0,y1)*t)}await hold(.4);{const a0=[.3,.5,.1];await hold(.9,t=>{const b=reach(p,[-2.02,1.72,1.08]);p.aR=a0.map((v,i)=>lerp(v,b[i],t));p.hp=-.12*t})}q.h=1;A.n(.2,.12,1400,500,'bandpass');const top=()=>xf(bodyM(p).hd,[-.02,p.f.ry*.6,.02]);{const a0=[...p.aR],y0=p.yaw;await hold(1.2,t=>{const b=reach(p,top());p.aR=a0.map((v,i)=>lerp(v,b[i],t));p.yaw=y0+angd(y0,PI*.62)*t;p.hp=lerp(-.12,.2,t)})}q.h=2;p.hat='hat';p.hatc=SHAT;p.htilt=.2;await hold(.7,t=>{p.aR=reach(p,xf(bodyM(p).hd,[-.13,p.f.ry*.55,.12]));p.hp=lerp(.2,.3,t)});{const a0=[...p.aR];await hold(.7,t=>{p.aR=a0.map((v,i)=>lerp(v,[.12,.25,.1][i],t));p.hp=lerp(.3,.05,t);p.lean=-.04*t})}p.aR=null;await hold(1.4);
if(run!==me)return;await fade(1,.5);p.hat=null;p.htilt=0;S.lb=null;scn='town';S.pk=1;save();Object.assign(cam,{...W0,yaw:PI/2,pitch:0,fov:50,roll:0,sx:0,sy:0});await wait(.3);await fade(0,.45);A.step(.1);await tween(.9,t=>{cam.x=lerp(-21.15,-22.5,t);cam.fov=lerp(50,62,t);cam.y=1.62+.03*sin(t*PI*2)});A.step(.1);S.quiet=0;cut(0);cap('Looks like the doctor\\'s busy.',0,5)}
/* ============ the undertaker's cat ============ */""")
# Mr. Sly on the doctor
r("mal=async()=>{","DQ2=S.pk&&!S.aq.good?['What about the doctor?']:[],good=async()=>{S.aq.good=1;await q('The good doctor is always busy. Leave him be.')},mal=async()=>{")
r("['Can I ask you something?',...MQ,'Never mind']);if(MQ.length&&i===1)return mal();","['Can I ask you something?',...MQ,...DQ2,'Never mind']);if(MQ.length&&i===1)return mal();if(DQ2.length&&i===1+MQ.length){await good();return done()}")
r("['Show him the badge',...MQ,'Never mind']);if(MQ.length&&i===1)return mal();","['Show him the badge',...MQ,...DQ2,'Never mind']);if(MQ.length&&i===1)return mal();if(DQ2.length&&i===1+MQ.length){await good();return done()}")
r("if(MQ.length)L.push([MQ[0],'mal']);","if(MQ.length)L.push([MQ[0],'mal']);if(DQ2.length&&!S.aq.good)L.push([DQ2[0],'good']);")
r("if(k==='mal')return mal();S.aq[k]=1;","if(k==='mal')return mal();if(k==='good'){await good();continue}S.aq[k]=1;")
r("['The deputy\\'s room','You bought the key off the judge.'","['The doctor\\'s back window','There\\'s a light on around back.',{...DONE,doc:1,cutr:1,cel:1,door:4,el:3,cat:1},()=>go('town',-15.5,13.1,-PI/2)],\n['The deputy\\'s room','You bought the key off the judge.'")
open(p,'w').write(s)
