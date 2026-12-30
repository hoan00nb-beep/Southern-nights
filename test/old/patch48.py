import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
r("key:0,tr:0,badge:0,pot:0,sv:0,show:0,","key:0,tr:0,sct:0,badge:0,pot:0,sv:0,show:0,")
r("jn:0,key:0,tr:0,badge:0,","jn:0,key:0,tr:0,sct:0,badge:0,",s.count("jn:0,key:0,tr:0,badge:0,"))
r("tr:S.tr,badge:S.badge,","tr:S.tr,sct:S.sct,badge:S.badge,")
# he can't talk, so he writes it down
r("await say('','There\\'s nothing there. Somebody took it.');S.cab=1;save();","await say('','There\\'s nothing there. Somebody took it.');await camTo(.7,{fov:40});m.tin=0;m.aR=[.7,1.5,-.1];for(let i=0;i<11;i++){A.n(.09,.25,R(2600,4200),1400,'bandpass',i*.16)}await tween(1.9,t=>{m.hp=.32*sin(min(1,t*4)*PI/2);m.aR=[.7+.05*sin(tm*19),1.5+.05*sin(tm*23),-.1+.04*sin(tm*15)]},t=>t);await tween(.4,t=>{m.hp=.32*(1-t);m.aR=[lerp(.7,1.1,t),lerp(1.5,.9,t),-.1]});S.show='page';await say('','He writes it down for you.');await wait(.3);S.show=0;m.aR=null;S.cab=1;if(S.sct===1)S.sct=2;save();")
r("S.cab?note('He just keeps holding up the picture.')","S.cab?note('He keeps tapping the page. \"They don\\'t last him.\"')")
r("tex('want',64,80,","tex('page',128,160,(x,w,h)=>{fill(x,'#d6caa6',w,h);spk(x,w,h,900,.25);x.fillStyle='rgba(120,90,50,.25)';x.fillRect(0,78,w,2);x.fillStyle='#201612';x.textAlign='left';x.font='italic bold 15px Georgia,serif';[['That\\'s my face',12,30,-.03],['he\\'s got on.',14,48,.02],['They don\\'t',12,78,.03],['last him.',16,96,-.04],['He cried when',10,126,.03],['he took it.',14,144,-.02]].forEach(([t,a,b,c])=>{x.save();x.translate(a,b);x.rotate(c);x.fillText(t,0,0,106);x.restore()})},false);\ntex('want',64,80,")
r("draw(S.show==='key'?KEYM","if(S.show==='page'){draw(PAGM,'page',mul(M,RY(-sin(tm*.9)*.36),RZ(-.05)),ONE,.5);return}draw(S.show==='key'?KEYM")
r("function showDraw(){","const PAGM=mk(g=>{for(const z of[.001,-.001])g.quad([-.12,-.15,z],[.12,-.15,z],[.12,.15,z],[-.12,.15,z])});\nfunction showDraw(){")
# ---- the deputy's favor
r("{r:1,q:'It got quiet at night.","{c:1},\n{r:1,q:'It got quiet at night.")
r("else await q(S.tr===3&&!S.ros?'You came back.':'All right. Tell it straight this time.');","else await q(S.tr===3||S.tr===4&&!S.ros?'You came back.':'All right. Tell it straight this time.');")
r("const d=DQ[S.tr];if(d.r&&!S.ros){","const d=DQ[S.tr];if(d.c){if(await favor(p,q)==='go'){await back(.4);cut(0);return}if(scn!=='dep')return;S.tr++;save();continue}\nif(d.r&&!S.ros){")
r("if(S.tr===4){await q('Don\\'t do that.","if(S.tr===5){await q('Don\\'t do that.")
r("await q(S.tr===3?'And you just come out","await q(S.tr===4?'And you just come out")
r("if(S.tr===4)p.hold=null,p.aR=null}","if(S.tr===5)p.hold=null,p.aR=null}")
r("hold:S.badge||S.tr>3?null:'gun',aR:S.badge||S.tr>3?null:","hold:S.badge||S.tr>4?null:'gun',aR:S.badge||S.tr>4?null:")
r("async function depTalk(){","""/* there's a man at the bar who isn't who he says he is */
async function favor(p,q){if(S.conf||S.sv){await q(S.conf?'I saw what happened to that fella down at the gate. I\\'ve got a good view of it from here.':'That fella at the bar looks different. Better.');return'ok'}
if(S.cab){const i=await q('You\\'ve been out there. What\\'d you find?',['Nothing','A man with no face','I never went']);if(i!==1){S.quiet=1;await wait(.7);await q('You\\'re a bad liar for a card cheat. Get out.');S.quiet=0;await go('hall',.35,.4,PI,'He can tell when I\\'m lying.');return'out'}
await wait(.7);await q('Then who have I been sitting next to?',['Something that\\'s wearing him']);await wait(.9);await q('A whole month I sat by him. He always looked like he wanted to ask me for something.');S.sct=3;return'ok'}
if(S.sct){await q('Go on, while he\\'s still down at the bar. South, past the gate.');return'go'}
await q('There\\'s a fella down at the bar that calls himself Nobody. He\\'s got a cabin out past the south gate.');await q('We used to go fishing. Then a month ago he sat down next to me, and he didn\\'t know who I was.');
if(await q('Go look in that cabin for me, while he\\'s at the bar.',['I\\'ll go','Not right now'])===0){S.sct=1;save();await q('Don\\'t let him see you leave.')}return'go'}
async function depTalk(){""")
r("await q('He ran a medicine man out of town with that. Fella sold something in a brown bottle.');","await q('He ran a medicine man out of town with that. Fella had a bottle he said could change how a man looks.');")
r("cap('Somebody in this town isn\\'t going to like seeing this badge.',0,5)}","cap('A bottle that changes how a man looks.',0,5)}")
r("return'I wonder what he\\'d do if he saw this badge.';","return'I wonder what he\\'d do if he saw this badge.';\nif(S.pot===1&&scn==='cel'&&!S.sv)return'It doesn\\'t wear off. The ones he takes always do.';\nif(!S.conf&&!S.sv&&!S.debt&&(S.sct===1||S.sct===2)&&/town|sal|lob|hall/.test(scn))return S.sct===1?'Nobody\\'s still at the bar. That cabin ought to be empty.':'The deputy\\'s going to want to know about this.';")
r("return'I know somebody who could use a new face.'","return'If this one doesn\\'t wear off, he could quit taking them.'")
# ---- the gate
r("if(pl.z>14.6&&S.debt&&!S.conf){","if(pl.z>14.6&&!S.conf&&(S.debt||S.sct===1||S.sct===2)){")
# ---- Nobody, once you know
r("const canGive" if "const canGive" in s else "/* Nobody, before he gets his name back */","""const canGive=()=>S.pot===1&&!S.debt&&!S.sv&&S.rump<2;
/* you know, and he can tell */
async function faceoff(m){if(S.debt||S.rump===2)return confront();cut(1);const y0=m.yaw;m.stare=1;await tween(.35,t=>m.yaw=y0+angd(y0,atan2(pl.x-m.x,pl.z-m.z))*t);m.aR=null;await faceUp(m,.45,1.1);if(await say(m.name,'You keep looking at my face.',['Whose is it?','No, I\\'m not'])===0)return confront();m.yaw=y0;m.stare=0;await back(.35);cut(0)}
/* Nobody, before he gets his name back */""")
r("m===MP[4]&&S.cab&&!S.conf?confront():m===MP[4]&&S.pot===1&&!S.debt?potion():chat(m)","m===MP[4]&&canGive()?potion():m===MP[4]&&S.cab&&!S.conf&&!S.sv?faceoff(m):chat(m)")
r("m===MP[4]&&S.pot===1&&!S.debt&&!S.cab?'Give him the bottle'","m===MP[4]&&canGive()?'Give him the bottle'")
# if you know what he is and wake up the name anyway
r("await say(n.name,'I had your job once. He couldn\\'t find me","if(S.cab){await say(n.name,'And you\\'ve been out to the cabin. So you know what I am.');confront();return}\nawait say(n.name,'I had your job once. He couldn\\'t find me")
r("cut(0);cap('South, past the gate. A cabin out in the trees.',0,5)}","S.quiet=0;cut(0);cap(S.debt?'South, past the gate. A cabin out in the trees.':'',0,5)}")
r("sal:()=>S.cab&&!S.conf?","sal:()=>S.cab&&!S.conf&&!S.sv&&(S.debt||S.rump===2)?")
# ---- skip list
r("['Mr. Sly and the badge','He sells something in a brown bottle.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:5,badge:1}","['The deputy\\'s favor','He wants you to look in a cabin while Nobody\\'s at the bar.',{...DONE,key:1,tr:3,sct:1},()=>go('out',0,.6,0,'There\\'s a light way out there.')],\n['Mr. Sly and the badge','He\\'s got a bottle that changes how a man looks.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1}")
r("key:1,tr:5,badge:1,pot:1}","key:1,tr:6,sct:3,board:1,cab:1,badge:1,pot:1}")
open(p,'w').write(s);open('/tmp/a.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
