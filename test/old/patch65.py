p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("ev:0,vt:0,te:0,","ev:0,hp:0,hd:0,vt:0,te:0,")
r("ev:S.ev","ev:S.ev,hp:S.hp,hd:S.hd")
# he'll take it now even with his name back, and he waits at the bar for it
r("const canGive=()=>S.nm!==1&&S.pot===1&&!S.debt&&!S.sv&&S.rump<2;","const canGive=()=>S.nm!==1&&S.pot===1&&!S.sv&&(S.hp===1||!S.debt&&S.rump<2),nobOut=()=>canGive()&&!S.hp;")
r("if(S.tl===1&&!S.cab||canGive())setNob()","if(S.tl===1&&!S.cab||nobOut())setNob()")
r("(S.conf||S.tl===1&&!S.cab||canGive())?1:0","(S.conf||S.tl===1&&!S.cab||nobOut())?1:0")
r("S.tl===1&&!S.cab||canGive()?nobCab()","S.tl===1&&!S.cab||nobOut()?nobCab()")
r("out:()=>S.tail&&!S.tail.done?'Not too close.':canGive()?","out:()=>S.tail&&!S.tail.done?'Not too close.':nobOut()?")
r("if(canGive()&&/cel|sal|town/.test(scn))return","if(S.hp===1&&!S.sv&&!S.conf&&S.pot<2&&!(S.pk&&S.ev>1&&S.ev<5)&&/cel|sal|town|lob|hall|doc/.test(scn)){const b=scn==='cel';if(S.pot)return scn==='sal'?'Nobody\\'s waiting on this.':'I ought to get this to Nobody.';if(!S.hd&&S.ev<5)return scn==='doc'?'He might have something for Nobody.':'Nobody said to ask the doctor.';return S.ev>=7?b?'He kept all kinds of bottles down here.':'Mr. Sly kept all kinds of bottles down there.':S.badge?b?'If anybody\\'s got something like that, he does.':'Mr. Sly has a bottle for everything.':'Mr. Sly has a bottle for everything, but he won\\'t talk to just anybody.'}\nif(canGive()&&/cel|sal|town/.test(scn))return")
# ---- the scars
r("await say('','Stitches. All the way around.');n.hp=0;","const ask=S.rump===2&&S.pot!==2&&!S.sv;await say('','Stitches. All the way around.',ask?['Ask about the scars']:undefined);n.hp=0;")
r("await say(n.name,'You went and talked to him.');cam.sy=0;A.drone(.35,1);await wait(.7);\n","await say(n.name,'You went and talked to him.');if(ask){await wait(.4);n.aR=[1.3,2.25,-.5];await say(n.name,'It\\'s coming loose. It always does.');n.aR=null;if(await say(n.name,'Will you help me?',['Yes','No'])===0){await willHelp(n);return}}await ripOff(n)}\n/* you said no */\nasync function ripOff(n){cam.sy=0;A.drone(.35,1);await wait(.7);\n")
r("async function confront(){","""/* you said yes */
async function willHelp(n){await wait(.5);await tween(.5,t=>n.hp=.22*t);await say(n.name,'I need something to replace them. The faces. They don\\'t last long, and then I have to go find another one.');await tween(.4,t=>n.hp=.22*(1-t));await say(n.name,'I don\\'t want to do that anymore.');await say(n.name,'Maybe ask the doctor.');S.hp=1;S.debt=0;n.open=0;n.hr=0;n.stare=0;save();S.quiet=0;A.drone(0,.5);cam.sy=0;await back(.5);cut(0);if(n.z>1)walkP(n,[[-3.1,-.7],[-6.3,-.95],[-7.2,-1.6]],2).then(()=>{n.yaw=PI/2;n.home=[-7.2,-1.6,PI/2,'stand']})}
async function helpTalk(n){cut(1);const y0=n.yaw;n.stare=1;await tween(.35,t=>n.yaw=y0+angd(y0,atan2(pl.x-n.x,pl.z-n.z))*t);n.aR=null;await faceUp(n,.5,1.05,42);if(S.pot===2){await say(n.name,'You had it. You had it, and you gave it to him.');S.quiet=1;await ripOff(n);return}
if(await say(n.name,'Did you find anything?',['Not yet','I can\\'t help you'])===1){S.quiet=1;await wait(.6);await ripOff(n);return}await say(n.name,S.hd||S.ev>=5?'Somebody in this town has to have something.':'Please. Ask the doctor.');n.yaw=y0;n.stare=0;await back(.35);cut(0)}
async function confront(){""")
r("if(S.debt||S.rump===2)return confront();cut(1);const y0=m.yaw;","if(S.hp===1)return helpTalk(m);if(S.debt||S.rump===2)return confront();cut(1);const y0=m.yaw;")
# ---- and he already knows who he is
r("async function thanks(n){await say(n.name,'I remember.');A.drone(.02,2);await camTo(.5,{fov:58});await walkP(n,[[-6.3,-.95],[-3.1,-.7],[-2.75,3.7]],1.7,track(n,.14));n.yaw=atan2(cam.x-n.x,cam.z-n.z);await camTo(.5,{...aim(cam,headPos(n)),fov:44,sy:-.18});S.sv=2;","async function thanks(n,here){if(!here){await say(n.name,'I remember.');A.drone(.02,2);await camTo(.5,{fov:58});await walkP(n,[[-6.3,-.95],[-3.1,-.7],[-2.75,3.7]],1.7,track(n,.14));n.yaw=atan2(cam.x-n.x,cam.z-n.z);await camTo(.5,{...aim(cam,headPos(n)),fov:44,sy:-.18})}S.hp=S.hp?2:0;S.sv=2;")
i=s.index("await say(n.name,cb?'I left my name with that little fella at the bar.");s=s[:i]+"if(!cb&&S.rump===2){await thanks(n,1);return}"+s[i:]
# ---- the doctor
r("if(S.doc&&S.cutr&&!S.hyde&&S.el<3&&await elixir(p))return;","""if(S.hp===1&&!S.pot&&!S.hd&&S.doc&&await say(p.name,'What can I do for you?',['Could you give a man a new face?','Something else'])===0){p.ges=0;S.quiet=1;tween(.5,t=>p.lens=t);await wait(1.2);await say(p.name,'A new face? Whoever for?',['A friend']);await tween(.5,t=>p.lens=1-t);await say(p.name,'I set bones and I sit up with fevers. That isn\\'t any medicine I\\'d know about.');await say(p.name,'You\\'d want a man with fewer scruples than me.');p.ges=1;S.quiet=0;S.hd=1;save();await back(.4);cut(0);cap('A man with fewer scruples.',0,4);return}
if(S.doc&&S.cutr&&!S.hyde&&S.el<3&&await elixir(p))return;""")
# ---- the bottle on his desk
r("on:()=>S.ev>=7&&S.vq&&!S.pot","on:()=>S.ev>=7&&(S.vq||S.hp===1)&&!S.pot")
r("if(S.ev>=7&&S.vq&&!S.pot)draw(BOTM","if(S.ev>=7&&(S.vq||S.hp===1)&&!S.pot)draw(BOTM")
r("await say('','The one he wouldn\\'t stop bragging about. A whole new face.');","await say('',S.vq?'The one he wouldn\\'t stop bragging about. A whole new face.':'There\\'s a tag on it. \"New face. Permanent.\"');")
r("S.show=0;await back(.3);cut(0);cap('Who would want this?',0,5)","S.show=0;await back(.3);cut(0);if(!S.hp)cap('Who would want this?',0,5)")
r("await back(.5);cut(0);cap('Who would want this?',0,6);return 1}","await back(.5);cut(0);if(!S.hp)cap('Who would want this?',0,6);return 1}")
# ---- skip list
r("['Nobody\\'s stitches','Back from the cabin. Go talk to him.',","['Nobody\\'s bottle','He asked you for help, and you found something.',{...DONE,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1,board:1,cab:1,hp:1,hd:1,pot:1},()=>go('sal',0,4.6,PI)],\n['Nobody\\'s stitches','Back from the cabin. Go ask about his neck.',")
open(p,'w').write(s)
