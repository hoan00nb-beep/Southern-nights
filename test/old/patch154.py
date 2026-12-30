# v108 (Noah's list, 29 Dec): Mr. Sly needs the badge, the saloon hint, the doctor's lamp waits for the cabin, the razor cutscene, Oscar's bandage,
# Hezekiah's legs, the deputy's hands, blackjack, the journal, and beer.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- two rules that changed. The tests turn them off to play back recordings made under the old ones ----
rep("async function go(to,x,z,yaw,t){","let LAMPW=1,SLYB=1;const lampOK=()=>!LAMPW||S.cab||S.doc||S.dlk;\nasync function go(to,x,z,yaw,t){")
# ---- the doctor's lamp stays dark until you've been out to the cabin and walked back in ----
rep("if(to==='town'&&S.od&&!S.doc&&!S.dlk&&!S.fin&&!S.chase&&S.nm!==1)return docLamp();","if(to==='town'&&S.od&&(S.cab||!LAMPW)&&!S.doc&&!S.dlk&&!S.fin&&!S.chase&&S.nm!==1)return docLamp();")
rep("l:()=>S.od&&S.ev<5?'Go in':'Try the door',f:()=>{if(S.ev>=5){","l:()=>S.od&&lampOK()&&S.ev<5?'Go in':'Try the door',f:()=>{if(S.ev>=5){")
rep("if(S.od)return go('doc',0,2.6,PI,S.doc?'':","if(S.od&&lampOK())return go('doc',0,2.6,PI,S.doc?'':")
rep("()=>{const e=S.ev;if(!S.od)return null;if(e>=7)return{d:'The doctor and Mr. Sly were the same man.","()=>{const e=S.ev;if(!S.od||!lampOK())return null;if(e>=7)return{d:'The doctor and Mr. Sly were the same man.")
rep("['The doctor\\'s open','Oscar\\'s story is over. The lamp\\'s lit across the street.',DONE],","['The doctor\\'s open','You\\'ve been out to the cabin. The lamp\\'s lit across the street.',{...DONE,dlk:1}],")
# ---- Mr. Sly: nothing without the badge ----
a=s.index("if(!S.badge){const i=await q(pick(['Back so soon?','Go on, now.','You lost?'])");b=s.index("S.show='badge';A.bell();",a)
seg=s[a:b];n0=seg.count('MQ')+seg.count('DQ2')+seg.count('BQ');assert n0==18,n0
seg=seg.replace('MQ','MQn').replace('DQ2','DQn').replace('BQ','BQn')
s=s[:a]+"const MQn=SLYB?[]:MQ,DQn=SLYB?[]:DQ2,BQn=SLYB?[]:BQ;"+seg+s[b:]
# somebody in the saloon points you at the badge
rep("if(await slSecret(m,slK(m))){m.yaw=y0;","if(SLYB&&S.cutr&&!S.badge&&!S.said.shf&&MP.indexOf(m)<3){S.said.shf=1;m.known=1;await say(m.name,'Mr. Sly thinks himself to be sheriff.');save();m.yaw=y0;m.stare=0;await back(.35);cut(0);cap('A sheriff would want a badge.',0,4);return}\nif(await slSecret(m,slK(m))){m.yaw=y0;")
# ---- when Oscar walks out, you look at what he left ----
rep("osc.hide=1;A.door();await wait(.6);pl.x=cam.x;pl.z=cam.z;Object.assign(cam,{y:1.62});cut(0);cap('What\\'s that on the counter?',0,5);return}",
"osc.hide=1;A.door();await wait(.7);{const c={x:.6,y:1.5,z:-2.95};await camTo(1.4,{...c,...aim(c,[.55,1.03,-3.83]),fov:42});A.n(.1,.3,5200,2600,'highpass');await wait(1.9);const e={x:-.6,y:1.62,z:.4};await camTo(.9,{...e,...aim(e,[.55,1.03,-3.83]),fov:60})}pl.x=cam.x;pl.z=cam.z;pl.yaw=cam.yaw;pl.pitch=cam.pitch;cut(0);cap('What\\'s that on the counter?',0,5);return}")
# ---- Oscar's bandage ----
a=s.index("const WRAP=mk(");b=s.index("const LTH=mk(",a);s=s[:a]+open('/tmp/wrapnew.js').read()+s[b:]
# ---- Hezekiah's legs hang off the chair now. They used to cut down through the seat to find the floor ----
rep("thighOf=(p,h)=>h?PI/2-Math.asin(","thighOf=(p,h)=>h?p.dng?1.47:PI/2-Math.asin(")
rep("const LM=PE.drk,resetLM=()=>Object.assign(LM,{J:null,","const LM=PE.drk,resetLM=()=>Object.assign(LM,{dng:1,J:null,")
# ---- the deputy: hands up by his shoulders, once, and then they come down ----
rep("const DHR=[.95,1.15,.06,-.1,.1,0,.08,0],DHL=[.8,1.3,.1,-.05,.1,0,.1,0];","const DHR=[.5,2.15,.35,0,.1,0,.05,0],DHL=[.45,2.2,.38,0,.1,0,.08,0];")
rep("aR:S.badge||S.tr>1?null:DHR,aL:S.badge||S.tr>1?null:DHL,","aR:S.badge||S.tr?null:DHR,aL:S.badge||S.tr?null:DHL,")
rep("else if(!(S.hfl&16)){S.hfl|=16;save();await q('You came back.')}\n","else if(!(S.hfl&16)){S.hfl|=16;save();await q('You came back.')}\nif(p.aR||p.aL){await wait(.35);p.aR=p.aL=null;await wait(.8)}\n")
# ---- blackjack: when you stand on more than they've got, they keep asking for cards ----
a=s.index("/* their turn */");b=s.index("if(val(H1)>21)return pay(m,1,'Bust. '+pick(['Son of a bitch.'",a)
old=s[a:b]
new="""/* their turn. They ask for cards until they like what they have. Later, if what you stand on beats them, they ask again */
const theirs=async(more,ask)=>{while(more()){await wait(.35);talk(ask(),VOm(m));
const k=await choose([['hit','Hit them','Deal it straight'],['sink','Cheat','Slip them a bad card'],thr(m)]);
if(k==='threat'){const r=await threaten(m);if(r)return r;continue}
let c=nc();if(k==='sink'){const r=await sink(m);if(r==='caught'){shoot(m,'shot');return'dead'}if(r==='ok'){const v=val(H1);c=nc(v>=12?10:clamp(15-v,2,9));if(v>=12)c.v=pick([10,11,12,13]);if(val([...H1,c])<12)c.v=10;c.sly=1;grow()}else talk('You lose the angle and deal it straight.')}
H1.push(c);A.card();hands();await wait(.45)}};
{const r=await theirs(()=>val(H1)<m.th&&val(H1)<21,()=>m.hands>1||H1.length>2?pick(['Hit me.','One more.','Card.','Hit me again.']):'Hit me.');if(r)return r}
"""
s=s[:a]+new+s[b:]
rep("const a=val(H1),b=val(H2);if(b>21)return pay(m,-1,'You bust. Much obliged.');return pay(m,b>a?1:","if(val(H2)<=21&&val(H1)<val(H2)){await wait(.4);const r=await theirs(()=>val(H1)<val(H2)&&val(H1)<21,()=>pick(['That beats me. Hit me.','I\\'m not staying on that. Card.','One more, then.']));if(r)return r;if(val(H1)>21)return pay(m,1,'Bust. '+pick(['Son of a bitch.','That\\'s not right.','You\\'re kidding.']))}\nconst a=val(H1),b=val(H2);if(b>21)return pay(m,-1,'You bust. Much obliged.');return pay(m,b>a?1:")
# ---- the journal: the main quest, and one line for everything else ----
a=s.index("const L=[];JW.forEach(([id,nm,met,ask,know],i)=>{");b=s.index("el('#jour',1);B.scrollTop=0;A.card()}",a)
s=s[:a]+"""if(S.ch2){const Q=k=>{const j=JR.find(q=>q[0]===k),v=j&&j[2]();return v&&!v.d?v[0]:''};let m=S.nm===1?Q('hez'):'';if(!m)m=Q('osc');
/* after Oscar it's whoever is wearing another man's skin: the deputy, then Nobody. The doctor and Mr. Sly only come into it when Nobody needs something from them */
if(!m)m=S.hp===1?(S.hd&&!S.pot&&!S.cutr&&Q('doc'))||Q('vis')||Q('dep'):Q('dep')||Q('vis');if(!m)m=Q('end');
B.append(E('h3','Main quest'),E('p',m||'Nothing left but to go and see him.','do'),E('h3','Side quest'),E('p','Talk to the people in town.','do'))}
"""+s[b:]
# ---- beer ----
rep("async function diary(){","""const DRK={n:0,on:0};
async function beer(){if(DRK.on)return note('I\\'ve had enough. The room won\\'t hold still.');if(S.money<10)return note('I haven\\'t got ten dollars.');cut(1);const c={x:pl.x,y:1.55,z:-3.5};await camTo(.6,{...c,...aim(c,[pl.x,1.16,-4.3]),fov:52});S.money-=10;A.cash();hud();await wait(.5);A.s('bottle',.5,1.1);await wait(.6);const p0=cam.pitch;await tween(1,t=>cam.pitch=lerp(p0,.6,sin(t*PI)));A.s('glass',.4,.9);DRK.n++;if(S.ch2)save();
await say('',DRK.n===1?'Ten dollars on the bar, and I pour it myself. It\\'s warm.':DRK.n===2?'That\\'s two.':'That\\'s three. The floor\\'s moving.');if(DRK.n>=3){DRK.on=1;AX.drunk=1}await back(.4);cut(0)}
async function diary(){""")
rep("{x:1.6,z:-3.6,r:1.4,l:()=>'Look behind the bar',","{x:-2.2,z:-3.6,r:1.4,l:()=>DRK.on?'Have another':'Buy a beer ($10)',on:()=>pl.z>-4,f:beer},{x:1.6,z:-3.6,r:1.4,l:()=>'Look behind the bar',")
rep("function move(dt){let jx=(K.KeyD?1:0)-(K.KeyA?1:0),jy=(K.KeyW||K.ArrowUp?1:0)-(K.KeyS||K.ArrowDown?1:0);if(joy){jx+=joy.dx;jy-=joy.dy}jx+=PAD.mx;jy-=PAD.my;","function move(dt){let jx=(K.KeyD?1:0)-(K.KeyA?1:0),jy=(K.KeyW||K.ArrowUp?1:0)-(K.KeyS||K.ArrowDown?1:0);if(joy){jx+=joy.dx;jy-=joy.dy}jx+=PAD.mx;jy-=PAD.my;if(DRK.on){/* three beers: your feet have their own ideas */const g=hypot(jx,jy),w=sin(tm*1.3)*.6+sin(tm*3.1)*.3;jx+=w*(.16+.7*min(1,g));jy+=.22*sin(tm*2.2)*min(1,g);pl.yaw+=sin(tm*.9)*dt*.45}")
rep("yaw:pl.yaw,pitch:pl.pitch,roll:0,fov:62+6*RUN.v,sx:0,sy:0})}","yaw:pl.yaw,pitch:pl.pitch,roll:DRK.on&&!calm?.08*sin(tm*1.15)+.04*sin(tm*2.8):0,fov:62+6*RUN.v,sx:0,sy:0})}")
# sober again when you leave the saloon, by the doors or down the cellar
rep("cut(1);if(to!=='out'&&scn!=='out'||to==='cab'||scn==='cab')A.door(","cut(1);if(to!=='sal'){DRK.on=0;DRK.n=0}if(to!=='out'&&scn!=='out'||to==='cab'||scn==='cab')A.door(")
rep("['slt',2,'Steady Hands','Cheated enough to get good at it.',()=>S.sleight>=3],","['slt',2,'Steady Hands','Cheated enough to get good at it.',()=>S.sleight>=3],\n['beer',1,'Three Sheets','Drank three beers at the bar.',()=>AX.drunk],")
open(p,'w').write(s);print('p154 ok')
