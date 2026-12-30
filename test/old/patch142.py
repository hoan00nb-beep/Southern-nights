# v100: Mr. Sly buys secrets, the man in black comes for whoever you sold, and the ending where he's proud of you
p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
import re
for nm in ['SLYP','SLD','SLO','slS','slK','trusted','slSecret','dragOut','proudEnd','proud','slySell','slyTick','phDraw','slyPitch','slGone','SLYPAY']:
    assert not re.search(r'(?<![\w$.\'])'+nm+r'(?![\w$])\s*[=(]',s[600000:]),nm

# ---- it's kept with the rest of the game ----
rep("grunt:0,sat:0});","grunt:0,sat:0,sq:null});")
rep("hz:S.hz,wh:S.wh}),keep=","hz:S.hz,wh:S.wh,sq:S.sq?JSON.parse(JSON.stringify(S.sq)):null}),keep=")
rep("dq:{...d.dq}});if(!d.cv)","dq:{...d.dq},sq:d.sq?JSON.parse(JSON.stringify(d.sq)):null});if(!d.cv)")
rep(r"law:['Shot dead','There\'s a new sheriff in town.']}",r"law:['Shot dead','There\'s a new sheriff in town.'],proud:['The end','He was proud of you.']}")
rep(r"['hez',1,'Hezekiah','Said the little man\'s name to his face.',()=>S.rump===2&&S.nm!==1],",r"""['hez',1,'Hezekiah','Said the little man\'s name to his face.',()=>S.rump===2&&S.nm!==1],
['sell',1,'Informant','Sold Mr. Sly somebody\'s secret.',()=>S.sq&&Object.keys(S.sq.sold).length>0],
['wayout',1,'Bad for Business','Sold Mr. Sly the one secret he didn\'t want.',()=>S.sq&&S.sq.done],""")
rep(r"['slt',2,'Steady Hands','Cheated enough to get good at it.',()=>S.sleight>=3],",r"""['slt',2,'Steady Hands','Cheated enough to get good at it.',()=>S.sleight>=3],
['soldall',2,'Empty Chairs','Sold Mr. Sly everybody who trusted you.',()=>S.sq&&SLO.every(k=>S.sq.sold[k])],""")
rep(r"['shf',3,'New Sheriff in Town','Lost at dice to the wrong man.',()=>AX.law],",r"""['shf',3,'New Sheriff in Town','Lost at dice to the wrong man.',()=>AX.law],
['proud',3,'A Better Fit','Wore his hat.',()=>AX.proud],""")

# ---- the new code ----
NEW=r"""/* ============ Mr. Sly buys secrets ============
   S.sq: on (he's made the offer), sec (who's told you theirs), sold (who you sold), take (who the man in black is coming for), seen (you've watched him do it once), done (you sold him the one about the doctor) */
const SLO=['abel','pell','cobb','dol','tul','rec'],slS=()=>S.sq||(S.sq={sec:{},sold:{}}),trusted=()=>S.ros===1||S.sv>0||S.lmp===3,SLYPAY=40,
slK=p=>p===MP[0]?'abel':p===MP[1]?'pell':p===MP[2]?'cobb':p===PE.dol?'dol':p===PE.tul?'tul':p===rec?'rec':'',slGone=k=>!!(S.sq&&S.sq.sold[k]&&S.sq.take!==k),
/* everybody's secret. s: what they tell you once they trust you. tell: what you say to Mr. Sly. r: what he says back. gone: what's left where they were */
SLYP={
abel:{p:()=>MP[0],o:'Abel Finch',sk:'dig',he:'He',s:['You\'re all right, mister. I had you wrong.','We never buried my brother. I carried that box, and it was too light.','He comes to my window some nights. I let him in.'],tell:'I tell him about Abel\'s brother, and the box that was too light.',r:'The Finch boy. And him with such an honest face.',gone:['Look at his glass','Abel only had the one. It\'s still half full.']},
pell:{p:()=>MP[1],o:'Mrs. Pell',sk:'count',he:'She',s:['You\'ve been kind, dear. Kinder than this town deserves.','My husband never went out to see about a horse. I sent him.','I told him there was something at the south gate he ought to look at. I knew what it was.'],tell:'I tell him who sent Mr. Pell out to the south gate.',r:'The schoolteacher. I always did wonder about that horse.',gone:['Look at the empty chair','Her shawl\'s still on the back of it.']},
cobb:{p:()=>MP[2],o:'Cobb',sk:'hand',he:'He',s:['I had you wrong. I don\'t say that often.','I didn\'t buy the ticket that got me here. The man who bought it is nine mile up the line, under the gravel.','I\'ve been answering to his name ever since.'],tell:'I tell him Cobb isn\'t Cobb, and where the real one is.',r:'So Cobb isn\'t Cobb. I know a customer who pays extra for that kind.',gone:['Look where he stood','There\'s a rail ticket on the floor. It\'s been folded and unfolded a hundred times.']},
dol:{p:()=>PE.dol,o:'Dolores Vane',sk:'dol',he:'She',s:['You\'re not as crooked as you deal, honey.','I ran that table before you did. I\'ve still got the marked deck sewn into my skirt.','Every man I cleaned out with it is in that graveyard.'],tell:'I tell him about Dolores and the marked deck.',r:'Dolores. She took sixty dollars off me once. This squares it.',gone:['Look at the empty chair','A deck of cards, squared up neat. Nobody\'s touched it.']},
tul:{p:()=>PE.tul,o:'Tully Crane',sk:'tul',he:'He',s:['You\'ve got a better face than I gave you credit for.','I read that fella\'s face the night he came in. Just the once.','I saw what he\'s afraid of. I haven\'t said it out loud, and I\'m not going to.'],tell:'I tell him what Tully read in the face of the man upstairs.',r:'He read him? And kept it? Oh, that one\'s worth real money.',gone:['Look at the empty chair','His hat\'s on the table, brim down.']},
rec:{p:()=>rec,o:'The woman at the hotel desk',sk:'',he:'She',s:['You\'ve done some good here. I didn\'t think you would.','I\'ve got a key to every room in this hotel but his.','I\'ve stood outside that door with a can of lamp oil more nights than I\'d like to say.'],tell:'I tell him about the hotel woman and the lamp oil.',r:'Lamp oil. Under his own roof. He\'ll want to hear that tonight.',gone:['Look behind the desk','Her chair\'s pushed back. The lamp oil\'s gone off the shelf.']}};
/* they only say it once, and only to somebody who's done right by somebody */
async function slSecret(p,k){if(!k||S.fin||S.nm===1||!trusted())return 0;const s=S.sq,d=SLYP[k];if(s&&(s.sec[k]||s.sold[k]))return 0;if(d.sk&&!(S.said[d.sk]>=1))return 0;const q=slS();p.known=1;for(const l of d.s)await say(p.name,l);q.sec[k]=1;save();cap(q.on&&!q.done&&!S.ev?'Mr. Sly would pay for that.':'I\'ll remember that.',0,4);return 1}
async function slyPitch(p,q){slS().on=1;const s0=p.smile;await tween(.5,t=>p.smile=lerp(s0,.75,t));await q('Before you go, Sheriff. I buy things down here.');await q('Everybody in Mercy is sitting on something they\'d rather keep. Bring me what it is and I\'ll pay you for it.');await q('They won\'t hand it to a stranger. Do somebody a good turn first. Word gets around.');save()}
/* what you've got that he'd pay for. The one about the doctor is the one that ends it */
async function slySell(p,q,good){const s=S.sq;if(!s||!s.on||s.done||S.ev>=1)return 0;const D=S.pk&&!S.aq.good,K=SLO.filter(k=>s.sec[k]&&!s.sold[k]),IT=[...K.map(k=>[SLYP[k].o,k]),...(D?[['What I saw at the doctor\'s window','']]:[])];if(!IT.length)return 0;
/* three at a time, so it fits on a phone */
let pg=0,it;const ask=Object.keys(s.sold).length?'Who else have you got for me?':'You\'ve brought me something. I can tell.';while(1){const P=IT.slice(pg*3,pg*3+3),more=IT.length>3,O=[...P.map(x=>x[0]),...(more?['Somebody else']:[]),'Not yet'],i=await q(ask,O);if(i===O.length-1){await q('Don\'t sit on it too long. Secrets spoil.');return 1}if(more&&i===P.length){pg=(pg+1)%Math.ceil(IT.length/3);continue}it=P[i];break}
if(!it[1]){await good();return 1}
const k=it[1],d=SLYP[k],s0=p.smile;await say('',d.tell);await tween(.6,t=>p.smile=lerp(s0,.8,t));await q(d.r);S.money+=SLYPAY;A.cash();hud();s.sold[k]=1;if(!s.seen&&!s.take&&k!=='rec')s.take=k;save();await q('That\'ll do. For now.');await tween(.4,t=>p.smile=lerp(.8,s0,t));return 1}
/* once they're gone, they stay gone */
function slyTick(){const s=S.sq;if(!s)return;for(const k in s.sold){if(k===s.take)continue;const p=SLYP[k]&&SLYP[k].p();if(p&&!p.hide)p.hide=1}}
/* where he walks to, where they try to go, where he catches them, the way out, and where you watch it from */
const SLD={abel:{a:[[1,4.2],[1,-.3],[2.4,-2.55]],f:[3.95,-3.35],g:[2.95,-2.95],x:[[1.6,-1.6],[1,3.8],[0,6.95]],c:[4.6,-.3]},
pell:{a:[[-2.4,6.1],[-5.5,6.35]],f:[-7.1,6.0],g:[-5.85,6.2],x:[[-5.2,6.4],[-2.2,6.25],[0,6.95]],c:[-3.4,3.2]},
cobb:{a:[[2,6.05],[3.65,5.95]],f:[5.35,5.35],g:[4.2,5.8],x:[[3.3,6.1],[1.5,6.3],[0,6.95]],c:[1.9,3.6]},
dol:{a:[[-1.2,4.4],[-2.9,1.5],[-3.5,.6]],f:[-5.3,.2],g:[-4.1,.1],x:[[-3,1.2],[-1.2,4.4],[0,6.95]],c:[-2.3,-1.8]},
tul:{a:[[1,4.2],[1,.3],[4.75,-1.6]],f:[6.5,-2.5],g:[5.35,-2.35],x:[[4.4,-1.2],[1.1,.4],[1,4],[0,6.95]],c:[3.7,1.4]}};
/* the first one you sell, you get to watch. He walks up slow. They get as far as one step */
async function dragOut(){const me=run,s=S.sq,k=s.take,D=SLD[k],d=SLYP[k],v=d&&d.p(),j=rider,tall=innerHeight>innerWidth,F=f=>tall?f+12:f,P0={x:cam.x,z:cam.z,yaw:cam.yaw};if(!D||!v||v.hide){s.take=0;s.seen=1;save();cut(0);return}
S.quiet=1;const trk=k=>()=>{const a=aim(cam,[lerp(j.x,v.x,.3),1.28,lerp(j.z,v.z,.3)]);cam.yaw+=angd(cam.yaw,a.yaw)*k;cam.pitch+=(a.pitch-cam.pitch)*k},oth=[MP[0],MP[1],MP[2],MP[4],PE.dol,PE.tul].filter(p=>p!==v&&!p.hide).map(p=>[p,p.hp||0,p.stare,p.look]),c={x:D.c[0],y:1.56,z:D.c[1]},v0={x:v.x,z:v.z,yaw:v.yaw,pose:v.pose,stare:v.stare,look:v.look,hp:v.hp||0};
Object.assign(j,{J:null,hide:0,x:0,z:6.75,y:0,yaw:PI,pose:'stand',walk:0,hy:0,hp:.05,hr:0,lean:.06,mo:0,gape:0,smile:.1,stare:0,look:null,still:1,tip:0,fl:null,...LANT([.35,.5,.12]),aL:null});
await fade(1,.4);if(run!==me)return;Object.assign(cam,{...c,...aim(c,[0,1.55,6.6]),fov:F(54),roll:0,sx:0,sy:0});A.door('swing');A.drone(.3,1.5);await fade(0,.7);
/* nobody looks */
void tween(.9,t=>{for(const[p,h]of oth){p.stare=0;p.look=null;p.hp=lerp(h,.4,t)}});await wait(1.3);j.look=[v.x,1.5,v.z];await walkP(j,D.a,1.15,trk(.07));if(run!==me)return;
/* he looks down at them, and they look up */
v.stare=0;v.look=null;await tween(.7,t=>{j.hr=.14*t;j.smile=lerp(.1,.7,t);j.hp=.05+.2*t;trk(.07)()});void camTo(.9,{fov:F(46)});await wait(.5);v.look=[j.x,1.95,j.z];await wait(1.3);
/* up, and away from him */
v.look=null;if(v.pose==='sit'){A.s('wood1',.5,1.1);await tween(.3,t=>{v.y=.3*t*v.h;v.lean=.3*sin(t*PI)});Object.assign(v,{pose:'stand',y:0,lean:0})}
void walkP(v,[D.f],2.6);await wait(.16);j.still=0;{const l0=j.lean;void tween(.4,t=>{j.lean=lerp(l0,.38,t);j.smile=lerp(.7,1.3,t)})}await walkP(j,[D.g],2.9);if(run!==me)return;
const col=()=>{const h=headPos(v);return[h[0]-sin(v.yaw)*.11,h[1]-.3,h[2]-cos(v.yaw)*.11]},hold=()=>{j.aL=[...rch(j,col(),1,.45),0,0,1,0]};
{const a0=arm8(j.aL||REST);await tween(.16,t=>{const b=arm8([...rch(j,col(),1,.45),0,0,1,0]);j.aL=a0.map((x,i)=>lerp(x,b[i],t))},t=>t)}
A.hit('grab',1.2);rumble(260,.9,.3);v.walk=0;const CL=[1.25,2.3,.15,0,0,0,1,0];await tween(.3,t=>{v.lean=-.2*t;v.aR=CL.map(x=>x*t);v.aL=CL.map(x=>x*t);hold();shake=calm?0:.012*(1-t)});shake=0;
await tween(1.1,t=>{v.hr=calm?0:.1*sin(tm*19);j.lean=lerp(.38,.12,t);hold();trk(.08)()});
/* out the way he came in, and they come along behind */
const H=[[v.x,v.z]],at=L=>{let n=0;for(let i=H.length-1;i>0;i--){const a=H[i],b=H[i-1],l=hypot(a[0]-b[0],a[1]-b[1]);if(n+l>=L){const u=(L-n)/(l||1);return[lerp(a[0],b[0],u),lerp(a[1],b[1],u)]}n+=l}return H[0]};let sc=0;
await walkP(j,D.x,1.25,()=>{H.push([j.x,j.z]);const q=at(.8);v.x+=(q[0]-v.x)*.3;v.z+=(q[1]-v.z)*.3;v.yaw+=angd(v.yaw,atan2(v.x-j.x,v.z-j.z))*.2;v.walk=1;v.ph-=dtNow*9;v.lean=-.3;v.hr=calm?0:.1*sin(tm*17);v.aR=CL.map((x,i)=>i===0?x+.12*sin(tm*11):x);v.aL=CL.map((x,i)=>i===0?x-.12*sin(tm*11):x);hold();trk(.08)();if((sc+=dtNow)>.5){sc=0;A.n(.5,.3,520,150)}});if(run!==me)return;
j.hide=1;v.hide=1;j.aL=null;j.still=0;A.door('swing');Object.assign(v,{...v0,y:0,walk:0,lean:0,hr:0,aR:null,aL:null});s.take=0;s.seen=1;save();await wait(1);A.drone(.06,2);
/* and everybody's glass is very interesting */
if(oth[0]){await camTo(1.8,{...aim(cam,headPos(oth[0][0])),fov:F(30)});await wait(1.2)}await say('','Nobody in the room looked up.');
for(const[p,h,st,lk]of oth){p.hp=h;p.stare=st;p.look=lk}await fade(1,.5);if(run!==me)return;Object.assign(cam,{...P0,y:1.62,pitch:0,fov:62,sx:0,sy:0,roll:0});S.quiet=0;await fade(0,.6);cut(0);cap(d.he+' told me that because '+d.he.toLowerCase()+' trusted me.',0,5)}
/* ============ the ending where he's proud of you ============ */
const proud=()=>S.ros===2&&S.conf&&S.rump===2&&S.rip&&S.ev>=7&&!!S.sq&&SLO.every(k=>S.sq.sold[k]);
function phDraw(){const h=S.ph;if(h.on){h.x=cam.x;h.z=cam.z;h.y=cam.y+.15}draw(MS.parson,'wool',mul(T(h.x,h.y,h.z),RY(h.yaw),RX(h.rx),Sc(1.02,.9,1.05)),rider.hatc||[.09,.085,.09],h.on?.1:0)}
async function proudEnd(){const me=run,p=rider,q=(t,o)=>say(p.name,t,o);S.quiet=1;const s0=p.smile;
/* it starts the way it always does */
await tween(2.2,t=>{p.smile=lerp(s0,1.6,t);p.mo=.6*t;p.hr=.22*t;track(p,.2)()});await wait(.9);A.s('settle',.9,.8);p.look=null;const gx=p.x,gz=p.z;tween(1.6,t=>p.hr=.22*(1-t));
await tween(1.6,t=>{p.pose='stand';p.y=lerp(-.1,.04,t);p.lean=.12*t+.3*sin(t*PI);const e=ease(clamp(t*1.5-.3));p.x=gx+.3*e*sin(p.yaw);p.z=gz+.3*e*cos(p.yaw);track(p,.2)()});await wait(.5);
{const a=[p.x,p.z],d=hypot(cam.x-p.x,cam.z-p.z),k=max(0,1-1/d);await walkP(p,[[lerp(a[0],cam.x,k),lerp(a[1],cam.z,k)]],1.1,track(p,.2))}A.drone(.45,.6);
await tween(.75,t=>{p.aL=[lerp(.3,1.62,t),lerp(.6,.12,t),-.12,0,.2,0,0];p.lean=lerp(.12,.3,t);track(p,.2)()});await wait(1.2);if(run!==me)return;
/* and then it stops */
A.drone(.08,2.5);await tween(1.9,t=>{p.smile=lerp(1.6,.2,t);p.mo=.6*(1-t);p.aL=[lerp(1.62,.3,t),lerp(.12,.5,t),-.12*(1-t),0,.2*(1-t),0,0];p.lean=lerp(.3,.1,t);track(p,.2)()});p.aL=null;await wait(1.3);
/* his hat */
{const top=()=>xf(bodyM(p).hd,[-.12,p.f.ry*.55,.12]),a0=arm8(p.aR||REST);await tween(.9,t=>{const b=arm8(reach(p,top()));p.aR=a0.map((x,i)=>lerp(x,b[i],t));track(p,.2)()})}await wait(.35);
const h0=xf(bodyM(p).hd,[0,p.f.ry*.52,-.01]),h1=[cam.x,cam.y+.15,cam.z],f0=cam.fov;p.hat=null;S.ph={x:h0[0],y:h0[1],z:h0[2],yaw:p.yaw,rx:-.06};A.n(.2,.25,900,300,'bandpass');
await tween(2.8,t=>{const e=ease(t),h=S.ph;h.x=lerp(h0[0],h1[0],e);h.z=lerp(h0[2],h1[2],e);h.y=lerp(h0[1],h1[1],e)+.14*sin(e*PI);h.rx=-.06*(1-e);const u=norm([p.x-h.x,0,p.z-h.z]);p.aR=reach(p,[h.x+u[0]*.17,h.y+.02,h.z+u[2]*.17]);p.lean=lerp(.1,.3,e);cam.fov=lerp(f0,54,e);track(p,.2)()},t=>t);if(run!==me)return;
S.ph.on=1;A.s('settle',.4,1.3);await wait(.5);{const a0=arm8(p.aR),x0=p.x,z0=p.z,d=hypot(cam.x-p.x,cam.z-p.z)||1,ux=(p.x-cam.x)/d,uz=(p.z-cam.z)/d;p.walk=1;await tween(2.4,t=>{const u=min(1,t*2);p.aR=a0.map((x,i)=>lerp(x,REST[i],u));p.lean=lerp(.3,.06,u);p.x=x0+ux*1.6*t;p.z=z0+uz*1.6*t;p.ph-=dtNow*4.5;track(p,.2)()});p.walk=0}p.aR=null;await wait(.9);
await q('This fits you better than it does me.');await wait(1);await tween(2.2,t=>{p.smile=lerp(.2,1.1,t);p.hr=.16*t;track(p,.2)()});
await q('I have tempted far greater men than you. I never had to tempt you at all.');await wait(1.5);if(run!==me)return;
A.t(1180,3.4,.05,'sine',1240);await tween(3.2,t=>{p.smile=lerp(1.1,2,t);p.mo=.5*t;cam.fov=lerp(54,46,t);track(p,.2)()});await wait(1);$('#fade').style.opacity=1;A.hit('out',1.1);await wait(2.4);S.ph=null;if(run===me)over('proud')}
"""
rep("async function cutTalk(){",NEW+"async function cutTalk(){")

# ---- the people: one new thing to say, once they trust you ----
rep(r"if(S.debt&&m===MP[4]){m.known=1;await say(m.name,'Not in here. Too many ears.')",r"if(await slSecret(m,slK(m))){m.yaw=y0;m.stare=0;await back(.35);cut(0);return}"+"\n"+r"if(S.debt&&m===MP[4]){m.known=1;await say(m.name,'Not in here. Too many ears.')")
rep("await faceUp(p,.45,1.1);await tellNext(p,k,t);await back(.35);cut(0)}","await faceUp(p,.45,1.1);if(!await slSecret(p,slK(p)))await tellNext(p,k,t);await back(.35);cut(0)}")
rep(r"return q(!S.ros?'I lock the front at dark.'",r"if(await slSecret(rec,'rec'))return;return q(!S.ros?'I lock the front at dark.'")
# ---- where they were ----
rep(r"{x:-4.6,z:1.6,y:1,r:2.2,l:()=>'Talk to her',f:dolores},{x:5.9,z:-.9,y:1,r:2.2,l:()=>'Talk to him',f:tully},",
r"{x:-4.6,z:1.6,y:1,r:2.2,l:()=>'Talk to her',on:()=>!PE.dol.hide,f:dolores},{x:5.9,z:-.9,y:1,r:2.2,l:()=>'Talk to him',on:()=>!PE.tul.hide,f:tully},...[['abel',3.25,-3.6],['pell',-6.35,5.45],['cobb',4.7,5.75],['dol',-4.6,1.4],['tul',5.9,-1.1]].map(([k,x,z])=>({x,z,y:1,r:1.9,l:()=>SLYP[k].gone[0],on:()=>slGone(k),f:()=>note(SLYP[k].gone[1])})),")
rep(r"{x:-5.6,z:-2,r:1.8,l:()=>'Check the clock'",r"{x:-1.6,z:-3,r:2.2,l:()=>SLYP.rec.gone[0],on:()=>slGone('rec')&&S.hc,f:()=>note(SLYP.rec.gone[1])},{x:-5.6,z:-2,r:1.8,l:()=>'Check the clock'")
rep(r"async function table(){if(S.nm===1)return note('They all looked up at me like I had the wrong house.');",r"async function table(){if(S.nm===1)return note('They all looked up at me like I had the wrong house.');if(S.ch2&&MP.every((m,i)=>i>2||m.hide||slGone(slK(m))))return note('There\'s nobody left to deal to.');")

# ---- Mr. Sly ----
rep(r"DQ2=S.pk&&!S.aq.good?['What about the doctor?']:[]",r"DQ2=S.pk&&!S.aq.good&&!(S.sq&&S.sq.done)?['What about the doctor?']:[]")
rep(r"good=async()=>{S.aq.good=1;await q('The good doctor is always busy. Leave him be.');if(!S.ev)S.ev=1;save()}",
r"good=async()=>{S.aq.good=1;const on=S.sq&&S.sq.on&&S.bs,s0=p.smile;/* if you're in business with him, it's one more thing you're selling. It's the only one he won't pay for */if(on){await say('','I tell him what I saw through the doctor\'s back window.');await tween(.6,t=>{p.smile=lerp(s0,0,t);p.cig=t});await wait(1.2)}await q('The good doctor is always busy. Leave him be.');if(on){await tween(.5,t=>p.cig=1-t);p.cig=0;await q('I believe we\'re done doing business, Sheriff.');S.sq.done=1}if(!S.ev)S.ev=1;save()}")
rep("while(1){const L=[];if(BQ.length&&!S.bsl)L.push([BQ[0],'but']);","if(await slySell(p,q,good))first=0;\nwhile(1){const L=[];if(BQ.length&&!S.bsl)L.push([BQ[0],'but']);")
rep("if(k==='play'){if(await slyStake(p,q))return;break}}\nreturn done()}","if(k==='play'){if(await slyStake(p,q))return;break}}\nif(S.bs&&!S.ev&&!(S.sq&&S.sq.on)){await slyPitch(p,q);return done('He buys secrets.')}return done()}")
# ---- he comes for them when you walk back in ----
rep("return docLamp();cut(0);if(t)cap(t,0,4)}","return docLamp();if(to==='sal'&&S.sq&&S.sq.take&&!S.fin&&S.nm!==1)return dragOut();cut(0);if(t)cap(t,0,4)}")
rep("dtNow=dt;tm+=dt;sleepTick(dt);","dtNow=dt;tm+=dt;sleepTick(dt);slyTick();")
rep("if(S.show)showDraw()}","if(S.ph)phDraw();if(S.show)showDraw()}")
# ---- and the last night ----
rep("await grab();await buried('end')}","if(proud())return proudEnd();await grab();await buried('end')}")
# ---- the journal ----
rep("const jWho=k=>k==='osc'?","const jWho=k=>k==='sq'?'sly':k==='osc'?")
rep("\n['dep','The locked room',()=>{",r"""
['sq','Mr. Sly buys secrets',()=>{const q=S.sq;if(!q||!q.on||S.ev>=7)return null;const n=Object.keys(q.sold).length,m=n===1?'one secret':n+' secrets';if(q.done)return{d:n?'I sold Mr. Sly '+m+'. Then I sold him what I saw at the doctor\'s window, and he quit buying.':'I told Mr. Sly what I saw at the doctor\'s window. He quit buying.'};if(S.ev)return null;
return{d:(n?'I\'ve sold Mr. Sly '+m+'. He wants more. ':'Mr. Sly pays for secrets. ')+(trusted()?'Folks in the saloon might tell me theirs now, and the woman at the hotel desk.':'Nobody\'s going to tell me theirs until I do somebody a good turn.')}}],
['dep','The locked room',()=>{""")
# ---- two places to skip to ----
rep("return comeTo()}]","""return comeTo()}],
['Mr. Sly buys secrets','Everybody\\'s told you theirs. He\\'s in the cellar.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bs:1,lmp:3,sq:{on:1,sec:{abel:1,pell:1,cobb:1,dol:1,tul:1,rec:1},sold:{}}},()=>go('cel',0,1.6,PI)],
['The proud ending','You sold every one of them. He\\'s waiting upstairs.',{...DONE,ros:2,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,badge:1,bs:1,rump:2,jn:1,board:1,cab:1,conf:1,rip:2,pk:1,el:3,ev:7,lmp:3,fin:1,fc:1,sq:{on:1,done:1,seen:1,sec:{},sold:{abel:1,pell:1,cobb:1,dol:1,tul:1,rec:1}}},()=>go('room',-2,2.2,PI-.5).then(()=>report())]""")
rep(r"[39,'Say his name to his face']]]];",r"[39,'Say his name to his face']]],['Mr. Sly\'s offer',[[41,'Sell Mr. Sly a secret'],[42,'The ending where he\'s proud of you']]]];")
open(p,'w').write(s);print('p142 ok')
