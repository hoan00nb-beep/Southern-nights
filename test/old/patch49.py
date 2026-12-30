import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
r("badge:0,pot:0,sv:0,show:0,","badge:0,vq:0,lost:0,aq:{},pot:0,sv:0,show:0,")
r("sct:0,badge:0,pot:0,sv:0,btn:0","sct:0,badge:0,vq:0,lost:0,pot:0,sv:0,btn:0",s.count("sct:0,badge:0,pot:0,sv:0,btn:0"))
r("badge:S.badge,pot:S.pot,","badge:S.badge,vq:S.vq,lost:S.lost,pot:S.pot,")
r("const KEYP=50,POTP=80;","const KEYP=50,AGAIN=20;")
i=s.index("async function cutTalk(){");j=s.index("const HUM=[",i)
s=s[:i]+r"""/* he knows what everything in this town is, and he can't help telling you */
async function cutTalk(){cut(1);const p=kell,h0=p.hp,lk=p.look,q=(t,o)=>say(p.name,t,o);await camTo(.5,{...aim(cam,headPos(p)),fov:44,sy:-.14});p.stare=1;p.look=null;tween(.4,t=>p.hp=lerp(h0,.02,t));let first=1;S.aq=S.aq||{};
while(1){const L=[];if(S.vq&&!S.pot)L.push(['Let\'s play for that bottle','play']);if((S.board||S.cab)&&!S.vq&&!S.pot)L.push(['What\'s a visage?','vis']);if(!S.aq.rou)L.push(['What\'s a rougarou?','rou']);if(S.slept&&S.rump<2&&!S.aq.lit)L.push(['Who\'s the little man in the saloon?','lit']);if(!S.aq.jud)L.push(['What about the judge?','jud']);
const G=first?pick(['Back so soon?','Go on, ask me something.','I\'ve got nothing but time.']):pick(['What else?','Mm-hm?']);if(!L.length){await q(pick(['Welcome to Mercy.','Mind the stairs.']));break}
const k=[...L.slice(0,4).map(l=>l[1]),'no'][await q(G,[...L.slice(0,4).map(l=>l[0]),first?'Just looking':'That\'s all'])];first=0;if(k==='no')break;S.aq[k]=1;
if(k==='rou')await q('A man with a bad bite and worse luck. You could rob one blind with a sack of beans. He\'d stop to count them.');
if(k==='lit')await q('Him? He does folks a favor, and then he wants something for it. They always want to know if you\'ve guessed their name. Vain little things.');
if(k==='jud'){S.quiet=1;const s0=p.smile;await tween(.6,t=>p.smile=lerp(s0,0,t));await wait(1);await q('He\'s a customer.');S.quiet=0}
if(k==='vis'){await q('A visage? That\'s about the most pointless thing there is.');await q('It hasn\'t got a face, so it steals one. A month later that one\'s falling off, and it has to go steal another. Where does that get you?');tween(.6,t=>p.smile=.75*t);await wait(.4);S.show='bot';A.s('glass',.4,1.4);await q('Now, this. One swallow of this and you\'ve got a whole new face.');await q('They\'d do anything for a bottle. Too bad they\'re no good at cards.');S.show=0;S.vq=1;save();tween(.5,t=>p.smile=.75*(1-t))}
if(k==='play'){if(await slyStake(p,q))return;break}}
p.stare=0;p.look=lk||[0,.8,-10];p.hp=.3;p.smile=0;save();await back(.4);cut(0)}
/* what would a man like that want? */
async function slyStake(p,q){if(!S.lost){const i=await q('What\'ve you got that I\'d want?',S.badge?['This badge','Nothing']:['Nothing yet']);if(!S.badge||i!==0){await q('Then don\'t waste my evening.');cap(S.badge?'':'What would a man like that want?',0,5);return 0}
S.show='badge';A.bell();await wait(1.7);S.show=0;S.quiet=1;await wait(.8);await q('He ran me out of town with that.');S.quiet=0;await q('All right. That badge against this bottle.')}
else{if(S.money<AGAIN){await q('It\'s $'+AGAIN+' if you want another try at it. Come back when you\'ve got it.');return 0}if(await q('You want your badge back? $'+AGAIN+', and I\'ll put the bottle up again.',['Deal','Not now'])!==0)return 0;S.money-=AGAIN;A.cash();hud()}
let win=0;await lesson(p,0,-9.35,async st=>{win=await slyGame(p,st)});cut(1);p.stare=1;p.look=null;await camTo(.5,{...aim(cam,headPos(p)),fov:44,sy:-.14});
if(win){S.lost=0;S.pot=1;save();await wait(.7);await q('Huh.');await q('I let you have that one.');S.show='bot';A.s('glass',.5,1.2);await q('You be careful with it. This one\'s permanent.');S.show=0}else{S.lost=1;save();await tween(.6,t=>p.smile=.8*t);await q('I\'ve wanted that badge for a long time.')}
p.stare=0;p.look=[0,.8,-10];p.hp=.3;p.smile=0;await back(.5);cut(0);cap(win?'Who would want this?':'He only smiles when he\'s lying.',0,6);return 1}
/* same game Tully plays, only there's nobody in the room for him to look at. He smiles like the doctor when he lies */
async function slyGame(p,st){const T=(t)=>{talk(t);SPK={p,t:tm+.5+t.length/22};for(let i=0;i<min(9,t.length/5);i++)A.t(105*R(.94,1.06),.06,.06,'square',100,i*.07)},nm=v=>({1:'an ace',8:'an eight',11:'a jack',12:'a queen',13:'a king'})[v]||'a '+['','','two','three','four','five','six','seven','eight','nine','ten'][v];let ok=0;
T('I draw one and tell you what it is. You tell me if I\'m lying. Two out of three.');await choose([['go','Deal']]);const plan=shuf([1,0,random()<.5?1:0]);
for(let i=0;i<3;i++){const L=$('#lab'),real=nc(),lie=plan[i];let cl=real.v;while(lie&&cl===real.v)cl=1+floor(random()*13);L.innerHTML='<div class="big"><div class="card back"></div></div>';A.card();await wait(R(.5,1));T(`${i+1} of 3. This one's ${nm(cl)}.`);await wait(.3);const sp=max(.17,.36-S.social*.03),to=lie?0:pick([1,2,3]);
await tween(sp,t=>{if(lie){p.smile=.7*t;p.hp=-.04*t}else if(to===1)p.hy=.5*t;else if(to===2)p.hp=.3*t;else p.hr=.24*t});await wait(.14);await tween(sp,t=>{if(lie){p.smile=.7*(1-t);p.hp=-.04*(1-t)}else if(to===1)p.hy=.5*(1-t);else if(to===2)p.hp=.3*(1-t);else p.hr=.24*(1-t)});p.smile=0;
const g=await choose([['t','He\'s telling the truth'],['l','He\'s lying']]);L.innerHTML=`<div class="big">${ch(real)}</div>`;const good=(g==='l')===!!lie;if(good){ok++;A.t(420,.15,.15,'triangle',640)}else A.buzz();T(good?lie?'Well, look at you.':'Honest as the day.':lie?'You believed me. Folks do.':'That was the truth. It happens.');await wait(1.5)}
T(`${ok} of 3.`);await wait(1);$('#lab').innerHTML='';return ok>1}
"""+s[j:]
# the deputy doesn't know about the bottle, just the man who'd know
r("['Something that\\'s wearing him']","['A visage. It\\'s wearing him']")
r("await q('He ran a medicine man out of town with that. Fella had a bottle he said could change how a man looks.');","await q('He ran a medicine man out of town with that. Fella would\\'ve known all about your visage.');")
r("cap('A bottle that changes how a man looks.',0,5)}","cap('Somebody in this town isn\\'t going to like seeing this badge.',0,5)}")
# thoughts
i=s.index("if(S.badge&&!S.pot&&scn==='cel')return");j=s.index("if(!S.conf&&!S.sv&&!S.debt&&(S.sct===1",i)
s=s[:i]+"if(scn==='cel'&&S.cutr&&S.wall>.9&&!S.pot&&!S.conf&&(S.board||S.cab)){if(!S.vq)return'If anybody knows what a visage is, he does.';if(S.badge)return S.lost?'I want that badge back.':'I\\'ve got something he\\'d play for.'}\nif(S.pot===1&&(scn==='cel'||scn==='sal')&&canGive())return'Who would want this?';\n"+s[j:]
i=s.index("if(S.pot===1&&scn==='sal'&&!S.debt&&S.rump<2)return");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("['It\\'s a new face. It\\'d be yours']","['It\\'s a new face. It\\'s permanent']")
r("'He\\'s got a bottle that changes how a man looks.'","'Ask him what a visage is, then play him for the bottle.'")
open(p,'w').write(s);open('/tmp/a.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
