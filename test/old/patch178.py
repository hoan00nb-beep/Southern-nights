# TONIGHT batch A (words and small story fixes). Items 1, 2, 3, 4, 10, 12, 15, 27, 28 of /home/claude/refs/TONIGHT.md
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- 3 + 4: "the man upstairs" only when you are downstairs at the hotel. The deputy says "the man across the hall" ----
rep("const heU=()=>S.jud?'the Judge':'the man upstairs',",
    "/* in a thought, where you are standing decides what you call him. He is only \"upstairs\" from the hotel lobby */\nconst hM=()=>S.jud?'the Judge':/^(hall|room|my|dep)$/.test(scn)?'the man across the hall':scn==='lob'?'the man upstairs':'the man at the hotel',hMC=()=>{const t=hM();return t[0].toUpperCase()+t.slice(1)};\nconst heU=()=>S.jud?'the Judge':'the man upstairs',")
rep("cap('The man upstairs carries a lantern.',0,5)","cap(hMC()+' carries a lantern.',0,5)")
rep("scn==='hall'||scn==='room'?'The man upstairs would know my name. Wouldn\\'t he?'","scn==='hall'||scn==='room'?(scn==='room'?'He':hMC())+' would know my name. Wouldn\\'t he?'")
rep("S.bk?'The man upstairs has the sheriff\\'s badge.':'The deputy\\'s still shut up in that room.'","S.bk?hMC()+' has the sheriff\\'s badge.':'The deputy\\'s still shut up in that room.'")
rep("Go buy it off him.','The man upstairs has the sheriff\\'s badge.'];","Go buy it off him.',hMC()+' has the sheriff\\'s badge.'];")
rep("He wants $50 for it.','The man upstairs has the key to that room.'];","He wants $50 for it.',hMC()+' has the key to that room.'];")
rep("await q('That man upstairs has his badge. I saw it in his room.');","await q('That man across the hall has his badge. I saw it in his room.');")
rep("cap('The man upstairs has the sheriff\\'s badge.',0,5)}","cap(hMC()+' has the sheriff\\'s badge.',0,5)}")
rep("await q('What\\'s that man upstairs want with you?');","await q('What\\'s that man at the hotel want with you?');")
rep("tell:'I tell him what Tully read in the face of the man upstairs.'","tell:'I tell him what Tully read in the face of the man at the hotel.'")
rep("L.push(['Who\\'s the man upstairs?','jud'])","L.push(['Who\\'s the man at the hotel?','jud'])")
rep("['I won\\'t tell','What do I say to him upstairs?']","['I won\\'t tell','What do I say to him at the hotel?']")
# ---- 10: the journal names the doctor (and anything else still open) before it ever sends you back to him ----
rep("if(!m)m=Q('end');\nB.append(E('h3','Main quest'),E('p',m||'Nothing left but to go and see him.','do'),E('h3','Side quest'),E('p','Talk to the people in town.','do'))}",
    "/* he only gets the page when nothing else is open */if(!m)m=Q('doc')||Q('hez')||Q('jack');if(!m)m=Q('end');\nconst also=['doc','dep','vis','hez','jack'].map(Q).filter((t,i,a)=>t&&t!==m&&a.indexOf(t)===i);B.append(E('h3','Main quest'),E('p',m||'Nothing left but to go and see him.','do'));if(also.length){B.append(E('h3','Also'));for(const t of also)B.append(E('p',t,'do'))}B.append(E('h3','Side quest'),E('p','Talk to the people in town.','do'))}")
rep("ready()?'He\\'s still waiting on me upstairs.':'Nobody\\'s asking for me right now. That feels worse.',up=","ready()?docOpen()||'He\\'s still waiting on me upstairs.':'Nobody\\'s asking for me right now. That feels worse.',up=")
rep("const PENT='Those pennies held him at my door all night.","/* whatever the doctor and Mr. Sly still have open */const docOpen=()=>{const j=JR.find(q=>q[0]==='doc'),v=j&&j[2]();return v&&!v.d?v[1]||v[0]:''};\nconst PENT='Those pennies held him at my door all night.")
# ---- 1: Nobody is asking for help, not sizing you up ----
rep("await say(n.name,'I\\'m looking for an alternative.');\nS.tl=2;","await say(n.name,'I\\'m looking for an alternative.');await say(n.name,'Easy. I\\'m not after yours.');await say(n.name,'I\\'m sick of taking them. I want a face nobody has to die for.');\nS.tl=2;")
# ---- 2: you didn't help Nobody (he burned at the gate): no bottle scene with the bandaged man. He just dies ----
rep("const canFeed=()=>S.pot===1&&S.cab&&!S.sv;","const canFeed=()=>S.pot===1&&S.cab&&!S.sv&&!S.conf,/* nobody came back to feed him */realDead=()=>S.conf&&!S.rip&&!S.clo;")
rep("if(scn==='cab'){person(real);if(real.f===FC.rip&&!real.hide)jackGlow(real);","if(scn==='cab'){if(realDead()&&!real.dead){S.bmd=1;Object.assign(real,{J:null,hide:0,pose:'sit',x:2.05,z:-1.15,y:.02,yaw:-PI/2,wrapK:1,noeyes:1,hp:.72,lean:.5,hr:.3,hy:.35,stare:0,look:null,aR:[.02,.12,.3],aL:[.02,.1,.25],dead:1})}person(real);if(real.f===FC.rip&&!real.hide)jackGlow(real);")
rep("Object.assign(real,{...REAL0,J:null,wrapK:1,tin:0,aR:null,aL:null,lean:.25,hp:.2,hr:0,hy:0});","Object.assign(real,{...REAL0,J:null,wrapK:1,tin:0,aR:null,aL:null,lean:.25,hp:.2,hr:0,hy:0,dead:0});")
rep("l:()=>canFeed()?'Offer him the bottle':S.cab?'Check on him':'Go to him',f:()=>canFeed()?feedReal():","l:()=>realDead()?'Look at him':canFeed()?'Offer him the bottle':S.cab?'Check on him':'Go to him',f:()=>realDead()?note('He\\'s dead. Nobody was the only one who fed him.'):canFeed()?feedReal():")
rep(",cab:()=>S.cab?S.nc&&(S.debt||S.rump===2)?",",cab:()=>realDead()?'':S.cab?S.nc&&(S.debt||S.rump===2)?")
rep(":S.cab&&S.pot===1&&!S.sv?['The bandaged man in the cabin hasn\\'t got a face, and this bottle would give him one.",":S.cab&&S.pot===1&&!S.sv&&!S.conf?['The bandaged man in the cabin hasn\\'t got a face, and this bottle would give him one.")
a=s.index(":S.cab&&S.conf&&S.pot!==2?['The bandaged man\\'s still in the cabin, and he hasn\\'t got a face.'");b=s.index(":null],\n['end','Him'",a)
s=s[:a]+":S.bmd&&realDead()?{d:'The bandaged man died out at the cabin. Nobody was the only one who fed him.'}"+s[b:]
# ---- 12: the ghoul moves when the match dies. Say so after the first one (his words) ----
rep("if(MO.lit<=0){A.n(.22,.1,2600,500,'bandpass');/* he waits for it to go out, and then he takes one step */","if(MO.lit<=0){A.n(.22,.1,2600,500,'bandpass');if(MO.n===1&&!MO.s1){MO.s1=1;const r0=run;tween(1.3,()=>0).then(()=>{if(run===r0&&scn==='mor'&&mode==='play'&&!MO.dead)cap('I think he\\'s moving. I think he\\'s moving after the light goes out.',0,5)})}/* he waits for it to go out, and then he takes one step */")
# ---- 15: the cat does not sit at the doctor's gate until the elixir is delivered ----
rep("const catG=()=>S.cat&&!S.pk&&!S.fin,","const catG=()=>S.cat&&S.el===3&&!S.pk&&!S.fin,")
# ---- 27: once he has his name back, he is Emmett ----
rep("const heU=()=>S.jud?'the Judge':'the man upstairs',","/* Nobody, until he has his own name back */const nN=()=>S.sv>1?'Emmett':'Nobody';\nconst heU=()=>S.jud?'the Judge':'the man upstairs',")
rep("if(S.sv)return{d:'Nobody has his own face now, and it won\\'t come off. He wears gloves.'};","if(S.sv)return{d:nN()+' has his own face now, and it won\\'t come off. He wears gloves.'};")
rep("trueEnd()?['Oscar\\'s all right, Nobody has a face, and Mr. Sly\\'s dead. I could go upstairs and quit.'","trueEnd()?['Oscar\\'s all right, '+nN()+' has a face, and Mr. Sly\\'s dead. I could go upstairs and quit.'")
rep("[33,'Only Nobody shows up'],[38,'Only Nobody shows up, and you bought the lantern']","[33,'Only Emmett shows up'],[38,'Only Emmett shows up, and you bought the lantern']")
rep("['Tell him you quit','You saved Oscar and Nobody, and Mr. Sly is dead.","['Tell him you quit','You saved Oscar and Emmett, and Mr. Sly is dead.")
rep("['Quit, but Oscar\\'s dead','You saved Nobody. He comes by himself.'","['Quit, but Oscar\\'s dead','You saved Emmett. He comes by himself.'")
rep("['The lantern (a secret)','Nobody\\'s all done and you haven\\'t been","['The lantern (a secret)','Emmett\\'s all done and you haven\\'t been")
rep("['lone',3,'He Tried','Nobody tried to save you.',","['lone',3,'He Tried','Emmett tried to save you.',")
# ---- 28: Oscar at the gate, answering "And to what do I owe the pleasure?" ----
rep("await O('I\\'m Oscar Laboux.');","await O('You wanted to know what I was.');")
# the flag for "I've seen him dead" gets its own name (S.rd was already the receptionist's), and it is kept in the save
rep("rul:0,rd:0,bj:0,","rul:0,rd:0,bmd:0,bj:0,")
rep("rul:S.rul,rd:S.rd,bj:S.bj,","rul:S.rul,rd:S.rd,bmd:S.bmd,bj:S.bj,")
open(p,'w').write(s);print('p178 ok',len(s))
