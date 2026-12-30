p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ================= the cat walks out instead of sliding: something else was stopping his legs
r("else{c.v=0;if(!c.hold){","else{if(!c.cs)c.v=0;if(!c.hold){")
r("yaw:-PI/2,k:0,v:.55,hold:1,","yaw:-PI/2,k:0,v:.55,cs:1,hold:1,")
r("c.hold=0;c.k=0;c.i=2;","c.hold=c.cs=0;c.k=0;c.i=2;")
# ================= no more Social. You talk to somebody again and they tell you the next thing
r("social:S.social,","social:S.social,said:{...S.said},nch:S.nch,")
r("money:20,sleight:1,social:1,","money:20,sleight:1,social:1,said:{},nch:0,")
r("Object.assign(S,d,{lg:[...(d.lg||[])],","Object.assign(S,d,{said:{...(d.said||{})},lg:[...(d.lg||[])],")
r("<br>Sleight ${S.sleight}, Social ${S.social}`}","<br>Sleight ${S.sleight}`}")
r("<span>Sleight ${S.sleight}, Social ${S.social}</span>","<span>Sleight ${S.sleight}</span>")
r("(q.b&&S.social>=3?q.b:q.a)","(q.b||q.a)")
r("/* what each customer knows. [brush-off, Social 3, Social 5, clue] */","/* what each customer knows. One thing each time you talk to them, and the last one's the clue. Then they start over */")
r("'My grandmother was bayou people. She\\'d have had a word for what\\'s wrong with this town.',","'My grandmother was bayou people. She\\'d have had a word for what\\'s wrong with this town.','If you ever find out who a rougarou is, you don\\'t tell a soul. Not for a year and a day. It comes for whoever says it.',")
i=s.index("const s=S.social,tier=s>=5?2:s>=3?1:0;");j=s.index("const rec=mkP({name:'Receptionist'",i)
s=s[:i]+"""if(S.debt&&m===MP[4]){m.known=1;await say(m.name,'Not in here. Too many ears.');m.yaw=y0;m.stare=0;await back(.35);cut(0);return}
await tellNext(m,m.k,m.t);m.yaw=y0;m.stare=0;await back(.35);cut(0)}
async function tellNext(m,k,t){const n=S.said[k]||0,L=t.length,i=n<L?n:1+(n-L)%(L-1);m.known=1;await say(m.name,t[i]);S.said[k]=n+1;if(i===L-1&&!S.clue[k]){S.clue[k]=1;A.bell()}save();if(n<L-1)cap('I don\\'t think that\\'s everything.',0,3.6);else if(n===L-1)cap('I\\'ll remember that.',0,3.6)}
"""+s[j:]
r("save();m.yaw=y0;m.stare=0;await back(.35);cut(0);cap(S.rip?'I know who that is now.'","S.said[m.k]=max(1,S.said[m.k]||0);save();m.yaw=y0;m.stare=0;await back(.35);cut(0);cap(S.rip?'I know who that is now.'")
# threatening somebody is just the die now
i=s.index("function thr(m){");j=s.index("\n",i)
s=s[:i]+"function thr(m){return['threat','Threaten',m.th0?'Already tried':`Roll ${m.nerve} or better`,m.th0]}"+s[j:]
r("tot=n+S.social,win=","tot=n,win=")
r("`${n} + ${S.social} Social = ${tot}. ${m.name} needs ${m.nerve}.<br>","`${n}. You needed ${m.nerve}.<br>")
# ================= blackjack's the only card game in the saloon. Your hands get better by using them
i=s.index("const dolores=()=>");j=s.index("const tully=()=>");k=s.index("\n",s.index("$('#lab').innerHTML=''}});",j))
s=s[:i]+"""const DOLT=['You deal like somebody taught you wrong on purpose.','Your hands get steadier every time you slip one past them. I can see it from here.','Don\\'t get greedy, honey. They only watch your hands when there\\'s money on the table.'],
TULT=['I used to read faces for a living. I quit when that fella at the bar came in.','A man has to do something with himself when he lies. He can\\'t help it.','There\\'s a fella under this floor who takes a long pull on his cigar when he\\'s lying. He took forty dollars off me before I saw it.'];
const regular=async(p,k,t)=>{if(S.nm===1)return whoAre(p);cut(1);await faceUp(p,.45,1.1);await tellNext(p,k,t);await back(.35);cut(0)},dolores=()=>regular(PE.dol,'dol',DOLT),tully=()=>regular(PE.tul,'tul',TULT);
/* every couple of clean cheats, your hands get steadier */
const grow=()=>{S.nch=(S.nch||0)+1;if(S.demo||S.sleight>=6||S.nch%2)return;S.sleight++;hud();A.t(520,.12,.12,'triangle',760);talk(`Your hands are getting steadier. Sleight is ${S.sleight} now.`)};"""+s[k:]
r("l:()=>'Play Dolores',f:dolores","l:()=>'Talk to her',f:dolores");r("l:()=>'Play Tully',f:tully","l:()=>'Talk to him',f:tully")
r("if(v>=12)c.v=pick([10,11,12,13]);if(val([...H1,c])<12)c.v=10;c.sly=1}","if(v>=12)c.v=pick([10,11,12,13]);if(val([...H1,c])<12)c.v=10;c.sly=1;grow()}")
r("c=nc(b);c.sly=1}else talk('You lose the angle and take","c=nc(b);c.sly=1;grow()}else talk('You lose the angle and take")
r("I\\'m still short of a hundred. Dolores and Tully know some tricks I don\\'t.","I\\'m still short of a hundred. My hands get steadier every time I cheat.")
r(",['queen','Find the queen','Dolores Vane. Follow the queen.'],['read','Read him','Tully Crane. Catch him lying.']]","]")
r("social:['Your Social',3,1,6],","");r("if(k==='blackjack')await table();else if(k==='queen')await dolores();else if(k==='read')await tully();else{","if(k==='blackjack')await table();else{")
# ================= Mr. Sly's cigar is grey unless he's pulling on it
i=s.index("draw(MS.ball,'white',mul(m,T(0,.074,0),Sc(.0085+.0075*c)),");j=s.index(";",s.index(",1)",i))
s=s[:i]+"draw(MS.ball,'white',mul(m,T(0,.074,0),Sc(.0086+.009*c)),[lerp(.34,1.2,c),lerp(.32,.34+(calm?0:.16*sin(tm*17)),c),lerp(.31,.06,c)],c)"+s[j:]
# ================= his table, laid out like the blackjack one
i=s.index("async function slyGame(p,st){");j=s.index("const HUM=[",i)
s=s[:i]+"""async function slyGame(p,st){const T=(t)=>{talk(t);SPK={p,t:tm+.5+t.length/22};for(let i=0;i<min(9,t.length/5);i++)A.t(105*R(.94,1.06),.06,.06,'square',100,i*.07)},nmw=v=>({1:'an ace',8:'an eight',11:'a jack',12:'a queen',13:'a king'})[v]||'a '+['','','two','three','four','five','six','seven','eight','nine','ten'][v];
let ok=0,bad=0;const won=[],pip=v=>`<i class="pip ${v||''}"></i>`,bk='<div class="card back"></div>',gh='<div class="card gho"></div>';
const lay=(i,says,left)=>{$('#n1').textContent=says?'He says':'His card';$('#t1').textContent=says?nm(says):'';$('#t1').className=says?'gold':'';$('#h1').innerHTML=left||gh;$('#n2').textContent='You called';$('#t2').textContent=ok;$('#t2').className=ok>1?'gold':'';$('#h2').innerHTML=[0,1,2].map(k=>won[k]?`<div class="${won[k].good?'yes':'no'}">${ch(won[k].c)}</div>`:gh).join('');$('#h1').style.setProperty('--lap','0px');$('#h2').style.setProperty('--lap','0px');
$('#mid').innerHTML=`<span>${i<0?'Two out of three':`Card <b>${i+1}</b> of 3`}</span><span>Your badge, his bottle</span><span class="sus" role="img" aria-label="${ok} right, ${bad} wrong">${[0,1,2].map(k=>pip(won[k]?won[k].good?'g':'b':k===i?'n':'')).join('')}</span>`};
el('#lab',0);el('#r1',1);el('#r2',1);lay(-1);T('I draw one and tell you what it is. You tell me if I\\'m lying. Two out of three.');await choose([['go','Deal']]);const plan=shuf([1,0,random()<.5?1:0]),f0=cam.fov,A0=[.35,.9,.1],cg=()=>reach(p,xf(bodyM(p).hd,[.05,-.085,.21]));
for(let i=0;i<3&&ok<2&&bad<2;i++){const real=nc(),lie=plan[i];let cl=real.v;while(lie&&cl===real.v)cl=1+floor(random()*13);lay(i,0,bk);A.card();await wait(.7);lay(i,cl,bk);T(`This one's ${nmw(cl)}.`);await camTo(.5,{fov:f0*.8});
/* when he's lying he goes for the cigar, and he takes his time with it */
if(lie){await tween(.4,t=>{const b=cg();p.aR=A0.map((v,k)=>lerp(v,b[k]??0,t))});A.n(1.5,.16,2600,700,'bandpass');for(let k=0;k<7;k++)A.n(.03,.16,5200,3000,'highpass',.15+k*.17+R(0,.06));await tween(.45,t=>{p.cig=t;p.aR=cg();p.hp=.02-.07*t});await tween(.95,()=>{p.cig=1;p.aR=cg()});const e=cg();await tween(.6,t=>{p.cig=1-t;p.hp=-.05*(1-t)+.02*t;p.aR=e.map((v,k)=>lerp(v,A0[k]??0,t))});p.cig=0;A.n(.7,.12,900,300);await wait(.2);p.aR=null}
else{const to=pick([1,2,3]);await wait(.35);await tween(.6,t=>{if(to===1)p.hy=.5*t;else if(to===2)p.hp=.02+.28*t;else p.hr=.2*t});await wait(.7);await tween(.6,t=>{if(to===1)p.hy=.5*(1-t);else if(to===2)p.hp=.02+.28*(1-t);else p.hr=.2*(1-t)})}
const g=await choose([['t','He\\'s telling the truth'],['sink','He\\'s lying']]),good=(g==='sink')===!!lie;/* turn it over */A.card();$('#h1').firstChild.style.transform='scaleX(0)';await wait(.14);$('#h1').innerHTML=`<div class="${good?'yes':'no'}">${ch(real)}</div>`;won[i]={c:real,good};if(good){ok++;A.t(420,.15,.15,'triangle',640)}else{bad++;A.buzz()}lay(i,cl,$('#h1').innerHTML);T(good?lie?'Well, look at you.':'Honest as the day.':lie?'You believed me. Folks do.':'That was the truth. It happens.');void camTo(.5,{fov:f0});await wait(1.9)}
T(ok>1?`${ok} right. That\\'s the game.`:`${bad} wrong. That\\'s the game.`);await wait(1.4);for(const q of['#h1','#h2','#t1','#t2'])$(q).innerHTML='';$('#t1').className=$('#t2').className='';el('#r1',0);el('#r2',0);return ok>1}
"""+s[j:]
r("</style>\n<div id=\"tbl\" hidden>",""".gho{background:none!important;border:2px dashed #efe6d255;box-shadow:none}.hand>div{height:100%;flex:none}.hand .yes .card{outline:3px solid var(--tallow)}.hand .no .card{outline:3px solid #a3211a;filter:brightness(.6)}.hand>.card,.hand .card{transition:transform .13s}#h2>div+div{margin-left:8px!important}
.pip{width:16px;height:16px;border-radius:50%;border:2px solid #efe6d288;display:inline-block}.pip.g{background:var(--tallow);border-color:var(--tallow)}.pip.b{background:#a3211a;border-color:#a3211a}.pip.n{border-color:var(--ink)}
</style>
<div id="tbl" hidden>""")
# ================= nobody says who it is. The lady at the desk tells you, and so does Mrs. Pell
r("await q('Keep your voice down.');S.quiet=0;S.rul=1;","await q('Keep your voice down.');await q('When you find out who a rougarou is, you don\\'t say it. Not to me. Not to the law. Not to that man upstairs.');await q('Not for a year and a day. It comes for whoever says it.');S.quiet=0;S.rul=1;")
r("await say(osc.name,'You heard what I told Beau. A year and a day. Please.');","await say(osc.name,'You can\\'t tell anybody what I was. Not for a year and a day. It\\'d get in you, too.');")
r("You saw it. So say it. What is he?","You saw it. So say it. What is he?")
r("const saved=S.ros===1;await say(rider.name,'You\\'ve got dirt on your knees.');","const saved=S.ros===1;await say(rider.name,'You\\'ve got dirt on your knees.');await say('','If I say it out loud, it comes for me.');")
r("'The judge is going to want an answer. What do I tell him?'","'The judge wants an answer, and I can\\'t say what Oscar is.'")
r("['The judge wants an answer about Oscar. Go upstairs and tell him something.']","['The judge wants an answer about Oscar. Go upstairs, but don\\'t say what he is.']")
r("['hez','The little man',","['rule','A year and a day',()=>S.rul||S.said.count>2||S.ros?['If I know who the rougarou is, I can\\'t tell anybody. Not the judge, and not the deputy. It comes for whoever says it.']:null],\n['hez','The little man',")
r("&&(k!=='end'||S.fin||!JR.some(q=>q[0]!=='end'&&","&&k!=='rule'&&(k!=='end'||S.fin||!JR.some(q=>q[0]!=='end'&&q[0]!=='rule'&&")
open(p,'w').write(s)
