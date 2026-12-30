# v1.24 (Noah, 30 Dec 08:05-08:09 voice): the wait outside the cabin.
#   "when you're following Emmett and he goes into the cabin ... you try to go in, it should say I should wait till he comes
#    back out. And then if you try to go back to town, it should say I shouldn't wander too far. So it makes you almost go
#    into the woods and into the swamp."
#   "And then if you go into the woods, it'll play the cutscene. And then if you try to go back to the cabin, it'll be like
#    he's still in there. If you try to go back to the gate, it'll be like I shouldn't wander too far. So now you have to go
#    to the swamp if you just enter the swamp and then come back, a cutscene will play where nobody is seemingly leaving,
#    and then ... you go into the cabin and meet. ... You meet the bandaged man, and then the game gives you time to look
#    around, and the game tells you to look around. You can find the closed can under his bed ... and you can open it up
#    finally. And then after you've opened it up, you get a little bit to look at it, and then nobody comes back in because
#    he forgot something or something. And then he catches you, and then he confronts you ..."
#   The tin's camera zoom goes ("Yes."): the tin is shut until you open it yourself.
#
# S.wq: 1 he's inside and you're waiting, 2 he's gone, 3 the tin is open and he's on his way back. 0/undefined otherwise.
# S.wqs: you've been into the swamp while waiting.
# Everything is behind WAITQ so the old recordings (which walk straight in on him) still replay: tests turn it off.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)

# ---- the switch, and the tin's zoom goes
rep("const tinDue=()=>TINZ&&","let WAITQ=1;const waitQ=()=>WAITQ&&S.wq>0&&S.tl===1&&S.nm!==1;const tinDue=()=>!WAITQ&&TINZ&&")
# ---- it's saved (only when it's set, so an old save reads the same as before)
rep("tz:S.tz,rip:S.rip","tz:S.tz,...(S.wq?{wq:S.wq,wqs:S.wqs}:{}),rip:S.rip")
# ---- he goes inside: now you wait
rep("if(q.z>OZ-1.7){q.done=1;n.hide=1;A.s('door3',clamp(1-d/40,.2,.8));n.aR=null;n.hy=0;if(d<30)cap('He went inside.',0,4)}}",
    "if(q.z>OZ-1.7){q.done=1;n.hide=1;A.s('door3',clamp(1-d/40,.2,.8));n.aR=null;n.hy=0;if(d<30)cap('He went inside.',0,4);if(WAITQ&&!S.wq){S.wq=1;S.wqs=0;save()}}}")
# ---- coming back out to the road while you wait: he isn't on it
rep("if(to==='out'&&S.tl===1&&!S.cab&&S.nm!==1)startTail(z);else S.tail=null;",
    "if(to==='out'&&S.tl===1&&!S.cab&&S.nm!==1&&!(WAITQ&&S.wq))startTail(z);else S.tail=null;")
# ---- and when you get in there, he isn't in it
rep("if(S.tl===1&&!S.cab||canGive()||atCab()&&S.nb){setNob();",
    "if(S.tl===1&&!S.cab&&!(WAITQ&&S.wq)||canGive()||atCab()&&S.nb){setNob();")
# ---- the gate
rep("function outTick(dt){if(S.chase){chase(dt);return}if(pl.z<-.9){go('town',0,13.2,PI);return}",
    "function outTick(dt){if(S.chase){chase(dt);return}if(pl.z<-.9){if(waitQ()){pl.z=cam.z=-.5;note('I shouldn\\'t wander too far.');return}go('town',0,13.2,PI);return}")
# ---- the swamp counts once you're in it; and once you've seen the woods and the swamp, coming back to the road brings him out
rep("if(S.cab&&!S.o4&&pl.z<31&&pl.z>8){S.o4=1;snap()}}\nfunction townTick",
    "if(S.cab&&!S.o4&&pl.z<31&&pl.z>8){S.o4=1;snap()}\n"
    "if(waitQ()&&S.wq===1){if(!S.wqs&&pl.x<-9.5){S.wqs=1;save()}if(S.wqs&&(S.fs||S.fam===15)&&abs(pl.x-path(pl.z))<3.2){void nobLeaves();return}}}\nfunction townTick")
# ---- "the light's the other way" would send you back out of the swamp
rep("if(!S.o5&&S.nm!==1&&pl.x<-4.4&&abs(pl.z-swT(pl.x))<2){S.o5=1;",
    "if(!S.o5&&S.nm!==1&&!waitQ()&&pl.x<-4.4&&abs(pl.z-swT(pl.x))<2){S.o5=1;")
# ---- the cabin door
rep("f:()=>S.tl===1&&!S.cab||canGive()?nobCab():S.hz===1&&atCab()&&S.nb?nobName():go('cab',0,2.1,PI,",
    "f:()=>waitQ()&&!S.cab?(S.wq===1?waitDoor():inAlone()):S.tl===1&&!S.cab||canGive()?nobCab():S.hz===1&&atCab()&&S.nb?nobName():go('cab',0,2.1,PI,")
# ---- under the cot, and the way out
rep("l:()=>'Look under the cot',f:()=>S.rip?note(S.tb?'The tin\\'s gone too.':'There\\'s a clean square in the dust. Something used to sit there.'):tinLook()}",
    "l:()=>'Look under the cot',f:()=>S.rip?note(S.tb?'The tin\\'s gone too.':'There\\'s a clean square in the dust. Something used to sit there.'):tinOpen()}")
rep("{x:0,z:2.9,r:1.5,l:()=>'Leave',f:()=>go('out',0,OZ-1.5,PI,S.cab?'Back through the trees.':'')}",
    "{x:0,z:2.9,r:1.5,l:()=>'Leave',f:()=>waitQ()&&S.wq>=2?(S.wq===3?nobCab(1):note('I should look around before he gets back.')):go('out',0,OZ-1.5,PI,S.cab?'Back through the trees.':'')}")
# ---- he gives you a few seconds with it
rep("else if(scn==='sal')salTick(dt);else if(scn==='lob'&&pl.x>4.1&&pl.z<-4.25)go('hall',0,2.1,PI);",
    "else if(scn==='sal')salTick(dt);else if(scn==='cab')cabTick(dt);else if(scn==='lob'&&pl.x>4.1&&pl.z<-4.25)go('hall',0,2.1,PI);")
# ---- the tin is shut until you open it. Its lid lies beside it afterwards, as it always did
rep("draw(TRAY,'white',m,ONE,.04);draw(WATM,'white',mul(m,T(-.17,-.02,-.06),RY(.5)),ONE,.14);",
    "draw(TRAY,'white',m,ONE,.04);if(WAITQ&&!S.tb&&!S.tlo){draw(MS.cube,'white',mul(m,T(0,.004,0),Sc(.612,.026,.412)),[.4,.37,.32]);draw(MS.cube,'white',mul(m,T(0,.02,0),Sc(.5,.008,.3)),[.33,.3,.26])}else{draw(WATM,'white',mul(m,T(-.17,-.02,-.06),RY(.5)),ONE,.14);")
rep("draw(MS.cube,'white',mul(T(2.02,.004,.02),RY(-.5),Sc(.415,.018,.285)),[.4,.37,.32])}}if(scn==='dep')",
    "draw(MS.cube,'white',mul(T(2.02,.004,.02),RY(-.5),Sc(.415,.018,.285)),[.4,.37,.32])}}}if(scn==='dep')")
# ---- what's on your mind
rep("out:()=>S.tail&&!S.tail.done?'Not too close.':",
    "out:()=>waitQ()?S.wq>=2?'He\\'s gone. Now\\'s my chance.':S.fs||S.fam===15?'He\\'s still in there.':'I should wait till he comes back out.':S.tail&&!S.tail.done?'Not too close.':")
rep("cab:()=>realDead()?'':S.cab?","cab:()=>waitQ()&&S.wq===2?'I should look around before he gets back.':realDead()?'':S.cab?")

# ---- the scene itself: he can walk in on you now, instead of you on him
rep("async function nobCab(){const two=canGive(),me=run,n=MP[4];await go('cab',0,2.1,PI);if(run!==me)return;cut(1);S.quiet=1;",
    "/* ============ waiting on him ============ */\n"
    "/* the door, while he's in there */\n"
    "async function waitDoor(){cut(1);$('#g').classList.remove('cut');if(!S.wd1){S.wd1=1;A.n(.3,.1,620,240,'bandpass');await say('','\"Oh shut up you\\'re fine. Wake up!\"')}await say('',S.fs||S.fam===15?'He\\'s still in there.':'I should wait till he comes back out.');cut(0)}\n"
    "/* he comes out. You were never there */\n"
    "async function nobLeaves(){const me=run,n=MP[4];S.wq=2;save();cut(1);S.quiet=1;SING.stop(.6);A.drone(.14,1.2);await fade(1,.7);if(run!==me)return;\n"
    "/* the cabin door, from back in the trees */\n"
    "goHome(n);Object.assign(n,{hide:0,x:0,z:OZ-.8,y:0,yaw:PI,pose:'stand',walk:0,lean:.07,hp:.14,hy:0,hr:0,stare:0,aR:null,aL:null,scr:0});const c={x:3.3,y:1.2,z:OZ-8.6};Object.assign(cam,{...c,...aim(c,[0,1.35,OZ-.8]),fov:34,roll:0,sx:0,sy:0});A.door('door3');await fade(0,.9);await wait(.8);\n"
    "/* up the road, and down it */\n"
    "const look=track(n,.1);await tween(1.1,t=>{n.hy=1.25*t;look()});await wait(.5);A.s('beat',.8);await tween(1.5,t=>{n.hy=lerp(1.25,-1.25,t);look()});await wait(.6);await tween(.7,t=>{n.hy=-1.25*(1-t);look()});n.scr=1;await tween(1.5,()=>look());n.scr=0;\n"
    "await walkP(n,[[path(OZ-5),OZ-5],[path(OZ-10.5),OZ-10.5]],1.75,look);await fade(1,.6);if(run!==me)return;\n"
    "/* and right past where you're standing */\n"
    "const e={x:pl.x,y:1.5,z:pl.z},z0=min(OZ-2,pl.z+7.5);Object.assign(n,{x:path(z0),z:z0,yaw:PI,hy:0,hp:.14});Object.assign(cam,{...e,...aim(e,[n.x,1.4,n.z]),fov:48});const look2=track(n,.2);let hb=1;(async()=>{while(hb&&run===me){A.s('beat',.9);await wait(.85)}})();fade(0,.8);\n"
    "await walkP(n,[[path(pl.z+3),pl.z+3],[path(pl.z-3),pl.z-3],[path(max(1,pl.z-7.5)),max(1,pl.z-7.5)]],1.75,look2);hb=0;n.hide=1;n.walk=0;n.hy=0;if(run!==me)return;\n"
    "S.quiet=0;A.drone(.05,1.5);pl.yaw=cam.yaw;pl.pitch=0;await back(.8);cut(0);cap('He\\'s gone. Now\\'s my chance.',0,5)}\n"
    "/* in you go. Somebody's on the cot */\n"
    "async function inAlone(){const me=run;await go('cab',0,2.1,PI,'Somebody\\'s breathing in there.');if(run!==me||scn!=='cab')return;if(S.cab)return;cut(1);await wait(1.7);if(run===me)await theReal()}\n"
    "/* under the cot. It's shut, and you have to want to */\n"
    "async function tinOpen(){const me=run;if(WAITQ&&!S.tb){cut(1);const c={x:.95,y:.75,z:.15};A.n(.4,.2,500,200,'bandpass');await camTo(1,{...c,...aim(c,[1.84,.05,-.4]),fov:44});if(await say('','A tin box, pushed back under the cot. The lid\\'s on tight.',['Open it','Leave it'])!==0){await back(.5);cut(0);return}A.n(.07,.5,3400,1500,'bandpass');A.s('settle',.5,1.4);S.tlo=1;await wait(.7)}await tinLook();S.tlo=0;if(run===me&&waitQ()&&S.wq===2){S.wq=3;S.wqt=5.5;save()}}\n"
    "/* you get a little while to look at it */\n"
    "function cabTick(dt){if(waitQ()&&S.wq===3&&(S.wqt=(S.wqt??5.5)-dt)<0){S.wqt=null;void nobCab(1)}}\n"
    "async function nobCab(bk){const two=canGive(),me=run,n=MP[4];if(!bk){await go('cab',0,2.1,PI);if(run!==me)return}cut(1);S.quiet=1;")
rep("await camTo(1.1,at(-.05,1.5,1.7,mid,{fov:42}));A.n(.5,.08,900,300,'bandpass');\nif(!two){await say(n.name,CABN?",
    "if(bk){/* he forgot something. And there you are, with his tin open */S.wq=0;S.wqt=null;const c={x:1.5,y:1.45,z:-.45};A.door('door3');rumble(160,.5,.3);A.drone(.3,.5);goHome(n);Object.assign(n,{hide:0,x:.05,z:2.5,y:0,pose:'stand',walk:0,lean:.02,hp:0,hy:0,hr:0,stare:1,sr:0,scr:0,aR:null,aL:null});if(CABN&&!S.sv&&!S.rip&&n.f===FC.nob){n.f=FC.nobD;n.drp=1}n.yaw=atan2(c.x-n.x,c.z-n.z);S.nc=1;S.cup=0;await camTo(.5,{...c,...aim(c,headPos(n)),fov:42,sy:0});A.s('beat',1.1);await wait(1.1)}else{\n"
    "await camTo(1.1,at(-.05,1.5,1.7,mid,{fov:42}));A.n(.5,.08,900,300,'bandpass');\nif(!two){await say(n.name,CABN?")
rep("n.x=lerp(1.22,1.0,t);n.z=lerp(-.98,-.6,t);n.lean=.02;n.hp=0;track(n,.12)()});\nlet J1=1;",
    "n.x=lerp(1.22,1.0,t);n.z=lerp(-.98,-.6,t);n.lean=.02;n.hp=0;track(n,.12)()})}\nlet J1=1;")
# you've met the man on the cot by then, so the last thought doesn't ask who he is
a="await back(.7);cut(0);cap('Who is that on the cot?',0,5);return}\nif(!two){void jit(1.2);await say(n.name,'What are you doing here?'"
rep(a,a.replace("cap('Who is that on the cot?',0,5)","cap(bk?'':'Who is that on the cot?',0,5)"))

rep('>Version 1.23</span>','>Version 1.24</span>')
open(p,'w').write(s);print('p208 ok',len(s))
