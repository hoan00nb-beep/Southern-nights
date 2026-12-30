import re
p='/home/claude/game/index.html';s=open(p).read();D='/home/claude/test/'
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
# ---- nobody calls him the judge, till Mr. Sly lets it slip
r("who===rider.name?'???':who||'';","who===rider.name?(S.jud?'The Judge':'???'):who||'';")
r("ec:S.ec,sleight","ec:S.ec,jud:S.jud,sleight")
r("const PENT=","/* what your guy writes down for him. He never gets a name out of anybody but Mr. Sly */\nconst heU=()=>S.jud?'the Judge':'the man upstairs',heUC=()=>S.jud?'The Judge':'The man upstairs',judName=()=>{if(S.jud)return;S.jud=1;S.jo=S.jo.map(([a,b])=>[a,b.replace(/the man upstairs/g,'the Judge').replace(/The man upstairs/g,'The Judge')]);S.jt=null;S.jn2=1;$('#jbtn').classList.add('new');for(let i=0;i<5;i++)A.n(.07,.12,3800,2600,'highpass',.3+i*.12);save()};\nconst PENT=")
r("But the one name you don\\'t want to know is the judge\\'s. You know","But the one name you don\\'t want to know is his, upstairs. You know")
r("'The judge would know my name. Wouldn\\'t he?'","'The man upstairs would know my name. Wouldn\\'t he?'")
r(":'The judge is waiting on me.';",":'He\\'s waiting on me upstairs.';")
r("'The judge wants an answer, and I can\\'t say what Oscar is.'","'He wants an answer, and I can\\'t say what Oscar is.'")
r("S.bk?'The judge has the sheriff\\'s badge.'","S.bk?'The man upstairs has the sheriff\\'s badge.'")
r("ready()?'The judge is still waiting on me.'","ready()?'He\\'s still waiting on me upstairs.'")
r("['osc','The judge\\'s job'","['osc','The job'")
r("'The judge is upstairs at the hotel, waiting on me.'","heUC()+' is at the hotel, waiting on me.'")
r("'The judge wants to know what Oscar Laboux is.","heUC()+' wants to know what Oscar Laboux is.")
r("'The judge wants an answer about Oscar. Go upstairs,","heUC()+' wants an answer about Oscar. Go to his room,")
r("' There\\'s a locked room across from mine, and the judge sells keys.'","' There\\'s a locked room across from mine, and '+heU()+' sells keys.'")
r("'I bought the sheriff\\'s badge off the judge.'","'I bought the sheriff\\'s badge off '+heU()+'.'")
r("['The judge has Sheriff Dunn\\'s badge. Go upstairs and buy it off him.','The judge has the sheriff\\'s badge.']","[heUC()+' has Sheriff Dunn\\'s badge. Go buy it off him.','The man upstairs has the sheriff\\'s badge.']")
r("'The room across from mine is always locked. The judge sells things people left behind. Ask him what he\\'s got.'","'The room across from mine is always locked. '+heUC()+' sells things people left behind. Ask him what he\\'s got.'")
r("'I bought a brass key off the judge. Try it","'I bought a brass key off '+heU()+'. Try it")
r("'The judge burned Nobody at the gate.'","heUC()+' burned Nobody at the gate.'")
r("I can\\'t tell anybody. Not the judge, and not the deputy. It comes","I can\\'t tell anybody. Not '+heU()+', and not the deputy. It comes")
r("['end','The judge',","['end','Him',")
r("'Every light went out but the one upstairs at the hotel. The judge is waiting on me.'","'Every light went out but the one upstairs at the hotel. He\\'s waiting on me.'")
r("' I never found out the judge\\'s name, though.'","' I never found out his name, though.'")
r("'The judge is still waiting upstairs. When I\\'ve seen everybody I want to see, go tell him I\\'m done.','The judge is still waiting on me.'","heUC()+' is still waiting. When I\\'ve seen everybody I want to see, go tell him I\\'m done.','He\\'s still waiting on me upstairs.'")
r("'The judge wants to know who\\'s wearing another man\\'s skin.","heUC()+' wants to know who\\'s wearing another man\\'s skin.")
r("'The judge says somebody in town is wearing","heUC()+' says somebody in town is wearing")
r("['judge',()=>'The judge',","['judge',()=>S.jud?'The Judge':'???',")
r("rode out to meet the judge. Only","rode out to meet '+heU()+'. Only")
r("'What do I say to the judge?'","'What do I say to him upstairs?'")
r("'The judge sold it to me'","'The man upstairs sold it to me'")
r("cap('The judge has the sheriff\\'s badge.',0,5)","cap('The man upstairs has the sheriff\\'s badge.',0,5)")
r("'What\\'s the judge want with you?'","'What\\'s that man upstairs want with you?'")
r("'What about the judge?'","'Who\\'s the man upstairs?'")
i=s.index("JUMPS=[");j=s.index("\n];",i) if "\n];" in s[i:i+20000] else i+12000
seg=s[i:j];seg=re.sub(r"\bThe judge\b","The man upstairs",seg);seg=re.sub(r"\bthe judge\b","the man upstairs",seg);seg=seg.replace("The man upstairs is upstairs at the hotel","He\\'s waiting at the hotel").replace("Upstairs with the man upstairs","In his room");s=s[:i]+seg+s[j:]
r("The man upstairs says excuse me.","He says excuse me.")
r("'An empty chair, a deck of cards, and twenty dollars to my name.'","'I don\\'t have any money. There\\'s an empty chair at that card table.'")
r("judge|upstairs|send for me","judge|upstairs|waiting on me|send for me")
for k in re.findall(r"'(?:[^'\\\n]|\\.)*[Jj]udge(?:[^'\\\n]|\\.)*'",s):
    if len(k)<200 and 'judge talks' not in k: print('LEFT',k[:120])
# ---- the start: no money, and one thing to do about it
r("money:20,ec:","money:0,ec:")
r("wal:20,","wal:100,");r("wal:30,","wal:100,");r("wal:35,","wal:120,");r("wal:40,","wal:120,");r("wal:50,","wal:150,")
r(".02*max(0,(S.bet-m.bet)/5),.03,.8)","min(.06,.01*max(0,(S.bet-m.bet)/5)),.03,.8)")
r("else if(S.money<=0){S.owed+=10;S.money=10;A.cash();mkHud(m);talk(`You're broke. Ten dollars slides down the bar. Nobody looks up. That's $${S.owed} you owe him.`)}}","else if(S.money<=0){stake(m);await wait(.2)}}")
r("async function table(){","/* somebody wants you playing */\nconst stake=m=>{const f=!S.owed;S.owed+=50;S.money=50;A.cash();mkHud(m);talk(f?'Fifty dollars slides down the bar to you. Nobody looks up.':`You're broke. Another fifty slides down the bar. Nobody looks up. That's $${S.owed} you owe somebody.`)};\nasync function table(){")
r("mkHud(m);talk(m.hi,VOm(m))}else{mkHud(S.mark);talk('Back again? Deal.')}","mkHud(m);talk(m.hi,VOm(m));if(!S.money){await wait(2);stake(m)}}else{mkHud(S.mark);talk('Back again? Deal.');if(!S.money)stake(S.mark)}")
r("S.sat?'I\\'m still short of a hundred. My hands get steadier every time I cheat.':'There\\'s an empty chair at that table. A hundred dollars would get me a long way from here.'","S.sat?'I\\'m still short of a hundred.':'I don\\'t have any money. There\\'s an empty chair at that card table.'")
r("${S.ch2?'':' of $100'}<br>Sleight ${S.sleight}`","${S.ch2?'':' of $100'}<br>${S.ch2?`Sleight ${S.sleight}`:S.money>=100?'Talk to the man at the bar':'Win $100 at the card table'}`")
r("'I need a hundred dollars to get out of here. There\\'s an empty chair at the card table in the saloon.'","'Win a hundred dollars at the card table in the saloon. That\\'d get me out of here.'")
# ---- the cigar: a little glow and a little smoke
a=s.index("cigar:(p,t,hd,k)=>{");b=s.index("\nkerch:",a) if "\nkerch:" in s[a:a+3000] else s.index("kerch:",a)
s=s[:a]+"""cigar:(p,t,hd,k)=>{const c=p.cig||0,m=mul(hd,T(.034,-.078,.128),RY(.42),RX(PI/2-.12-.16*c));p.ck=max(c*.9,(p.ck||0)-dtNow*.32);draw(MS.tube,'white',mul(m,T(0,.065,0),Sc(.0165,.068,.0165)),k);const f=c*(calm?1:.9+.1*sin(tm*13));draw(MS.ball,'white',mul(m,T(0,.074,0),Sc(.0088)),[lerp(.34,.74,f),lerp(.32,.19,f),lerp(.31,.08,f)],.42*c);if(p.ck>.04)for(let i=0;i<7;i++){const u=(tm*.38+i/7)%1;draw(MS.ball,'white',mul(m,T(sin(i*3+tm)*.01*u,.085+.02*u,-.13*u),Sc((.0022+.0034*u)*min(1,p.ck*1.6)*(1-u*u))),[.56,.52,.47],.25)}},
"""+s[b:]
# ---- the dice
a=s.index("/* same game Tully plays");b=s.index("const HUM=[",a)
s=s[:a]+open(D+'ld.js').read()+s[b:]
i=s.index('<div id="tbl" hidden>');s=s[:i]+open(D+'ld.css').read()+s[i:]
r("$('#lab').innerHTML='';const st=()=>","$('#lab').innerHTML='';$('#talk').textContent='';const st=()=>")
r("['#jour','#keys','#pause'","['#rul','#jour','#keys','#pause'")
r("filter(i=>!$(i).hidden)","filter(i=>$(i)&&!$(i).hidden)")
r("const FATES={","const FATES={") 
r("Too bad they\\'re no good at cards.","Too bad they\\'re no good at dice.")
r("Beat him at cards for it.","Beat him at dice for it.")
r("bleed(0);Object.assign(rider,{J:null,hat:'parson'","{const e=$('#rul');if(e)e.remove();$('#tbl').classList.remove('dice');$('#tbl').style.transform='';$('#talk').className='';$('#lab').innerHTML=''}kell.cig=0;kell.gape=0;\nbleed(0);Object.assign(rider,{J:null,hat:'parson'")
r("""S.pot=1;save();await wait(.7);await q('Huh.');await q('I let you have that one.');""","""S.pot=1;save();await wait(.7);await q('Huh.');
/* you never slipped once, and it rattles him enough that he does */
if(win===2&&!S.jud){S.quiet=1;const s0=p.smile,h0=p.hp;await tween(.5,t=>{p.smile=s0*(1-t);p.cig=t});await wait(1);await tween(.5,t=>p.cig=1-t);p.cig=0;await q('Even the Judge can\\'t read me like that.');judName();/* and he looks at the ceiling */await tween(.9,t=>{p.hp=lerp(h0,-.42,t);p.stare=0});A.s('settle',.35,.9);await wait(1.7);await tween(.7,t=>p.hp=lerp(-.42,h0,t));p.stare=1;S.quiet=0}else await q('I let you have that one.');""")
r("t=[...arm8(X)];w=15;","t=[...arm8(X)];w=p.snp||15;")
# his cup, on the desk
r("if(kell.hold==='shot'){const O=shotAt()","if(S.ld)draw(DCUP,'leath',mul(T(.2,.91,-10.02),Sc(1)),ONE);if(kell.hold==='shot'){const O=shotAt()")
r("const SHG=mk(","const DCUP=mk(g=>g.lathe([[.062,0],[.066,.012],[.05,.125],[.001,.128]],9,[.5,.28,.15]));\nconst SHG=mk(")
open(p,'w').write(s)
s=open(p).read()
r("await say(rider.name,pick(['Hrm.','Mmh.','Hnh.']));if(S.grunt===1)await say('','He doesn\\'t turn around.');","if(S.grunt===1)await say(rider.name,'If God meant to interfere with man\\'s sin, he would have done so by now.');else await say(rider.name,pick(['Hrm.','Mmh.','Hnh.']));")
open(p,'w').write(s)
s=open(p).read()
r("else await say(rider.name,pick(['Hrm.'","else if(S.grunt===2)await say(rider.name,'Every man a secret, and every secret a weakness, and every weakness a foothold.');else await say(rider.name,pick(['Hrm.'")
open(p,'w').write(s)
