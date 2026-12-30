import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
# ---- state
r("doc:0,cutr:0,stone:0,tip:0,hyde:0,paid:0,cel:0,c1:0,wall:0,dq:{}","btn:0,rul:0,osq:0,rz:0,ros:0,od:0,yg:0,yo:0,pn:0,bl:0,cl:0,doc:0,cutr:0,stone:0,tip:0,hyde:0,paid:0,cel:0,c1:0,wall:0,dq:{}")
r("cv:1,doc:S.doc,","cv:1,btn:S.btn,rul:S.rul,osq:S.osq,rz:S.rz,ros:S.ros,od:S.od,doc:S.doc,")
r("if(!REVEAL)S.hyde=S.stone=S.tip=0;","if(d.doc&&d.od===undefined)S.btn=S.rul=S.osq=S.rz=S.ros=S.od=1;/* saves from before Oscar's story had an end */\nif(!REVEAL)S.hyde=S.stone=S.tip=0;")
i=s.index("cap(S.hc&&!S.slept?'It\\'s late.");j=s.index(",0,5)}",i);s=s[:i]+"cap(goal()"+s[j:]
r("man:['To be continued','You told him Oscar was only a man.'],lou:['To be continued','You said the name.']","told:['Told','You couldn\\'t keep it for a year and a day.'],yard:['Taken','He heard you move.']")
r("e=['man','lou','hunt'].includes(f)","e=f==='hunt'")
r("Object.assign(osc,{x:.9,z:-1.2,yaw:.4,hold:null,aR:null,look:null});Object.assign(you,{pose:'stand',drape:0,hat:'hat'});","Object.assign(osc,{...OSC0,hide:0,ill:0});Object.assign(you,{pose:'stand',drape:0,hat:'hat'});")
# ---- the doctor stays shut till it's over
r("if(S.met)return go('doc',0,2.6,PI,S.doc?'':'It\\'s clean in here. It\\'s the only clean room in town.');A.lock();note(","if(S.od)return go('doc',0,2.6,PI,S.doc?'':'It\\'s clean in here. It\\'s the only clean room in town.');A.lock();note(S.met?'Locked, and the lamp\\'s out. The card in the window says, \"Back when it\\'s quiet.\"':")
r("l:()=>S.met?'Go in':'Try the door',f:()=>{if(S.od)","l:()=>S.od?'Go in':'Try the door',f:()=>{if(S.od)")
r("cam.z>1?[-11.2,2.1,8.5,6.5,1.7*wl,1.5*wl,1.05*wl]","cam.z>1?[-11.2,2.1,8.5,6.5,...[1.7,1.5,1.05].map(q=>q*wl*(S.ch2&&!S.od?.12:1))]")
# ---- goals
r(":!S.doc?'Go see the doctor, across from the undertaker\\'s.':",":!S.btn?'Something was counting outside your door. Look at the pennies.':!S.rul?'Show that button to the woman at the hotel desk.':!S.osq?'It\\'s off a barber\\'s coat. Go see Oscar.':!S.rz?'He left his razor on the counter in the shop.':!S.ros?'He goes to his dog\\'s grave at night. Wait for him there.':!S.od?'The judge wants to know what Oscar is. He\\'s upstairs at the hotel.':!S.doc?'The doctor\\'s lamp is lit. His office is across from the undertaker\\'s.':")
r(":'Go tell the judge what Oscar is. Upstairs at the hotel.',up=!S.met||(S.hc&&!S.slept)||(S.slept&&S.doc&&S.cutr);",":'Nobody\\'s asking for you right now. Look around.',up=!S.met||(S.hc&&!S.slept)||(S.slept&&!S.btn)||(S.ros&&!S.od);")
r("!S.met||(S.slept&&S.doc&&S.cutr)?'He\\'s behind the door at the end of the hall.'","!S.met||(S.ros&&!S.od)?'He\\'s behind the door at the end of the hall.':S.slept&&!S.btn?'Look at the pennies by your door.'")
# ---- morning
r("cap('Morning. Maybe there\\'s a doctor in this town.',0,5)}","cap('Something was counting outside your door. Look at the pennies.',0,5)}")
r("l:()=>'Look at the pennies',on:()=>S.slept,f:()=>note('Still thirteen. The floor around them is all scratched up.')}","l:()=>'Look at the pennies',on:()=>S.slept&&!S.btn,f:button},{x:-1.25,z:-2.5,r:1.2,l:()=>'Look at your door',on:()=>S.btn,f:()=>note('Four scratches, deep as your finger. They start higher up than you can reach.')}")
r("if(scn==='hall'&&S.hc)for(const[x,z,a]of PN)draw(penny,'white',mul(T(x,.012,z),RY(a)),[.85,.42,.2],.12);","""if(scn==='hall'&&S.hc&&!S.btn)PN.forEach(([x,z,a],i)=>S.slept&&i===12?draw(MS.ball,'white',mul(T(x,.014,z),Sc(.026,.007,.026)),[.97,.95,.88],.25):draw(penny,'white',mul(T(x,.012,z),RY(a)),[.85,.42,.2],.12));
if(scn==='hall'&&S.slept)for(let i=0;i<4;i++)draw(MS.cube,'white',mul(T(-1.205,1.72-i*.02,-2.17+i*.115),RX(.16),Sc(.012,1.05-.12*abs(i-1.4),.022)),[.05,.025,.018]);
if(scn==='bsh'&&S.osq&&!S.rz){const m=mul(T(.55,1.035,-3.83),RY(.4));draw(MS.cube,'white',mul(m,T(.075,0,0),Sc(.15,.006,.03)),[.92,.95,1],.35);draw(MS.cube,'white',mul(m,T(-.08,.002,0),RY(.25),Sc(.17,.014,.026)),[.16,.08,.05])}""")
# ---- the woman at the desk knows the rules
i=s.index("await say(rec.name,S.slept?S.doc?'Sleep well?'");j=s.index("await back(.35);cut(0)}}",i)
s=s[:i]+"await deskTalk();"+s[j:]
# ---- drawing in town, in the judge's room
r("person(rider);if(S.chase){person(MP[4]);","person(rider);yardDraw();if(S.chase){person(MP[4]);")
r("if(scn==='room')person(rider);","if(scn==='room'){person(rider);if(S.cl>0)myHands(S.cl)}")
r("draw(p.f.m,p.f.t,hd,ONE,p===rider?.12:0)","draw(p.f.m,p.f.t,hd,p.ill?[.8,.98,.8]:ONE,p===rider?.12:0)")
# ---- being quiet in the graveyard
r("function townTick(dt){","function townTick(dt){if(S.yg){yardTick(dt);return}")
r("const sp=S.chase?3.95:","const sp=S.yg?.52:S.chase?3.95:")
r("Object.assign(cam,{x:pl.x,z:pl.z,y:1.62+FL(pl.x,pl.z)+","if(S.yg){pl.x=clamp(pl.x,18.45,22.1);pl.z=clamp(pl.z,17.25,17.75)}Object.assign(cam,{x:pl.x,z:pl.z,y:(S.yg?1.14:1.62)+FL(pl.x,pl.z)+")
r("function findUse(){near=null;let b=.62;","function findUse(){near=null;let b=.62;if(S.yg){if(ROU&&pl.x<19.05)near={l:()=>'Use the razor',f:cutHim};const a=$('#act');a.hidden=!near;if(near)a.textContent=near.l()+(PAD.on?' (A)':touch?'':' (E)');return}")
r("{x:21.9,z:14.9,y:0,r:1.9,l:()=>'Look in the hole',on:yardOpen,","{x:15.4,z:17.55,y:.6,r:2.1,l:()=>'Lay them out and wait',on:()=>S.rz&&!S.ros,f:yard},{x:22.75,z:14.95,y:.5,r:2,l:()=>'Read the stone',on:()=>S.ros===2,f:()=>readGrave(GO)},{x:21.9,z:14.9,y:0,r:1.9,l:()=>'Look in the hole',on:()=>yardOpen()&&S.ros!==2,")
# ---- the shop
r("l:()=>S.hc?'Sit back down':'Get a haircut',f:haircut}","l:()=>S.hc?'Sit back down':'Get a haircut',on:()=>!osc.hide,f:haircut},{x:.55,z:-3.8,y:1,r:2.1,l:()=>'Take the razor',on:()=>S.osq&&!S.rz,f:async()=>{cut(1);const c={x:.6,y:1.5,z:-2.95};await camTo(.6,{...c,...aim(c,[.55,1.03,-3.83]),fov:50});await say('','A straight razor. There\\'s a name on the handle. \"E. Laboux.\"');A.n(.1,.3,5200,2600,'highpass');S.rz=1;save();await say('','The edge is still good.');await back(.4);cut(0)}}")
r("l:()=>'Talk to Oscar',f:oscTalk}","l:()=>'Talk to Oscar',on:()=>!osc.hide,f:oscTalk}")
r("if(S.met)return go('bsh',.2,3.2,PI,S.hc?'':'Oscar Laboux. White coat. Kind face.');","if(S.ros===2){A.lock();note('Locked. The lamps are off. Nobody swept up.');return}if(S.met)return go('bsh',.2,3.2,PI,S.hc?S.rz&&!S.ros?'He\\'s not here.':'':'Oscar Laboux. White coat. Kind face.');")
r("scn=to;if(to==='doc')asDoc();","scn=to;if(to==='bsh')Object.assign(osc,OSC0,{hide:S.osq&&!S.ros||S.ros===2?1:0,ill:S.slept&&!S.ros?1:0});if(to==='doc')asDoc();")
r("async function oscTalk(){cut(1);await faceUp(osc,.4,1.15);","""async function oscTalk(){cut(1);await faceUp(osc,.4,1.15);
if(S.ros===1){await say(osc.name,pick(['Eight hours. I slept eight hours!','I counted to a hundred last night. Just because I could.','Food tastes like food again. You want some beans?']));await say(osc.name,S.od?'A year and a day. I\\'ve got it marked on the wall.':'Remember what I said. Don\\'t tell nobody.');await back(.35);cut(0);return}
if(S.slept){if(!S.rul){await say(osc.name,'Morning. Excuse me. I didn\\'t sleep so good.');await back(.35);cut(0);return}
await say(osc.name,'Morning. Don\\'t get too close. I think I\\'m coming down with something.');await say('','You hold out the button.',['Is this yours?']);osc.aR=[.95,1.75,.02,-.2,.1,.3,.7,.3];await wait(1.1);await say(osc.name,'Huh. Well. Lots of fellas wear white.');osc.aR=null;
await say(osc.name,'Do me a favor. Be someplace else when it gets dark. I mean that kindly.');await say(osc.name,'I\\'m going to go lie down.');S.osq=1;save();await camTo(.5,{x:-.6,y:1.6,z:.4,yaw:.25,pitch:-.03,fov:60,sy:0});await walkP(osc,[[1.2,.6],[.35,3.35]],1.15,track(osc,.1));osc.hide=1;A.door();await wait(.6);pl.x=cam.x;pl.z=cam.z;Object.assign(cam,{y:1.62});cut(0);cap('He left his razor on the counter.',0,5);return}
""")
r("/* Oscar. Just a normal guy. */","/* Oscar. A kind man in the daytime, and he'll never tell you about the nights. */")
r("There never was a rougarou in Mercy. He just needs somebody to say the name. Then he\\'s allowed.","He doesn\\'t care what Oscar is. He just needs somebody to say it out loud. Then he\\'s allowed.")
r("['I did. A cat bite, poor man. He\\'s a sweet soul. I\\'d hate for anything to happen to him.']","[S.ros===2?'I did. A cat bite, he said. I\\'d have sat up with him, if he\\'d told me.':'I did. A cat bite, he said. He\\'s sleeping again, I hear. I\\'m so glad.']")
# ---- the report
i=s.index("const n=Object.keys(S.q).length;await say(rider.name,n>4?");j=s.index("/* Oscar. A kind man",i)
s=s[:i]+r'''const named=async()=>{await wait(.5);await say('','"'+JNAME+'."');A.drone(0,.03);const s0=rider.smile;await tween(1.6,t=>{rider.smile=lerp(s0,0,t);track(rider,.2)()});await wait(1.4);await say(rider.name,'Who told you that?');cam.sy=0;swallow('said',{open:1.7,lean0:0,lean:.3,roll:.35})},nm=S.jn?['Say his name']:[];
if(S.od){const i=await say(rider.name,'I\'ll send for you.',['All right',...nm]);if(i===1)return named();await back(.4);cut(0);return}
if(!S.ros){const n=Object.keys(S.q).length;await say(rider.name,n>4?'You had a good long talk. I could hear you from here.':'Short haircut.');const i=await say(rider.name,'Well? What is he?',['He\'s just a man','He\'s the rougarou','I need more time',...nm]);if(i===3)return named();
if(i===2)await say(rider.name,'Take it. I don\'t sleep.');else{await say(rider.name,'Did you see it?');await wait(.7);await say(rider.name,'Then you\'re guessing. I don\'t eat guesses.');await say(rider.name,'Go and look at him in the dark. Then come say it to me.')}await back(.4);cut(0);return}
/* you know now, and there's a rule about that */
const saved=S.ros===1;await say(rider.name,'You\'ve got dirt on your knees.');const i=await say(rider.name,'You saw it. So say it. What is he?',[saved?'He\'s just a man':'He\'s dead','He\'s the rougarou','I need more time',...nm]);if(i===3)return named();if(i===2){await say(rider.name,'Take it. I don\'t sleep.');await back(.4);cut(0);return}
if(i===1){told();return}
const s0=rider.smile;await tween(1.8,t=>{rider.smile=lerp(s0,0,t);track(rider,.2)()});await wait(1);
if(saved){await say(rider.name,'Is he.');await wait(.8);await say(rider.name,'I can smell the blood from here. There was something in that man, and you let it out on the ground.');await say(rider.name,'...');await say(rider.name,'Just a man, then. I\'ve got no use for one of those.');await say(rider.name,'You did the job. I pay for a job.');S.money+=50;A.cash();hud()}
else{await say(rider.name,'I know. I heard it stop.');await wait(.6);await say(rider.name,'I wanted him walking.');await say(rider.name,'The next one, you bring me whole.')}
await say(rider.name,'There\'ll be another one. There\'s always another one.');S.od=1;save();await back(.5);cut(0);cap('Down the street, somebody just lit the doctor\'s lamp.',0,6)}
/* say who he was before a year and a day, and it comes looking for whoever said it */
async function told(){const p=rider,me=run;await say('','"Oscar Laboux. He\'s the rougarou."');tween(2.4,t=>p.smile=lerp(.1,1,t));await wait(1.2);await say(p.name,'Thank you.');await say(p.name,'Did he tell you how long you had to wait?');await say('','A year and a day.');A.drone(.3,1);await say(p.name,'It\'s been about an hour.');
S.quiet=1;A.crack();cam.sy=0;const c={...cam};await tween(1.1,t=>{cam.pitch=lerp(c.pitch,-.62,t);cam.fov=lerp(c.fov,58,t)});await tween(2.6,t=>{S.cl=max(.01,t);if(!calm)shake=.004*t;if(random()<.05)A.crack()},t=>t);shake=0;await wait(.7);
await say(p.name,'Count for me.');await say('','One. Two. Three. Four. Five. Six. Seven. Eight. Nine. Ten. Eleven. Twelve.');await wait(.7);await say('','One.');await tween(.9,t=>{S.cl=1-t;const a=aim(cam,headPos(p));cam.pitch=lerp(-.62,a.pitch,t);cam.yaw+=angd(cam.yaw,a.yaw)*.2});S.cl=0;await say(p.name,'There you are.');if(run===me)swallow('told',{open:1.7,lean0:0,lean:.3,roll:.35})}
'''+s[j:]
# ---- the desk, the button, the graveyard
r("async function brush(){",r'''/* morning. There were thirteen */
async function button(){cut(1);const c={x:-.12,y:1.4,z:-2};await camTo(.9,{...c,yaw:-PI/2,pitch:-1.0,fov:52,sy:-.16});await wait(.4);await say('','Twelve pennies. There were thirteen last night.');const b=PN[12];await camTo(.7,{x:-.45,y:.75,z:b[1],...aim({x:-.45,y:.75,z:b[1]},[b[0],0,b[1]]),fov:40});await say('','There\'s a button where the last one was. It\'s white, and the thread is still on it.');for(let i=0;i<5;i++)A.t(2900+R(-200,200),.08,.1,'triangle',2500,i*.09);S.btn=1;save();await say('','You pick them all up. Twelve pennies and a button.');await back(.5);cut(0)}
/* she knows every rule there is */
async function deskTalk(){const q=t=>say(rec.name,t);if(!S.slept)return q('First door on the left. It\'s paid for.');if(!S.btn)return q('You\'re up. Did you count what\'s outside your door?');
if(!S.rul){await q('That\'s off a barber\'s coat.');await q('He\'s come up my stairs a hundred nights running. I\'ve been counting. A hundred and one is as long as it stays in a man. Then it draws blood, and it goes in somebody else.');await q('He won\'t tell you in the daytime. They get sick, and they get scared, and they won\'t say why. You have to see it.');await q('They go back to where they buried something. Put thirteen things down in front of him. He can\'t get past twelve, and he can\'t leave till he does.');await q('Then cut him. One drop of blood and he\'s a man again.');await q('And whoever it is, you don\'t tell a soul. Not for a year and a day. Say it any sooner and it\'s you.');S.rul=1;save();return}
if(!S.ros)return q('Tonight\'s a hundred and one.');if(!S.od){await q('Nobody counted anything last night. I slept.');return q('Don\'t tell me who it was. Don\'t tell anybody.')}return q(S.doc?'Sleep well?':'You look awful. The doctor\'s lamp is lit. It\'s across from the undertaker\'s, and he never charges.')}
/* ============ the graveyard, night one hundred and one ============ */
const YP=Array.from({length:13},(_,i)=>[17.66+i*.072,17.5+(i%2?.045:-.045)+R(-.012,.012),R(0,6)]),GO=[22.75,14.95,.9,.02,'gOsc','"Oscar Laboux." Somebody had the stone ready.'],BLD=Array.from({length:16},()=>[R(.2,1.5),R(1,2.6),R(-.8,.8),R(.012,.03)]),goM=mk(g=>stone(g,.9));
const tink=()=>{A.t(3100+R(-120,120),.11,.15,'triangle',2700);A.t(5200,.05,.07,'sine',4800);A.n(.018,.2,7000,3500,'highpass')};
function yardDraw(){if(S.pn)for(let i=0;i<S.pn;i++){const[x,z,a]=YP[i];i===12?draw(MS.ball,'white',mul(T(x,.05,z),Sc(.03,.009,.03)),[.97,.95,.88],.3):draw(penny,'white',mul(T(x,.045,z),RY(a),Sc(1.25)),[.95,.48,.22],.3)}
if(S.yo&&!osc.hide)person(osc);if(ROU&&!ROU.hide)rougarou(ROU);
if(S.bl>0&&S.bl<1)for(const[a,b,c,q]of BLD){const t=S.bl*.9;draw(MS.cube,'white',mul(T(17.75+a*t,.75+b*t-4.9*t*t,17.5+c*t),RY(a*9+t*8),RX(t*9),Sc(q)),[.42,.01,.01],.15)}
if(S.ros===2){draw(MS.ball,'dirt',mul(T(21.95,.0,14.95),Sc(.74,.2,.46)),[.42,.29,.22]);const M=mul(T(GO[0],0,GO[1]),RY(-PI/2));draw(goM,'white',M,[.5,.47,.44]);draw(oscT,'gOsc',mul(M,T(0,0,.074)))}}
const crouch=t=>Object.assign(ROU,{y:lerp(0,-.3,t),lean:lerp(.35,1.12,t),hp:lerp(.1,.5,t),R:[lerp(.5,1.25,t),lerp(.6,.5,t),.12],L:[lerp(.5,1.0,t),lerp(.6,.85,t),.3]});
async function yard(){cut(1);const me=run;A.drone(0,.3);const c={x:19.3,y:1.25,z:17.5};await camTo(1,{...c,...aim(c,[18.1,.05,17.5]),fov:50});for(let i=0;i<13;i++){S.pn=i+1;tink();await wait(.1)}await wait(.3);await say('','Twelve pennies and a button. That\'s thirteen.');await fade(1,.7);
Object.assign(pl,{x:22,z:17.5,yaw:-PI/2,pitch:0});Object.assign(cam,{x:22,y:1.14,z:17.5,...aim({x:22,y:1.14,z:17.5},[15.2,1.1,17.5]),fov:46,sy:0});await wait(.5);await fade(0,1);await say('','You get down low behind the stones and wait.');await wait(1.2);
/* the crickets stop first */
S.quiet=1;if(A.c)A.wg.gain.value=.05;await wait(1.6);A.lock('chain');S.yo=1;Object.assign(osc,OSC0,{hide:0,ill:1,x:14.1,z:14.9,yaw:0,lean:.12,hp:.25});await walkP(osc,[[14.3,16.4],[14.95,17.45]],1.0);osc.yaw=PI/2;await camTo(1.2,{...aim(cam,[15,1.15,17.5]),fov:25});await wait(.6);
osc.aR=PO.clasp;osc.aL=PO.clasp;await say(osc.name,'Evening, Beau.');await say(osc.name,'I locked the door. I tied my own hands. I still end up out here.');await say(osc.name,'It\'s a hundred and one, old man. I can feel it looking for somebody else.');osc.aR=osc.aL=null;await wait(.7);await say(osc.name,'Oh. Oh, no.');
/* and there it is */
A.drone(.4,1);A.t(46,3.2,.4,'sawtooth',30);osc.aR=[1.5,2.2,.2,-.5,.4,0,1];osc.aL=[1.5,2.2,.2,-.5,.4,0,1];let k=0;await tween(3,t=>{osc.lean=lerp(.12,1.05,t);osc.hp=lerp(.25,.6,t);osc.x=14.95+(calm?0:sin(tm*37)*.025*t);osc.hr=calm?0:sin(tm*31)*.12*t;if(floor(t*7)!==k){k=floor(t*7);A.crack();rumble(120,.6,.4)}if(!calm)dark=floor(tm*11)%3===0&&t>.35?.18:1;cam.fov=lerp(25,20,t)},t=>t);
dark=.02;await wait(.35);osc.hide=1;S.yo=0;ROU={x:15.1,z:17.5,y:0,yaw:PI/2,lean:.35,R:[.5,.6,.2],L:[.5,.6,.2],jaw:0,hp:.1,hy:0,hr:0};crouch(1);await wait(.25);dark=1;A.s('howl',1.1,.62)||A.wail();rumble(1200,.8,.5);await tween(1.9,t=>{crouch(1-t);ROU.jaw=t<.7?t*1.6:1.1*(1-t)/.3;cam.fov=lerp(20,30,t);const a=aim(cam,ROU.head||[15,1.6,17.5]);cam.pitch+=(a.pitch-cam.pitch)*.2});ROU.jaw=0;await wait(.8);
await say('','It\'s him. It\'s really him.');
/* he smells you, and then he finds what you left */
for(let i=0;i<3;i++){A.n(.16,.3,1500,700,'bandpass');await tween(.35,t=>{ROU.hp=.1-.18*sin(t*PI)})}let st=0;await tween(2.4,t=>{ROU.x=lerp(15.1,16.72,t);const q=floor(t*4.99);if(q!==st){st=q;A.step(.5)}ROU.R=[.5+.35*sin(t*15),.6,.2];ROU.L=[.5-.35*sin(t*15),.6,.2]},t=>t);tink();await tween(.9,t=>crouch(t));await camTo(.6,{fov:62,yaw:-PI/2,pitch:-.06});
Object.assign(S,{yg:1,yn:0,yt:.7,yl:0,yw:0});cut(0);S.quiet=1;cap('He has to count them. Move while he counts. Stop when he looks up.',0,6)}
/* one, two, three. Twelve. Then he forgets, and looks around to see who made him forget */
function yardTick(dt){const q=ROU;if(!q)return;const mv=hypot(pl.x-(S.px??pl.x),pl.z-(S.pz??pl.z))/max(dt,.001);S.px=pl.x;S.pz=pl.z;S.yt-=dt;
if(!S.yl){q.R[0]=1.25+.16*max(0,sin(S.yt/.4*PI));q.hr=.05*sin(tm*1.3);q.hy=lerp(q.hy,.12*sin(tm*.8),.1);if(S.yt<=0){if(S.yn<12){S.yn++;S.yt=.4;tink()}else{S.yl=1;S.yn=0;S.yt=R(2.1,3);S.yw=0;A.t(64,.9,.32,'sawtooth',46);A.n(.7,.2,320,140);rumble(250,.5,.2);S.ya=0}}}
else{S.ya=min(1,S.ya+dt*3.2);crouch(1-.62*S.ya);q.hy=lerp(q.hy,-.1+.25*sin(tm*1.9),.12);q.jaw=.25*S.ya;if(S.ya>=1&&mv>.12)S.yw+=dt;else S.yw=max(0,S.yw-dt*.5);if(S.yw>.16){caught();return}if(S.yt<=0){S.yl=0;S.yt=.5;tween(.5,t=>{if(ROU)crouch(lerp(.38,1,t))});q.jaw=0}}}
async function caught(){const me=run;S.yg=0;cut(1);const q=ROU,x0=q.x,c={...cam};A.wail();shake=calm?0:.03;await tween(.55,t=>{crouch(max(0,.4-t));q.x=lerp(x0,pl.x-1.05,t*t);q.jaw=.4+.9*t;q.R=q.L=[lerp(.6,1.6,t),.25,-.1];q.cu=.2;const a=aim(cam,q.head||[q.x,1.6,17.5]);cam.yaw+=angd(cam.yaw,a.yaw)*.4;cam.pitch+=(a.pitch-cam.pitch)*.4});await tween(.3,t=>{const a=aim(cam,q.head);cam.yaw+=angd(cam.yaw,a.yaw)*.5;cam.pitch+=(a.pitch-cam.pitch)*.5;cam.fov=lerp(62,48,t)});shake=0;$('#fade').style.opacity=1;A.gulp();await wait(1.7);if(run===me)over('yard')}
async function cutHim(){S.yg=0;cut(1);S.quiet=1;const q=ROU;crouch(1);q.jaw=0;await camTo(.5,{x:18.72,y:1.2,z:17.62,...aim({x:18.72,y:1.2,z:17.62},q.head||[17.6,.9,17.5]),fov:52});const k=await say('','He hasn\'t heard you. The razor\'s open in your hand.',['Cut his hand','Cut his throat']);A.n(.14,1,7200,2200,'highpass');A.n(.2,.4,900,300);tween(.8,t=>S.bl=max(.01,t),t=>t).then(()=>S.bl=0);if(k===0)freed();else killed()}
const OSC0={J:null,x:.9,z:-1.2,y:0,yaw:.4,pose:'stand',hold:null,aR:null,aL:null,look:null,lean:0,hp:0,hr:0,hy:0,tip:0,walk:0};
const outOfYard=async()=>{ROU=null;osc.hide=1;S.yo=0;S.pn=0;Object.assign(pl,{x:15.2,z:14.8,yaw:-PI/2,pitch:0});Object.assign(cam,{x:15.2,z:14.8,y:1.62,yaw:-PI/2,pitch:0,fov:62,sx:0,sy:0,roll:0});if(A.c)A.wg.gain.value=.12;A.drone(0,.5);S.quiet=0;save()};
async function freed(){const q=ROU;A.wail();rumble(900,1,.6);await tween(1.5,t=>{crouch(1-t*1.15);q.jaw=1.2*sin(min(1,t*1.6)*PI*.5);q.hr=calm?0:sin(tm*38)*.09;const a=aim(cam,q.head);cam.pitch+=(a.pitch-cam.pitch)*.25;if(!calm)dark=t>.5&&floor(tm*11)%3===0?.2:1},t=>t);for(let i=0;i<4;i++){A.crack();await wait(.12)}dark=1;await fade(1,.35);ROU=null;S.yo=1;Object.assign(osc,OSC0,{hide:0,ill:1,x:17.0,z:17.5,y:-.4,yaw:PI/2,pose:'sit',lean:.42,hp:.45,aR:[.5,1.9,.0,-.5,.2,.6,.25],aL:[.5,1.75,.0,-.6,.2,0,.6]});S.pn=0;A.drone(.04,1);await wait(1.3);
Object.assign(cam,{x:18.75,y:1.05,z:17.75,fov:44,sy:-.3});Object.assign(cam,aim(cam,headPos(osc)));await fade(0,1.4);await say(osc.name,'Don\'t look at me.');await tween(1.2,t=>{osc.hp=lerp(.45,.0,t);osc.lean=lerp(.42,.2,t)});
await say(osc.name,'Seven years I never kept Lent. My maw-maw told me what would happen, and I laughed at her.');await say(osc.name,'Then something bit me, out by the tracks. A hundred and one nights ago.');await say('','There\'s one cut on his hand. He keeps looking at it.');osc.ill=0;await say(osc.name,'It\'s quiet. It hasn\'t been quiet in there since the summer.');
await say(osc.name,'Listen to me. You can\'t tell nobody it was me. Not for a year and a day. You say it before then, and it comes looking for whoever said it.');if(await say('','',['I won\'t tell','What do I say to the judge?'])===1){await say(osc.name,'Tell him I\'m just a man.');await say(osc.name,'It\'s true now.')}else await say(osc.name,'Thank you. I\'ll cut your hair till one of us is dead.');
S.ros=1;await fade(1,1.2);await outOfYard();await wait(.6);await fade(0,1);cut(0);cap(goal(),0,5)}
async function killed(){const q=ROU;rumble(700,1,.8);A.gulp();await tween(1.1,t=>{crouch(min(1,.6+t*.4));q.y=lerp(-.3,-.95,t);q.jaw=1.1*(1-t);q.hr=.5*t;const a=aim(cam,[17.5,.4,17.5]);cam.pitch+=(a.pitch-cam.pitch)*.12},t=>t*t);A.n(.3,.6,240,60);await wait(.6);await fade(1,1);ROU=null;S.yo=1;Object.assign(osc,OSC0,{hide:0,ill:1,x:16.3,z:17.5,y:.13,yaw:-PI/2,tip:-1.48,aR:[.1,.25,.4],aL:[.1,.3,.5]});S.pn=0;A.drone(0,1);await wait(1.5);
Object.assign(cam,{x:18.7,y:1.35,z:18.05,fov:46,sy:-.2});Object.assign(cam,aim(cam,[17.4,.2,17.5]));await fade(0,1.8);await say('','It\'s Oscar.');await say('','He looks like he\'s asleep.');await wait(.6);await say('','There was already a hole dug.');await fade(1,1);S.ros=2;osc.hide=1;for(let i=0;i<4;i++){A.n(.35,.4,900,250,'bandpass');await wait(.5)}
Object.assign(cam,{x:20.75,y:1.5,z:15.1,fov:48,sy:-.16});Object.assign(cam,aim(cam,[22.7,.4,14.95]));await fade(0,1.2);await wait(.5);await say('','"Oscar Laboux." You didn\'t put that there. Somebody had the stone ready.');await fade(1,.8);await outOfYard();await wait(.4);await fade(0,1);cut(0);cap(goal(),0,5)}
/* your own hands, for a minute */
function myHands(k){const f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],rt=[-cos(cam.yaw),0,sin(cam.yaw)],up=cross(rt,f);for(const q of[-1,1]){const P=[0,1,2].map(i=>[cam.x,cam.y,cam.z][i]+f[i]*(.62)+rt[i]*q*.19+up[i]*(-.42+.3*min(1,k*1.6))),M=mul(T(...P),RY(cam.yaw),RX(-PI/2-cam.pitch+.5),RZ(q*.25));draw(MS.tube,'fur',mul(M,T(0,.02,0),RX(PI),Sc(.12,.42,.12)),FUR);claw(M,.75+.35*k,.35+.25*sin(tm*3+q))}}
async function brush(){''')
r("const roomWalls=","const oscT=mk(g=>g.quad([-.27,.06,0],[.27,.06,0],[.27,.72,0],[-.27,.72,0]));\nconst roomWalls=")
r("gTex('gAbr',","gTex('gOsc',[['OSCAR',42,'bold 18'],['LABOUX',62,'bold 16'],['Barber',88,'italic 13']]);gTex('gAbr',")
# ---- skipping ahead
r("},JUMPS=[","},DONE={...NIGHT,btn:1,rul:1,osq:1,rz:1,ros:1,od:1},JUMPS=[")
r("['The morning after','The doctor, the graveyard, and the little man wakes up.',NIGHT],","""['The morning after','Something left a button outside your door.',NIGHT,()=>go('hall',-.2,-1.2,PI)],
['Wait for Oscar','The graveyard, with thirteen things and a razor.',{...NIGHT,btn:1,rul:1,osq:1,rz:1},()=>go('town',14.6,14.8,PI/2)],
['Tell the judge about Oscar','You know what he is. You can\\'t say it.',{...NIGHT,btn:1,rul:1,osq:1,rz:1,ros:1},()=>go('room',-2,2.2,PI-.5)],
['The doctor\\'s open','Oscar\\'s story is over. The lamp\\'s lit across the street.',DONE],""")
i=s.index("['The doctor\\'s open'");j=s.index("]];",i);t=s[i:j].replace("{...NIGHT,doc:1","{...DONE,doc:1").replace("['Tell the judge','Upstairs, with an answer. You know his name.'","['Say his name','Upstairs with the judge, and you know what he\\'s called.'");s=s[:i]+t+s[j:]
r("rump:0,debt:0,board:0,cab:0,conf:0,nameK:0,jn:0,doc:0,","rump:0,debt:0,board:0,cab:0,conf:0,nameK:0,jn:0,btn:0,rul:0,osq:0,rz:0,ros:0,od:0,doc:0,")
r("Chapter two has a hotel night with a creature counting pennies, a barbershop suspect, a sleeping little man's name to overhear, a cellar with a secret room,","Chapter two has a barber with a curse, a hotel night with a creature counting pennies, a graveyard ambush, a little man's name to overhear, a cellar with a secret room,")
open(p,'w').write(s);print(len(re.search(r'claude:search" content="([^"]*)',s)[1]))
