p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ================= when something kills you, you're back to right before it happened
r("function save(){if(!S.ch2)return;run2={money:S.money,","const snap=()=>({money:S.money,")
r("nm:S.nm,hz:S.hz,wh:S.wh};if(!TST)try{localStorage.dlsRun=JSON.stringify(run2)}catch(e){}}","""nm:S.nm,hz:S.hz,wh:S.wh}),keep=()=>{if(!TST)try{localStorage.dlsRun=JSON.stringify(run2)}catch(e){}};
function save(){if(!S.ch2)return;run2=snap();keep()}
/* where you were standing the last time you had your hands free, and everything that was true right then */
let CK=null,ckOff=0;const cl0=o=>JSON.parse(JSON.stringify(o)),ckpt=(at={})=>{if(ckOff||S.demo||S.chase||S.yg||S.te||S.tw||S.dead||S.tail&&!S.tail.done||!S.ch2&&scn!=='sal'&&scn!=='cel')return;const o={ch2:S.ch2,scn,x:cam.x,z:cam.z,yaw:cam.yaw,...at};if(S.ch2)o.d=cl0(snap());else{o.f={};for(const k in S)if(typeof S[k]!=='object'&&typeof S[k]!=='function')o.f[k]=S[k];o.o=cl0({said:S.said,clue:S.clue,q:S.q,lg:S.lg})}
/* a step back from anything that would only set it off again */if(scn==='cel'&&(S.ev===5||S.ev===6)&&o.z<-1.6)Object.assign(o,{x:0,z:1.2,yaw:PI});if(scn==='sal'&&o.z<-4.7&&o.x>-3.6&&o.x<4.7)Object.assign(o,{x:0,z:1.6,yaw:PI});CK=o};
async function goBack(){const c=CK;if(!c)return S.ch2?resume():start();ckOff=1;if(c.ch2){run2=cl0(c.d);resume();keep();$('#fade').style.opacity=1;if(c.scn==='my')S.cur=S.cu?1:0;if(c.yard){yardAgain();ckOff=0;return}const me=run;await go(c.scn,c.x,c.z,c.yaw);if(run===me)ckOff=0;return}
start();Object.assign(S,c.f,cl0(c.o),{quiet:0,dead:0});scn=c.scn;Object.assign(rider,{J:null,x:0,y:-.02,z:-3.42,yaw:PI,pose:'sit',walk:0,hold:null,aR:[.85,1,.1],aL:[.85,1,.1],hp:0,lean:0,smile:.1,hide:scn==='sal'?0:1});if(S.door===2){S.dr=1;PE.cor.hide=1}if(scn==='cel')inCel();if(A.c)A.wg.gain.value=.03;Object.assign(pl,{x:c.x,z:c.z,yaw:c.yaw,pitch:0});Object.assign(cam,{x:c.x,z:c.z,y:1.62,yaw:c.yaw,pitch:0});hud();ckOff=0}""")
r("const cut=on=>{$('#g').classList.toggle('cut',on);if(on){mode='cut';","const cut=on=>{$('#g').classList.toggle('cut',on);if(on){if(mode==='play')ckpt();mode='cut';")
r("const again0=()=>{if(A.c)A.wg.gain.value=.12;S.ch2?resume():start()};","const again0=()=>{if(A.c)A.wg.gain.value=.12;void goBack()};")
r("f==='end'?'Play the last night again':e?'Go back to Mercy':f==='law'?'Sit back down with him':f==='siren'?'Back to the road':f==='face'&&S.tail?'Follow him again':S.ch2?'Back to the hotel job':'Start over';","f==='siren'?'Back to the road':f==='face'&&S.tail?'Follow him again':CK?'Go back to right before that':'Start over';if(CK&&f==='yard')CK.yard=1;")
r("f==='law'?()=>{$('#again').onclick=again0;if(A.c)A.wg.gain.value=.025;resume();$('#fade').style.opacity=1;go('cel',0,-8.6,PI)}:f==='siren'","f==='siren'")
# every hand at the table, so you don't lose what you'd won
r("async function hand(m){","async function hand(m){ckpt({x:2.6,z:3.7,yaw:PI});")
# the yard starts over from the counting, not from the walk out there
r("Object.assign(S,{yg:1,yn:0,yt:.7,yl:0,yw:0});cut(0);S.quiet=1;","yardGo();")
r("/* one, two, three. Twelve. Then he forgets, and looks around to see who made him forget */","""const yardGo=()=>{Object.assign(S,{yg:1,yn:0,yt:.7,yl:0,yw:0});cut(0);S.quiet=1};
function yardAgain(){S.pny=13;S.yo=0;S.quiet=1;osc.hide=1;if(A.c)A.wg.gain.value=.05;ROU={x:16.72,z:17.5,y:0,yaw:PI/2,lean:.35,R:[.5,.6,.2],L:[.5,.6,.2],jaw:0,hp:.1,hy:0,hr:0};crouch(1);Object.assign(cam,{x:22,y:1.14,z:17.5,yaw:-PI/2,pitch:-.06,roll:0,fov:62,sx:0,sy:0});yardGo();fade(0,1);cap('I can move while he\\'s counting. Not when he looks up.',0,6)}
/* one, two, three. Twelve. Then he forgets, and looks around to see who made him forget */""")
r("const toTitle=()=>{","const toTitle=()=>{CK=null;ckOff=0;")
r("$('#go').onclick=()=>{A.init();start()}","$('#go').onclick=()=>{A.init();CK=null;ckOff=0;start()}")
# ================= the deputy hasn't got the badge. The judge does
i=s.index("/* he gives it to you */");j=s.index("const canGive=()=>",i)
s=s[:i]+"""/* he knows who's got it */
await wait(.5);await q('Sheriff Dunn had a badge on him. It never came back with the horse.');await tween(.5,t=>p.hy=.7*t);await wait(.5);await tween(.4,t=>p.hy=.7*(1-t));await q('That man upstairs has it. I saw it in his hand.');await q('He sells things. Go buy it off him.');S.bk=1;save();
await q('The sheriff ran a medicine man out of town with that badge. Fella would\\'ve known all about your visage.');await q('I never did believe he left.');await back(.5);cut(0);cap('The judge has the sheriff\\'s badge.',0,5)}
"""+s[j:]
r("if(S.badge){await q(pick(['You still got it on you?'","if(S.bk&&!S.badge){await q('Has he still got it up there?',['I haven\\'t asked him yet']);await q('He\\'ll sell it to you. He\\'ll sell anything.');await back(.4);cut(0);return}\nif(S.badge){await q(pick(['You still got it on you?'")
r("SH=S.key?[]:['You got anything for sale?']","SH=S.key&&!(S.bk&&!S.badge)?[]:['You got anything for sale?']")
i=s.index("async function shop(){");j=s.index("/* things you hold up to look at */",i)
s=s[:i]+"""async function shop(){const p=rider,s0=p.smile;await tween(.8,t=>p.smile=lerp(s0,.7,t));await say(p.name,'People leave things behind.');
const sell=async(show,what,done,flag)=>{S.show=show;show==='badge'?A.bell():A.s('chain',.5,1.3);const i=await say('',what,['Buy it for $'+KEYP,'Never mind']);S.show=0;if(i!==0)return;if(S.money<KEYP){await say(p.name,'You\\'re short.');return}S.money-=KEYP;A.cash();hud();S[flag]=1;save();await say(p.name,done)};
if(S.bk&&!S.badge){await sell('badge','A sheriff\\'s badge. It\\'s still got some of the coat stuck in the pin.','He came a long way to meet me.','badge')}if(!S.key)await sell('key','A brass key, with the number filed off.','He stopped paying. Then he stopped coming out.','key');
await tween(.4,t=>p.smile=lerp(.7,s0,t));if(S.badge&&!S.bg){S.bg=1;save();cap('Mr. Sly isn\\'t going to like seeing this badge.',0,5)}}
"""+s[j:]
r("fc:0,","fc:0,bk:0,bg:0,");r("fc:S.fc,jl:S.jl","fc:S.fc,bk:S.bk,bg:S.bg,jl:S.jl")
# journal and thoughts to match
r("if(S.badge)return{d:'Deputy Hale gave me the sheriff\\'s badge.'};","if(S.badge)return{d:'I bought the sheriff\\'s badge off the judge.'};if(S.bk)return['The judge has Sheriff Dunn\\'s badge. Go upstairs and buy it off him.','The judge has the sheriff\\'s badge.'];")
r("Mr. Sly might have one, but he won\\'t talk to just anybody. Get the deputy to trust me.'","Mr. Sly might have one, but he won\\'t talk to just anybody.'+(S.bk?' That badge might help.':' The deputy might know how to get to him.')")
r("()=>S.hc&&!S.key&&!S.fin?'He sells things people left behind. Ask him what he\\'s got.':''","()=>S.fin?'':S.bk&&!S.badge?'He\\'s got the sheriff\\'s badge for sale.':S.hc&&!S.key?'He sells things people left behind. Ask him what he\\'s got.':''")
r("S.ev>=7||S.badge||!S.tr&&!S.sk?'':","S.ev>=7||S.badge||S.bk||!S.tr&&!S.sk?'':")
r("()=>S.tr>5||S.badge?['Sheriff","()=>S.tr>5||S.badge||S.bk?['Sheriff")
r(":!S.badge?S.key?'The deputy\\'s still shut up in that room.'",":!S.badge?S.key?S.bk?'The judge has the sheriff\\'s badge.':'The deputy\\'s still shut up in that room.'") if s.count(":!S.badge?S.key?'The deputy\\'s still shut up in that room.'") else r("S.key?'The deputy\\'s still shut up in that room.'","S.key?S.bk?'The judge has the sheriff\\'s badge.':'The deputy\\'s still shut up in that room.'")
r("['Mr. Sly and the badge',","['The sheriff\\'s badge','The deputy says the judge has it. Go buy it.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,bk:1},()=>go('room',-2,2.2,PI-.5)],\n['Mr. Sly and the badge',")
open(p,'w').write(s)
