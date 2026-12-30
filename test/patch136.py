p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)

# ---------- a mouse looks around just by moving. No button held ----------
rep("document.addEventListener('contextmenu',e=>e.preventDefault());","""document.addEventListener('contextmenu',e=>e.preventDefault());
/* ---- the mouse. Moving it turns your head, with no button held. The first click hides the pointer and keeps it in the game;
   Esc gives it back and opens the menu. Anything you have to click on (answers, menus, the card table) gets the pointer back by itself.
   If the browser won't hide the pointer, moving it over the picture still turns you ---- */
const ML={on:0,self:0,t:0,no:0,et:-1e9,pt:'',at:0,had:0,bad:0,dead:0},mlHas=()=>document.pointerLockElement===cv,
mlWant=()=>ML.on&&(mode==='play'||mode==='cut')&&!MG&&!KW&&!(dl&&dl.opts)&&$('#jour').hidden&&$('#pause').hidden&&$('#keys').hidden,
mlGo=()=>{if(mlHas()||ML.dead||!cv.requestPointerLock)return;try{const r=cv.requestPointerLock();if(r&&r.catch)r.catch(()=>{ML.no=1})}catch(e){ML.no=1}},
mlOff=()=>{if(mlHas()){ML.self=1;try{document.exitPointerLock()}catch(e){}}},
mlArm=()=>{if(ML.pt==='mouse'){ML.on=1;ML.no=0;ML.t=0}},
mlTick=dt=>{if(!ML.on)return;const w=mlWant(),h=mlHas();if(h&&!w)mlOff();else if(!h&&w&&!ML.no&&(ML.t-=dt)<0){ML.t=.6;mlGo()}};
addEventListener('pointerdown',e=>{ML.pt=e.pointerType},true);
cv.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&(mode==='play'||mode==='cut')){ML.on=1;ML.no=0;if(mlWant())mlGo()}});
document.addEventListener('mousemove',e=>{if(mode!=='play'||dl||MG)return;if(!mlHas()&&(lk||e.buttons||e.target!==cv))return;const k=.0024;pl.yaw-=clamp(e.movementX||0,-400,400)*k;pl.pitch=clamp(pl.pitch-clamp(e.movementY||0,-400,400)*k*.8,-1.1,1.1)});
document.addEventListener('pointerlockchange',()=>{const n=performance.now();if(mlHas()){ML.self=0;ML.had=1;ML.no=0;ML.at=n;lk=null;return}const had=ML.had;ML.had=0;if(ML.self){ML.self=0;return}ML.no=1;/* a browser that takes the pointer and drops it straight away isn't Esc. Stop asking it */if(!had||n-ML.at<900){if(++ML.bad>1)ML.dead=1;return}if(mode==='play'&&!S.demo&&!dl){ML.et=n;openMenu()}});
document.addEventListener('pointerlockerror',()=>{ML.no=1});""")
rep("if(C==='Escape'||e.code==='Escape'){if(!$('#achs').hidden)","if(C==='Escape'||e.code==='Escape'){if(performance.now()-ML.et<400)return;if(!$('#achs').hidden)")
rep("$('#go').onclick=()=>{A.init();","$('#go').onclick=()=>{mlArm();A.init();")
rep("$('#cont').onclick=()=>{A.init();","$('#cont').onclick=()=>{mlArm();A.init();")
rep("el('#jour',0);mode=mWas;if(A.c)A.o.gain.value=A.on?.7:0}","el('#jour',0);mode=mWas;if(A.c)A.o.gain.value=A.on?.7:0;if(ML.on&&mode==='play'){ML.no=0;ML.t=.6;mlGo()}}")
rep("skTick(dt);padTick(dt);step(dt);render()","mlTick(dt);skTick(dt);padTick(dt);step(dt);render()")
rep("drag or arrows to look","mouse or arrows to look")

# ---------- the graveyard: Oscar comes up the street and in through the gate, where you can see him do it ----------
rep("await wait(1.6);A.lock('chain');S.yo=1;Object.assign(osc,OSC0,{hide:0,ill:1,x:14.1,z:14.9,yaw:0,lean:.12,hp:.25});await walkP(osc,[[14.3,16.4],[14.95,17.45]],1.0);",
"await wait(1.2);A.lock('chain');S.yo=1;/* he starts out of sight, behind the fence on the street side, and walks in through the gate */Object.assign(osc,OSC0,{hide:0,ill:1,x:12,z:12.2,yaw:0,lean:.12,hp:.25});{const fo=track(osc,.03);await walkP(osc,[[12.25,14.3],[14.1,14.9],[14.3,16.4],[14.95,17.45]],1.05,()=>{if(osc.z>13.8)fo()})}")

# ---------- the journal: main quests, side quests, and one line for the rest of town ----------
rep("'The little man in the saloon'","'The sleeping man'")
rep("['osc',()=>'Oscar Laboux',()=>S.met,","['osc',()=>S.rd||S.rul||S.ros?'The rougarou':'Oscar Laboux',()=>S.met,")
rep("L.push({id,n:nm(),o,q,k:know2,th,","L.push({id,n:nm(),sub:id==='judge'&&S.jn!==1&&!S.fin?'Who is he?':'',o,q,k:know2,th,")
a=s.index("L.sort((a,b)=>a.r-b.r);let sec='';");b=s.index("\nif(rule)B.append(E('h3','Don\\'t forget')",a)
s=s[:a]+"""/* the four that matter come first, always in the same order. Then whatever else you've got going. Then the rest of town, as one line */
const MQ=['judge','osc','nob','hez'],SQ=['doc','sly','dep','jack'],
ent=c=>{const h=E('h2',c.n);h.append(E('b',c.o.todo.length?'!':c.q?'? ? ?':'',c.o.todo.length?'go':'qq'));B.append(h);if(c.sub)B.append(E('p',c.sub,'qn'));for(const z of S.jo.filter(q=>q[0]===c.id).slice(-6))B.append(E('p',z[1],'sx'));for(const z of c.o.todo)B.append(E('p',z[0],'do'));if(c.q)B.append(E('p',c.q,'ask'));for(const d of c.o.done)B.append(E('p',d,'dn'));for(const d of c.k)B.append(E('p',d,'dn'));if(c.o.todo.length||c.q)for(const t of c.th)B.append(E('p',t,'th'))},
main=MQ.map(id=>L.find(c=>c.id===id)).filter(Boolean),side=SQ.map(id=>L.find(c=>c.id===id)).filter(c=>c&&(c.o.todo.length||c.q||c.o.done.length||c.k.length)),town=L.filter(c=>!MQ.includes(c.id)&&!SQ.includes(c.id));
if(main.length){B.append(E('h3','Main quests'));main.forEach(ent)}
if(side.length){B.append(E('h3','Side quests'));side.forEach(ent)}
if(town.some(c=>c.q)||town.some(c=>c.k.length)){B.append(E('h3','Around town'));if(town.some(c=>c.q))B.append(E('p','Ask around town for more information.','do'));for(const c of town)for(const d of c.k)B.append(E('p',c.n+': '+d,'dn'))}"""+s[b:]
rep("#jour p.th{font-style:italic;","#jour h3{font-size:20px}#jour p.qn{font-style:italic;color:#23130c}#jour p.th{font-style:italic;")
#@@MORE
open(p,'w').write(s)
