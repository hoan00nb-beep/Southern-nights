p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ===== the bottle only changes hands out at the cabin
r("const canGive=()=>S.nm!==1&&S.pot===1&&!S.sv&&(S.hp===1||!S.debt&&S.rump<2),nobOut=()=>canGive()&&!S.hp;",
"""const canGive=()=>S.nm!==1&&S.pot===1&&!S.sv&&!S.conf,nobOut=()=>canGive()&&(!S.hp||S.nh>0);
/* he won't touch it in here */
async function notHere(){cut(1);S.quiet=1;const n=MP[4],y0=n.yaw;n.stare=1;n.aR=n.aL=null;await tween(.4,t=>n.yaw=y0+angd(y0,atan2(pl.x-n.x,pl.z-n.z))*t);await faceUp(n,.6,1.05,42);S.show='bot';A.s('glass',.5,1.2);await say('','You hold out the bottle.');S.show=0;await wait(.4);
{const x=n.x,z=n.z,f=[sin(n.yaw),cos(n.yaw)];A.n(.12,.3,900,300,'bandpass');await tween(.35,t=>{n.x=x-f[0]*.16*t;n.z=z-f[1]*.16*t;n.aR=[.75*t,1.5*t,.05,0,0,-.4*t,.1];n.aL=[.7*t,1.5*t,.05,0,0,-.4*t,.1];n.lean=-.07*t})}await say(n.name,'Not here.');n.stare=0;await tween(.6,t=>{n.hy=.95*t;n.hp=-.22*t});await wait(.7);await tween(.35,t=>{n.hy=.95*(1-t);n.hp=-.22*(1-t)});n.stare=1;await say(n.name,'Not with him watching.');n.aR=n.aL=null;n.lean=0;n.stare=0;S.nh=1;save();camTo(.7,{fov:58,sy:0});await walkP(n,[[-6.3,-.95],[-3.1,-.7],[-1.9,2.6],[0,5.9],[0,7.9]],2.1,track(n,.14));A.door('swing');n.hide=1;Object.assign(pl,{yaw:cam.yaw,pitch:0});await wait(.8);S.quiet=0;await back(.5);cut(0);cap('I bet I know where Nobody is.',0,5)}""")
r("f:()=>m===MP[4]&&canGive()?potion():","f:()=>m===MP[4]&&canGive()?notHere():")
r("if(S.tl===1&&!S.cab||nobOut())setNob()","if(S.tl===1&&!S.cab||canGive())setNob()")
r("f:()=>S.tl===1&&!S.cab||nobOut()?nobCab():","f:()=>S.tl===1&&!S.cab||canGive()?nobCab():")
r("'Not too close.':nobOut()?","'Not too close.':canGive()?")
r("""await say(n.name,'You again.');await say(n.name,'I told you what I\\'d do.');A.drone(.35,.7);n.aR=[1.5,2.05,-.3];n.aL=[1.45,2.1,-.28];await walkP(""",
"""const ok=S.hp===1;if(!ok){await say(n.name,'You again.');await say(n.name,'I told you what I\\'d do.');A.drone(.35,.7);n.aR=[1.5,2.05,-.3];n.aL=[1.45,2.1,-.28]}await walkP(""")
r("await wait(.5);await tween(.5,t=>{n.hp=.42*t;n.aR=[lerp(1.5,.6,t),lerp(2.05,1.1,t),0];n.aL=[lerp(1.45,.6,t),lerp(2.1,1.1,t),0]});",
"await wait(.5);await tween(.5,t=>{n.hp=.42*t;if(!ok){n.aR=[lerp(1.5,.6,t),lerp(2.05,1.1,t),0];n.aL=[lerp(1.45,.6,t),lerp(2.1,1.1,t),0]}});")
r("await say(n.name,'What\\'s that in your pocket?');S.show='bot'","await say(n.name,ok&&S.nh?'Let me see it.':'What\\'s that in your pocket?');S.show='bot'")
r("S.sv=1;S.pot=2;ownFace(1)","S.sv=1;S.pot=2;S.debt=0;ownFace(1)")
r("if(!cb&&S.rump===2){await thanks(n,1);return}","if(S.rump===2){await thanks(n,cb?2:1);return}")
r("n.aR=null;await camTo(.5,{fov:62,sy:0});walkP(n,[[-3.1,-.7],[-6.3,-.95],[-7.2,-1.6]],1.6).then(",
"n.aR=null;if(here===2){await camTo(.6,{x:-1.1,y:1.55,z:.6,...aim({x:-1.1,y:1.55,z:.6},headPos(n)),fov:58,sy:0});await walkP(n,[[.5,.6],[.05,2.5]],1.5,track(n,.14));A.door('door3');n.hide=1;S.nc=0;goHome(n);n.home=[-7.2,-1.6,PI/2,'stand'];n.hide=1;S.quiet=0;Object.assign(pl,{x:-.4,z:1.2,yaw:PI-.6,pitch:0});await back(.6);cut(0);cap('He shook my hand. His was warm.',0,5);return}await camTo(.5,{fov:62,sy:0});walkP(n,[[-3.1,-.7],[-6.3,-.95],[-7.2,-1.6]],1.6).then(")
r("const ask=S.rump===2&&S.pot!==2&&!S.sv;","const ask=S.pot!==2&&!S.sv;")
r("if(S.hz===1&&mode==='play'","if(S.hz===1&&!(S.sv>1)&&mode==='play'")
# he already asked you for help when his name comes back
r("if(S.cab){await say(n.name,S.rip?'And you let him walk right out of that cabin.","""await say(n.name,'I had your job once. He couldn\\'t find me as long as I was nobody. Now he can.');if(S.hp===1&&S.pot!==2){await say(n.name,'You said you\\'d help me. So hurry.');save();await camTo(.5,{fov:62,sy:0});walkP(n,[[-3.1,-.7],[-6.3,-.95],[-7.2,-1.6]],2).then(()=>{n.yaw=PI/2;n.home=[-7.2,-1.6,PI/2,'stand']});S.quiet=0;cut(0);return}
if(S.cab){await say(n.name,S.rip?'And you let him walk right out of that cabin.""")
r("""await say(n.name,'I had your job once. He couldn\\'t find me as long as I was nobody. Now he can.');if(S.rip)await""","if(S.rip)await")
r("if(S.pot)return scn==='sal'?'Nobody\\'s waiting on this.'","if(S.pot&&S.nh)return scn==='sal'?'Nobody\\'s not in his spot.':'I bet I know where Nobody is.';if(S.pot)return scn==='sal'?'Nobody\\'s waiting on this.'")
r("hp:0,hd:0,vt:0","hp:0,nh:0,aw:0,hd:0,vt:0")
# ===== the little man sleeps till you've been out to the cabin, and then he's just awake
r("sr:0,hide:0});","sr:0,hide:0}),awake=()=>S.slept&&S.rump!==2&&S.nm!==1&&(S.tl>=2||S.cab||S.ev>=7),sitUp=()=>Object.assign(LM,{lean:.1,hp:-.05,blink:0,stare:1,smile:.45});",1)
r("function listen(dt){if(LM.hide||S.demo||","function listen(dt){if(LM.hide||S.demo||awake()||")
r("if(to==='sal'&&S.ch2&&(S.nm===1||S.rump===2))LM.hide=1;","if(to==='sal'&&S.ch2){resetLM();if(S.nm===1||S.rump===2)LM.hide=1;else if(awake()){sitUp();if(!S.aw){S.aw=1;t='That little man\\'s awake.'}}}")
r("l:()=>'Wake him',on:()=>!LM.hide,f:()=>S.slept?(MP[4].hide=S.conf?1:0,wakeUp()):note(","l:()=>awake()?'Talk to him':'Wake him',on:()=>!LM.hide,f:()=>awake()?(MP[4].hide=S.conf||nobOut()?1:0,wakeUp()):note(")
r("const q=LM;A.n(.2,.4,500,150);await tween(.5,t=>q.lean=SL+(calm?0:sin(t*22)*.03));q.blink=0;q.stare=1;A.t(300,.3,.1,'triangle',420);await tween(.8,t=>{q.lean=lerp(SL,.1,t);q.hp=lerp(SH,-.05,t)});",
"const q=LM;sitUp();A.t(300,.3,.1,'triangle',420);")
r("'Who said you could wake me up?'","'I had the nicest dream. You were in it.'")
r("['I\\'ll guess','Go back to sleep'])===1){await tween(.8,t=>{q.lean=lerp(.1,SL,t);q.hp=lerp(-.05,SH,t)});resetLM();","['I\\'ll guess','Not right now'])===1){")
r("S.rump<2?'That little man in the saloon keeps mumbling in his sleep.':S.ev<7&&!S.badge?","awake()?'That little man\\'s awake.':scn==='sal'&&S.rump<2&&!S.nameK?'That little man in the saloon keeps mumbling in his sleep.':S.ev<7&&!S.badge?")
r("S.nameK?['The little man in the saloon says his own name in his sleep. Wake him up and say it to him.','I know that little man\\'s name.']:",
"awake()?S.nameK?['The little man in the saloon\\'s awake. I heard him say his own name in his sleep. Go say it to him.','That little man\\'s awake.']:['The little man in the saloon\\'s awake. Go see what he wants.','That little man\\'s awake.']:S.nameK?{d:'The little man in the saloon said a name in his sleep. '+LNAME+'. He won\\'t wake up yet.'}:")
r("()=>S.rump<2&&!S.nameK&&S.nm!==1?'He talks in his sleep. Get close and listen.':''","()=>S.rump<2&&!S.nameK&&S.nm!==1&&!awake()?'He talks in his sleep. Get close and listen.':''")
# journal and thoughts for the bottle
r("if(S.pot)return['I\\'ve got the bottle. Take it to Nobody in the saloon, if he\\'s the one who gets it.','I ought to get this to Nobody.'];",
"if(S.pot)return S.nh?['Nobody wouldn\\'t take the bottle in the saloon. He left for the cabin, south past the gate.','I bet I know where Nobody is.']:['I\\'ve got the bottle. Take it to Nobody.','I ought to get this to Nobody.'];")
r("if(S.debt&&!S.cab)return['I owe Nobody a favor.","if(canGive())return['This bottle makes a new face, for good. Nobody\\'s out at the cabin with the bandaged man, and there\\'s only enough for one of them.','I bet I know where Nobody is.'];if(S.debt&&!S.cab)return['I owe Nobody a favor.")
r("hp:S.hp,hd:S.hd,","hp:S.hp,nh:S.nh,aw:S.aw,hd:S.hd,")
# skip list
r("['The little man','Guess his name.',{...DONE,doc:1,cutr:1,cel:1,door:4}","['The little man','He\\'s awake. Guess his name.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:2,tl:2,board:1,cab:1}")
r("['Nobody\\'s bottle','He asked you for help, and you found something.',","['Nobody\\'s bottle','He asked you for help, and you found something. He won\\'t take it here.',")
r("['The walk to the cabin','Nobody has his name back, and you owe him.',{...DONE,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1,debt:1}","['The walk to the cabin','Nobody has his name back, and you owe him.',{...DONE,doc:1,cutr:1,cel:1,door:4,el:3,cat:1,pk:1,ev:7,rump:2,jn:1,debt:1}")
open(p,'w').write(s)
s=open(p).read()
r("'That little fella\\'s still asleep over there. He\\'s got my name.'","'That little fella over there\\'s still got my name.'")
open(p,'w').write(s)
