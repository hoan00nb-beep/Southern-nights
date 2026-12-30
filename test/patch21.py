import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
def cutout(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
r("const GOOD='Doc Kell',BAD='Cutter';","const GOOD='Doc Kell',BAD='Cutter';\n/* nobody finds out who he is yet. Set to 1 when it's time: the headstone turns and the doctor can be confronted */\nconst REVEAL=0;")
r("ready=S.cutr&&S.stone&&!S.hyde","ready=REVEAL&&S.cutr&&S.stone&&!S.hyde")
r(",['Who wrote the letter about Oscar?',0]]","]")
r("(i===0||(i===1?S.hc:S.clue.letter))","(i===0||S.hc)")
r("if(S.stone){note(","if(!REVEAL){note('Blank stones, cut ahead of time. One of them\\'s turned to face the fence.');return}if(S.stone){note(")
# the cellar man
r("await say(p.name,'You ever wonder how he knows who to ask for? Somebody writes to him.');await say(p.name,'I just keep the bottles. Don\\'t ask me who. And leave that back wall alone.');","await say(p.name,'Stay down here till he settles. I do.');await say(p.name,'I just keep the bottles. And leave that back wall alone.');")
r("Something behind the back wall is scratching. It sounds like a pen.","Somebody behind the back wall is humming.")
r("Every bottle has dust on it but one. Behind it, the scratching stops. Then it starts again.","Every bottle has dust on it but one. Behind it, the humming stops. Then it starts again.")
cutout("if(S.hyde){await say(p.name,'You figured it out.","p.stare=0;await back(.4);cut(0)}","await say(p.name,S.cutr?'You met him, then. Did he say welcome? That\\'s good. He doesn\\'t always.':'I told you. Leave that wall alone.');")
# he says hello, and that's it
cutout("async function meetCut(){","async function cutTalk(){","""async function meetCut(){cut(1);const p=kell,c={x:0,y:1.2,z:-8.85};A.drone(.18,1);await camTo(1.3,{...c,...aim(c,headPos(p)),fov:46,sy:-.16});await wait(1.4);await say(p.name,'Well now. Company.');const h0=p.hp;p.stare=1;p.look=null;await tween(1.6,t=>{p.hp=lerp(h0,-.22,t);track(p,.12)()});await camTo(.8,{z:-9.15,y:1.42,...aim({x:0,y:1.42,z:-9.15},headPos(p)),fov:40});await wait(.4);await say(p.name,'You\\'re the new fella. Folks call me '+BAD+'.');tween(2.4,t=>{p.smile=lerp(0,.9,t);p.mo=.5*t});await wait(1.1);await say(p.name,'Welcome to Mercy.');await wait(.9);S.cutr=1;save();A.drone(.06,1);await tween(1,t=>{p.smile=.9*(1-t);p.mo=.5*(1-t);p.hp=lerp(-.22,.3,t)});p.look=[0,.8,-10];p.stare=0;await back(.5);cut(0)}
""")
r("pick(['Still here?','I\\'m working.','Mind the stairs.'])","pick(['Welcome to Mercy.','Go on, now.','Mind the stairs.'])")
cutout("const pen=dt=>{","const val=h=>","""const HUM=[0,3,5,7,5,3,2,-2,0,0,3,7,8,7,3,0];
const pen=dt=>{if(kell.hide||kell.stare||dl)return;S.pn=(S.pn||0)-dt;if(S.pn<0){const i=S.hm=((S.hm??-1)+1)%HUM.length,d=hypot(cam.x-kell.x,cam.z-kell.z),v=clamp(1.15-d/14,.2,1)*(S.wall>.5?.13:.075),f=131*2**(HUM[i]/12);S.pn=i%8===7?1.7:pick([.42,.42,.63]);A.t(f,.6,v,'triangle',f*.99);A.t(f*2.01,.5,v*.3,'sine')}};
""")
# his room: bottles and a drink, nothing to read
r("G('pig').quad([-2.2,.45,-11.93],[2.2,.45,-11.93],[2.2,2.2,-11.93],[-2.2,2.2,-11.93],[1,.94,.86],1,1);","G('shelf').quad([-2.2,.45,-11.93],[2.2,.45,-11.93],[2.2,2.2,-11.93],[-2.2,2.2,-11.93],[1,.94,.86],1.6,1);")
cutout("for(let i=0;i<9;i++)at(mul(T(.32+((i*7)%5)*.12","for(const[x,z]of[[-1.9,-8.7]","at(T(.48,.79,-10.05),()=>{W.lathe([[.045,0],[.045,.17],[.016,.22],[.016,.29],[.001,.29]],8,[.62,.34,.12]);W.box(0,.05,.044,.06,.08,.006,[.85,.78,.6])});at(T(.22,.79,-9.95),()=>{W.lathe([[.026,0],[.032,.075],[.028,.075],[.024,.014],[.001,.013]],9,[.78,.86,.84]);W.lathe([[.026,.04],[.001,.041]],9,[.75,.36,.08])});\n")
r("aR:[.95,.75,-.1],aL:[.8,.9,.2],look:[0,.8,-10]","aR:[.95,.6,.02],aL:[.8,.9,.2],look:[0,.8,-10]")
# things to look at: planted, but nobody explains them
r("Carbolic, twice a day. Beautiful handwriting. Every tail hooks to the left.","Carbolic, twice a day. He has beautiful handwriting.")
r("Ambrose Kell, Doctor of Medicine, 1841. That would make him awful old.","Ambrose Kell, Doctor of Medicine. Philadelphia, 1841.")
r("A black coat and a black hat. There\\'s mud on the hem, and it smells like wine.","A black coat and a black hat. There\\'s mud on the hem.")
i=s.index(",{x:.75,z:-9.9,r:1.6,l:()=>'Read the letters'");j=s.index("}}],\ncab:",i);s=s[:i]+s[j+2:]
# arrows: doctor, cellar, then back to the judge
r("!S.cutr||!S.tip?[0,3.4,-11.8]:!S.stone?[12.3,1.7,14.2]:!S.hyde?[-10.9,2.25,8.5]:[11.2,2.9,-3]","!S.cutr?[0,3.4,-11.8]:REVEAL&&!S.stone?[12.3,1.7,14.2]:REVEAL&&!S.hyde?[-10.9,2.25,8.5]:[11.2,2.9,-3]")
r("lob:()=>S.slept&&!S.hyde?null","lob:()=>S.slept&&!S.cutr?null");r("hall:()=>S.slept&&!S.hyde?","hall:()=>S.slept&&!S.cutr?")
r("doc:()=>!S.doc||(S.cutr&&","doc:()=>!S.doc||(REVEAL&&S.cutr&&")
r(":!S.tip?[PE.cor.x,1.72,PE.cor.z]:null,",":null,");r("S.ch2&&S.doc&&!S.tip)","S.ch2&&S.doc&&!S.cutr)")
# saves from the version where you already found out
r("if(S.door===4){S.dr=1;PE.cor.hide=1}","if(!d.cv){S.cutr=0;if(S.paid){S.money+=50;S.paid=0}}if(!REVEAL)S.hyde=S.stone=S.tip=0;if(S.door===4){S.dr=1;PE.cor.hide=1}")
r("door:S.door>=2?4:0,","door:S.door>=2?4:0,cv:1,")
open(p,'w').write(s)
