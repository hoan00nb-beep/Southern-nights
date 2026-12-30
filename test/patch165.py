# v1.18 (Noah, 29 Dec evening, voice): the doctor answers on the first visit; Nobody stays in the cabin; the note says
# "That visage has my face."; his rewritten deputy, Nobody and Mr. Sly lines from the list (word for word, spelling fixed).
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- A. the doctor: whatever you came for, you can ask on the first visit
rep("S.doc=1;await say(p.name,'Do me a kindness? Tell the fella in the corner of the saloon I need another case of the clear stuff. For the wounds.');save()}",
    "S.doc=1;if(!DOC1||!S.cutr)await say(p.name,'Do me a kindness? Tell the fella in the corner of the saloon I need another case of the clear stuff. For the wounds.');save()}")
rep("if(S.hp===1&&!S.pot&&!S.hd&&!first&&await say(p.name,'What can I do for you?',['Could you give a man a new face?','Something else'])===0)",
    "if(S.hp===1&&!S.pot&&!S.hd&&(DOC1||!first)&&await say(p.name,'What can I do for you?',['Could you give a man a new face?','Something else'])===0)")
rep("if(!first&&S.cutr&&!S.hyde&&S.el<3&&await elixir(p))return;","if((DOC1||!first)&&S.cutr&&!S.hyde&&S.el<3&&await elixir(p))return;")
rep("let LAMPW=1,SLYB=1,CABN=1,SIRQ=1;","let LAMPW=1,SLYB=1,CABN=1,SIRQ=1,DOC1=1;")
# ---- B. Nobody stays out at the cabin once you've found him there
rep("atCab=()=>S.nm!==1&&!S.sv&&!S.conf&&(S.cab>0||canGive()),","atCab=()=>S.nm!==1&&!S.sv&&!S.conf&&(S.cab>0||CABN&&S.tl>1||canGive()),")
rep("if(to==='town'&&S.cab)S.nb=1;","if(to==='town'&&(S.cab||CABN&&S.tl>1))S.nb=1;")
rep("if(S.sv)ownFace(S.sv);if(S.cab)S.nb=1;","if(S.sv)ownFace(S.sv);if(S.cab||CABN&&S.tl>1)S.nb=1;")
rep("setNob();if(S.nb&&S.cab&&!canGive()&&t===''&&S.hz!==1)t=","setNob();if(S.nb&&(S.cab||S.tl>1)&&!canGive()&&t===''&&S.hz!==1)t=")
rep("go('cab',0,2.1,PI,S.rip===1?'He\\'s gone.':S.cab?'':'Somebody\\'s breathing in there.')","go('cab',0,2.1,PI,S.rip===1?'He\\'s gone.':S.cab||CABN&&S.tl>1?'':'Somebody\\'s breathing in there.')")
# the scene itself, in Noah's words
rep("if(!two){await say(n.name,'Just a little more. You have to stay with me.');await wait(.4)}else await wait(.9);",
    "if(!two){await say(n.name,CABN?'Oh shut up you\\'re fine. Wake up!':'Just a little more. You have to stay with me.');await wait(.4)}else await wait(.9);")
a="""if(!two&&CABN){void jit(1.2);await say(n.name,'What are you doing here?',['What are you doing?','I saw the light']);await wait(.3);J1=0;n.aR=n.aL=null;n.hr=0;"""
rep(a,"""if(!two&&CABN){void jit(1.2);await say(n.name,'Did you follow me?? Why are you here?',['I saw the light on']);await wait(.3);J1=0;n.aR=n.aL=null;n.hr=0;""")
a="""await say(n.name,'This isn\\'t my house.');await tween(.5,t=>n.hy=clamp(angd(n.yaw,atan2(real.x-n.x,real.z-n.z)),-1.2,1.2)*t);await say(n.name,'It\\'s his. This guy\\'s no good. He\\'s not worth saving.');{const h=n.hy;await tween(.5,t=>n.hy=h*(1-t))}await say(n.name,'I\\'m looking for an alternative.');
S.tl=2;S.tail=null;save();
if(await say(n.name,'Will you help me?',['Yes','No'])!==0){await ripOff(n);return}
await tween(.5,t=>n.hp=.1+.12*t);await say(n.name,'I need something to replace them. The faces. They don\\'t last long, and then I have to go find another one.');await tween(.4,t=>n.hp=.22*(1-t));await say(n.name,'I don\\'t want to do that anymore.');await say(n.name,'Maybe ask the doctor.');S.hp=1;S.debt=0;save();
A.drone(.05,1);camTo(.7,{x:-1.0,z:1.5,fov:56,sy:0});await walkP(n,[[.45,1.5],[.05,2.6]],1.5,track(n,.14));A.door('door3');n.hide=1;S.nc=0;goHome(n);n.hide=0;if(n.f===FC.nobD){n.f=FC.nob;n.drp=0}save();tween(1.2,t=>{real.hp=lerp(-.12,.2,t);real.lean=lerp(.12,.25,t)});await wait(.7);S.quiet=0;Object.assign(pl,{x:0,z:1.6,yaw:PI-.35,pitch:0});await back(.7);cut(0);cap('Who is that on the cot?',0,5);return}"""
b="""const toR=()=>clamp(angd(n.yaw,atan2(real.x-n.x,real.z-n.z)),-1.2,1.2);await say(n.name,'Look this cabin belongs to a real nasty guy you have to believe me. Hell, you should be thanking me.');await tween(.5,t=>n.hy=toR()*t);await say(n.name,'He\\'s not worth saving.');{const h=n.hy;await tween(.5,t=>n.hy=h*(1-t))}
n.scr=1;await tween(.9,t=>n.hp=.1+.12*t);n.scr=0;await say(n.name,'I\\'m cursed\\u2026 without new skin I\\'ll die.');await tween(.6,t=>{n.hy=toR()*t;n.hp=.22*(1-t)});await wait(.4);await say(n.name,'Maybe I should\\u2026');await wait(.5);{const h=n.hy;await tween(.5,t=>n.hy=h*(1-t))}await say(n.name,'I\\'m looking for an alternative.');
S.tl=2;S.tail=null;save();
if(await say(n.name,'Will you help me?',['Yes','No'])!==0){await ripOff(n);return}
await tween(.5,t=>n.hp=.12*t);await say(n.name,'I hear there\\'s an elixir that can give a man a new face.');await tween(.4,t=>n.hp=.12*(1-t));await say(n.name,'Maybe ask the doctor.');S.hp=1;S.debt=0;save();
/* he doesn't go anywhere. He sits back down with him */
A.drone(.05,1);camTo(.7,{x:-1.0,z:1.5,fov:56,sy:0});await walkP(n,[[1.0,-.6]],1.1,track(n,.14));await cabSit(n);S.nb=1;S.nd=0;save();tween(1.2,t=>{real.hp=lerp(-.12,.2,t);real.lean=lerp(.12,.25,t)});await wait(.7);S.quiet=0;Object.assign(pl,{x:0,z:1.6,yaw:PI-.35,pitch:0});await back(.7);cut(0);cap('Who is that on the cot?',0,5);return}"""
rep(a,b)
# the man on the cot writes it with Nobody in the room. Nobody gets up and can't watch
rep("async function theReal(){cut(1);const m=real;m.stare=1;",
    "async function theReal(){cut(1);const m=real,me=run,nb=S.nc&&!MP[4].hide&&!S.rip?MP[4]:null;if(nb){S.nd=1;await cabUp(nb);await walkP(nb,[[.5,.5]],1.1);nb.stare=0;const y=nb.yaw;await tween(.6,t=>{nb.yaw=y+angd(y,-PI/2)*t;nb.hp=.32*t})}m.stare=1;")
rep("S.show=0;m.aR=null;S.cab=1;if(S.sct===1)S.sct=2;save();await back(.6);A.drone(.06);cut(0);cap('Nobody\\'s been keeping him alive.',0,6)}",
    "S.show=0;m.aR=null;S.cab=1;if(S.sct===1)S.sct=2;save();if(nb&&run===me){await walkP(nb,[[1.0,-.6]],1.1);await cabSit(nb);S.nd=0}await back(.6);A.drone(.06);cut(0);cap('Nobody\\'s been keeping him alive.',0,6)}")
rep("f:()=>canFeed()?feedReal():S.nc?note('He won\\'t write anything with Nobody sitting there.'):S.cab?note(",
    "f:()=>canFeed()?feedReal():S.nc&&(S.cab||!CABN)?note('He won\\'t write anything with Nobody sitting there.'):S.cab?note(")
# ---- C. the note
rep("x.font='bold 16px Hand,Georgia,serif';[['That\\'s my face',12,24,-.03],['he\\'s got on.',14,41,.02],['It lasts as',12,65,.03],['long as I do.',14,82,-.04],['So he brings',10,106,.03],['me water.',16,123,-.02],['He\\'s a visage.',11,149,.02]]",
    "x.font='bold 19px Hand,Georgia,serif';[['That visage',11,58,-.04],['has my face.',10,104,.03]]")
# ---- D. the deputy, in Noah's words
rep("o:['I found it','The man upstairs sold it to me','The sheriff did']","o:['I found it','The man across the hall sold it to me','The sheriff did']")
rep("o:['I sold Bibles','A little of everything','I cheat at cards']","o:['Preacher','Carpenter','I cheat at cards']")
rep("s:['I was supposed to ride out with Sheriff Dunn, to meet that man upstairs.','He went by himself. His horse came back without him.','Then that man came walking into town all alone.']",
    "s:['I was supposed to ride out with Sheriff Dunn, to meet that man across the hall.','I let him go by himself. His horse came back without him.','Then that man came walking into town right after you.']")
rep("o:['You did the right thing','You were scared','You could still go']","o:['You did the right thing','You were scared','You had no choice']")
rep("d.r?'And you just come out and say it. What\\'ll you say about me?':'That\\'s a lie. Get out.'","d.r?'And you told me? Are you dumb or just plain stupid? Out!':'You\\'re good at cards, not at lying. Out!'")
rep("await q('I can see the south gate from up here, between the boards.');await q('That fella at the bar who calls himself Nobody, he walks out through it every night. He comes back before sunup, muddy to the knees.');await q('Somebody ought to follow him. I can\\'t make myself do it.')",
    "await q('I can see the south gate from my window.');await q('That nameless fella at the bar walks out into the woods every night. He comes back before sunup, mud up to the knees.');await q('Maybe you could follow him. I can\\'t make myself do it.')")
rep("if(S.tl){await q('Well? Where\\'s he go?',[S.tl>1?'There\\'s a cabin, out in the trees':'South. I lost him']);await q(S.tl>1?'Somebody\\'s out there with him, then. Go find out who.':'Then get back out there. Don\\'t lose him this time.');return'go'}",
    "if(S.tl>1){await q('Well? Where\\'s he go?',['South. There\\'s a cabin, out in the trees']);await q('Somebody\\'s out there with him, then. Go find out who.');return'go'}")
rep("if(S.sct){await q('The graveyard, right by the gate.","if(S.sct||S.tl){await q('The graveyard, right by the gate.")
rep("await q('Sheriff Dunn had a badge on him. It never came back with the horse.');","await q('Sheriff Dunn rode out alone. His horse rode in without him.');")
rep("await q('That man upstairs has it. I saw it in his hand.');await q('He sells things. Go buy it off him.');","await q('That man upstairs has his badge. I saw it in his room.');await q('He might sell it to you. Try buying it off him.');")
rep("await q(S.sct===3?'The sheriff ran a medicine man out of town with that badge. That fella would\\'ve known what a visage is.':'The sheriff ran a medicine man out of town with that badge. Fella had a bottle for everything.');await q('I never did believe he left.');",
    "await q(S.sct===3?'Might want that badge if you plan on talking to Sly. He might know more about this visage.':'Might want that badge if you plan on talking to Sly.');await q('But don\\'t trust him...');")
rep("await q('Has he still got it up there?',['I haven\\'t asked him yet']);","await q('Did he sell you the badge?',['I haven\\'t asked him yet']);")
rep("'Listen to me. That\\'s too dangerous. You leave Mr. Sly alone, you hear? Don\\'t you go down there.'","'Listen to me. He\\'s too dangerous. You leave Mr. Sly alone, you hear? Don\\'t you go down there alone.'")
# ---- E. Nobody's other lines
rep("n.stare=1;await say(n.name,'You followed me.');\nawait skinOff(n,2.2,","n.stare=1;await say(n.name,'What do you want?? Get back!!');\nawait skinOff(n,2.2,")
rep("cam.fov=lerp(f0,F(34),t);track(n,.2)()});await say(VIS,'You better run.');","cam.fov=lerp(f0,F(34),t);track(n,.2)()});await say(VIS,'Try and run!');")
rep("cam.fov=lerp(c0.fov,34,t);track(n,.2)()});await say(VIS,'You better run.');","cam.fov=lerp(c0.fov,34,t);track(n,.2)()});await say(VIS,'You can\\'t run!');")
rep("'You had it. You had it, and you gave it to him.'","'You had it! You had it! and you gave it to him!'")
# ---- F. Mr. Sly
rep("await say(p.name,'Well now. Company.');","await say(p.name,'Come in. Come in.');")
rep("await wait(1.1);await say(p.name,'Welcome to Mercy.');await wait(.9);S.cutr=1;","await wait(1.1);await say(p.name,'I hope I\\'m not the first to welcome you to Mercy.');await wait(.9);S.cutr=1;")
rep("await q('You can ask. I don\\'t know you, and I don\\'t owe you.');","await q('You can ask. But I don\\'t owe you an answer.');")
rep("await q('He ran me out of town with that.');","await q('A braver man than you wore that.');")
rep("pick(['Back so soon?','Go on, ask me something.','I\\'ve got nothing but time.'])","pick(['Back so soon?','What do you want?','Yea\\u2026 I\\'ve got nothing but time\\u2026'])")
rep("await q('A visage? That\\'s about the most pointless thing there is.');await q('It hasn\\'t got a face, so it steals one. Then it has to keep the poor fella alive, because when he goes, the face goes. What kind of a life is that?');",
    "await q('A visage?');await q('A pointless creature.');await q('It hasn\\'t got a face, so it steals one. Then it has to keep the victim alive, because when he dies, the face rots. Vermin.');")
# ---- G. your own thought at the bar
rep("'A hundred dollars, and now the man at the bar won\\'t stop looking at me.'","'The man at the bar is looking at me\\u2026'")
open(p,'w').write(s);print('p165 ok',len(s))
