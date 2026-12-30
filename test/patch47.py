import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
FL="key:0,tr:0,badge:0,pot:0,sv:0,show:0,"
r("fire:null,lan:null,burnt:null,",FL+"fire:null,lan:null,burnt:null,")
r("od:S.od,fin:S.fin,doc:S.doc,","od:S.od,fin:S.fin,key:S.key,tr:S.tr,badge:S.badge,pot:S.pot,sv:S.sv,doc:S.doc,")
# ---- his own face
r("const FC={dol:F(","const FC={own:F('#c08a62','#3a2413',{brow:.3,nose:1.15,chin:.75,taper:.95,gaunt:.15,stash:1,rx:.119}),dol:F(")
r("const SEAM=Array.from(","""/* who he was before he was Nobody. Change the name here */
const EN='Emmett Rowe';
const ownFace=k=>{const n=MP[4],a=n.b0=n.b0||{coat:n.coat,pants:n.pants,shirt:n.shirt,acc:n.acc,h:n.h,w:n.w,hs:n.hs,limb:n.limb,name:n.name,short:n.short};Object.assign(n,a,{f:n.f0,seam:1,sk:null,J:null});if(k)Object.assign(n,{f:FC.own,seam:0,coat:[.44,.3,.2],pants:[.25,.27,.34],shirt:[.72,.66,.54],acc:[['susp',[.24,.15,.1]],['kerch',[.52,.2,.14]]],h:1.02,w:1,hs:1.12,limb:1});if(k>1)n.name=EN,n.short='Emmett'};
const SEAM=Array.from(""")
r("MP[4].f=MP[4].f0;MP[4].seam=1;","ownFace(0);")
r("if(S.conf)MP[4].hide=1;","if(S.conf)MP[4].hide=1;if(S.sv)ownFace(S.sv);")
r("if(n!==S.mark&&!n.hide&&!(n.walk>0))n.aR=","if(n!==S.mark&&!n.hide&&!S.sv&&!(n.walk>0))n.aR=")
# ---- the deputy moves upstairs
r("Object.assign(S,{ch2:1,quiet:0,mark:null});","Object.assign(S,{ch2:1,quiet:0,mark:null});MP[3].hide=1;/* the deputy's locked himself in upstairs */")
r("if(to==='doc')asDoc();","if(S.ch2)Object.assign(MP[3],{J:null,hide:to==='dep'?0:1,x:.25,z:-.9,y:0,yaw:.12,pose:'sit',stare:1,look:null,hold:S.badge?null:'gun',aR:S.badge?null:[1.32,.22,-.05],aL:null,lean:.05,hp:0,hr:0,hy:0,smile:0});if(to==='doc')asDoc();")
r("lob:'Nobody at the desk. The ledger\\'s open.'};","lob:'Nobody at the desk. The ledger\\'s open.',dep:'His hat\\'s still here.'};")
r("doc:'hotel',bsh:'barber'","doc:'hotel',dep:'hotel',bsh:'barber'")
r("if(/sal|bsh|hall|doc|cel/.test(scn))for(const p of scn==='sal'?Object.values(PE):","if(/sal|bsh|hall|doc|cel|dep/.test(scn))for(const p of scn==='sal'?Object.values(PE):scn==='dep'?[MP[3]]:")
r(":S.chase?[MP[4]]:[osc,rec,real,kell,PE.cor])]",":S.chase?[MP[4]]:scn==='dep'?[MP[3]]:[osc,rec,real,kell,PE.cor])]")
r("my:S.nt?[[.25,.29,.42]","dep:[[.68,.56,.45],[.46,.36,.3],[.07,.05,.035],.03],my:S.nt?[[.25,.29,.42]")
r("if(scn==='room')li.push(","if(scn==='dep')li.push([-1.75,1.25,-1.5,4.6,1.6*fl,1.15*fl,.6*fl],[1.3,1.7,.6,3.4,.62,.48,.36]);\nif(scn==='room')li.push(")
r("if(scn==='room'){person(rider);","if(scn==='dep')person(MP[3]);if(scn==='room'){person(rider);")
r("\n}\nlet mOn=0;","\nif(S.show)showDraw()}\nlet mOn=0;")
r("SC.room=scene((G,sign,col)=>{","""tex('want',64,80,(x,w,h)=>{fill(x,'#c9b88c',w,h);spk(x,w,h,300,.3);x.fillStyle='#2a1a12';x.textAlign='center';x.font='bold 13px Georgia,serif';x.fillText('WANTED',32,14);x.strokeStyle='#2a1a12';x.lineWidth=1.5;x.strokeRect(10,19,44,46);x.fillStyle='#8c7a58';x.fillRect(11,20,42,44);x.fillStyle='#d8caa2';x.beginPath();x.ellipse(32,42,12,17,0,0,7);x.fill();x.fillStyle='#1c100c';x.fillRect(13,25,38,4);x.fillRect(22,20,20,6);x.strokeStyle='#7a1410';x.lineWidth=2.4;x.beginPath();x.moveTo(20,43);x.quadraticCurveTo(32,63,44,43);x.stroke();x.fillStyle='#2a1a12';for(let i=0;i<2;i++)x.fillRect(12,69+i*5,40-i*12,2)},false);
/* the deputy's room. He hasn't been out of it in a while */
SC.dep=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),C=G('cloth'),P=G('want'),d=[.24,.14,.1];w.quad([-2.6,0,2.6],[2.6,0,2.6],[2.6,0,-2.6],[-2.6,0,-2.6],[.36,.25,.18],5,5);w.quad([-2.6,2.7,-2.6],[2.6,2.7,-2.6],[2.6,2.7,2.6],[-2.6,2.7,2.6],[.22,.17,.14],5,5);roomWalls(G,[[-2.6,-2.6,2.6,-2.6],[2.6,-2.6,2.6,2.6],[2.6,2.6,-2.6,2.6],[-2.6,2.6,-2.6,-2.6]],2.7,[.5,.46,.36]);
/* window, boarded, with a gap left at the bottom */
w.box(.9,.9,-2.57,1.4,1.5,.08,d);G('dusk').quad([.3,1,-2.52],[1.5,1,-2.52],[1.5,2.3,-2.52],[.3,2.3,-2.52]);for(let i=0;i<4;i++)at(mul(T(.9,1.32+i*.29,-2.44),RZ([.05,-.07,.03,-.04][i])),()=>w.box(0,0,0,1.62,.21,.04,[.44,.3,.2],1));
/* the drawings */
for(const[x,y,a]of[[-2.1,1.5,.05],[-1.55,1.72,-.06],[-1.0,1.42,.03],[-1.6,1.12,.08],[-2.15,2.05,-.04],[-.95,1.98,.07]])at(mul(T(x,y,-2.56),RZ(a)),()=>P.quad([-.21,-.26,0],[.21,-.26,0],[.21,.26,0],[-.21,.26,0]));
/* bed, stood up on its side against the wall by the door */
w.box(2.3,0,.3,.34,1.25,2.2,[.3,.18,.12],1);C.box(2.1,.1,.3,.12,1.1,2.05,[.66,.6,.5],2);col(2,2.6,-.85,1.45);
/* table: a lamp, plates, a box of shells */
w.box(-1.9,.68,-1.6,1.1,.07,.8,d,1);for(const q of[-1,1])for(const z of[-1.9,-1.3])w.box(-1.9+q*.45,0,z,.07,.68,.07,d);col(-2.5,-1.3,-2.1,-1.15);at(T(-1.75,.75,-1.75),()=>{W.lathe([[.08,0],[.05,.05],[.025,.08],[.025,.18]],9,[.6,.46,.2]);W.lathe([[.035,.18],[.055,.25],[.02,.36]],8,[2.4,1.9,1])});for(let i=0;i<4;i++)at(T(-2.15,.75+i*.022,-1.45),()=>W.lathe([[.001,.004],[.1,.006],[.13,.02]],10,[.8,.79,.72]));W.box(-1.55,.75,-1.42,.16,.06,.1,[.55,.42,.2]);
/* his chair, and the hook with the sheriff's hat and coat on it */
w.box(.25,0,-1,.55,.46,.5,d,1);w.box(.25,.46,-1.24,.55,.62,.06,d);col(-.05,.55,-1.3,-.7);w.box(-2.55,1.72,.7,.06,.08,.9,d);C.box(-2.46,.72,.95,.12,1,.42,[.27,.21,.17],2);at(mul(T(-2.42,1.76,.45),RZ(-.35)),()=>{W.lathe([[.001,.02],[.23,.0],[.24,.015],[.13,.03],[.12,.15],[.001,.17]],12,[.45,.43,.4])});
w.box(-1.1,0,2.57,1.15,2.3,.07,d);w.box(-1.1,.03,2.53,.92,2.17,.05,[.3,.17,.12],1.4);W.box(-.76,1.05,2.49,.06,.06,.06,[.85,.66,.3]);C.box(-1.1,.01,2.4,1,.05,.16,[.4,.3,.24],1);col(-4,-2.6,-4,4);col(2.6,4,-4,4);col(-4,4,-4,-2.6);col(-4,4,2.6,4)});
SC.room=scene((G,sign,col)=>{""")
# ---- hall door
r("{x:1.25,z:.4,r:1.4,l:()=>'Try the door',f:()=>{A.lock();note('Locked.')}}","{x:1.25,z:.4,r:1.4,l:()=>S.key?S.tr||S.sk?'Go in':'Use the key':'Try the door',f:()=>{if(S.key){const f=!S.sk&&!S.tr&&!S.fin;S.sk=1;return go('dep',-1.1,1.75,PI-.45).then(()=>f?depTalk():0)}A.lock();note(S.ch2&&!S.fin?'Locked. Somebody on the other side just stopped breathing.':'Locked.')}}")
r("room:[{x:-2,z:2.95,r:1.5,l:()=>'Leave'","dep:[{x:-1.1,z:2.5,r:1.4,l:()=>'Leave',f:()=>go('hall',.35,.4,PI)},{x:.25,z:-.9,r:2.3,l:()=>'Talk to the deputy',on:()=>!MP[3].hide,f:depTalk},{x:-1.55,z:-2.5,y:1.5,r:1.7,l:()=>'Look at the drawings',f:()=>note('He drew them himself. It\\'s the same man on every one, and he can\\'t get the smile right.')},{x:-2.5,z:.6,y:1.5,r:1.6,l:()=>'Look at the hat',f:()=>note('A gray hat. It\\'s a size too big for the deputy.')},{x:.9,z:-2.5,y:1.2,r:1.6,l:()=>'Look through the boards',f:()=>note('He left a gap at the bottom. You can see the whole south road from here.')}],\nroom:[{x:-2,z:2.95,r:1.5,l:()=>'Leave'")
# ---- goals: only where they'd cross your mind
r("room:()=>'',doc:()=>S.doc?out","room:()=>'',dep:()=>'',doc:()=>S.doc?out")
r("const out=S.debt&&!S.conf?","if(scn==='hall'&&S.hc&&(S.slept||!S.pen)&&S.key&&!S.tr&&!S.sk)return'This key goes to the room across from mine.';\nif(S.badge&&!S.pot&&scn==='cel')return'I wonder what he\\'d do if he saw this badge.';\nif(S.pot===1&&scn==='sal'&&!S.debt&&S.rump<2)return'I know somebody who could use a new face.';\nconst out=S.debt&&!S.conf?")
r(":!S.debt?'That little man in the saloon keeps mumbling in his sleep.'",":S.rump<2?'That little man in the saloon keeps mumbling in his sleep.'")
r("S.od&&S.conf&&S.cutr","S.od&&(S.conf||S.sv===2)&&S.cutr")
# ---- the judge sells things
r("nm=S.jn?['Say his name']:[];","nm=S.jn?['Say his name']:[],SH=S.key?[]:['You got anything for sale?'];")
r("if(!S.hc){await say(rider.name,'You still have all that hair.');await back(.4);cut(0);return}\nconst named","const named")
r("if(S.fin){ending(named,nm);return}","if(S.fin){ending(named,nm);return}\nif(!S.hc){const i=await say(rider.name,'You still have all that hair.',['I\\'m going',...SH]);if(i===1)await shop();await back(.4);cut(0);return}")
r("['All right',...nm]);if(i===1)return named();await back(.4)","['All right',...nm,...SH]);if(i===1&&S.jn)return named();if(i>0)await shop();await back(.4)")
r("['He\\'s just a man','He\\'s the rougarou','I need more time',...nm]);if(i===3)return named();\nif(i===2)","['He\\'s just a man','He\\'s the rougarou','I need more time',...SH,...nm]);if(i===3&&SH.length){await shop();await back(.4);cut(0);return}if(i>2)return named();\nif(i===2)")
r("/* say who he was before a year and a day","""/* what people left behind. He's got a price for all of it */
const KEYP=50,POTP=80;
async function shop(){const p=rider,s0=p.smile;await tween(.8,t=>p.smile=lerp(s0,.7,t));await say(p.name,'People leave things behind.');S.show='key';A.s('chain',.5,1.3);const i=await say('','A brass key, with the number filed off.',['Buy it for $'+KEYP,'Never mind']);if(i===0){if(S.money<KEYP){S.show=0;await say(p.name,'You\\'re short.')}else{S.money-=KEYP;A.cash();hud();S.key=1;save();S.show=0;await say(p.name,'He stopped paying. Then he stopped coming out.')}}S.show=0;await tween(.4,t=>p.smile=lerp(.7,s0,t))}
/* things you hold up to look at */
const STAR=mk(g=>{for(let i=0;i<5;i++){const a=i/5*2*PI+PI/2,b=a+PI/5,c=a-PI/5,P=[cos(a),sin(a)],Q=[cos(b)*.42,sin(b)*.42],V=[cos(c)*.42,sin(c)*.42];for(const z of[.09,-.09]){g.quad([0,0,z*1.6],[V[0],V[1],z*.4],[P[0],P[1],0],[Q[0],Q[1],z*.4],[.95,.74,.3])}g.box(P[0]*1.02,P[1]*1.02-.07,0,.14,.14,.1,[1,.82,.4])}}),KEYM=mk(g=>{for(let i=0;i<10;i++){const a=i/10*2*PI;at(mul(T(sin(a)*.05,cos(a)*.05+.13,0),RZ(-a)),()=>g.box(0,-.01,0,.036,.02,.016,[.8,.6,.26]))}g.lathe([[.011,-.12],[.011,.085]],6,[.8,.6,.26]);g.box(.028,-.115,0,.045,.022,.012,[.8,.6,.26]);g.box(.022,-.075,0,.032,.02,.012,[.8,.6,.26])}),BOTM=mk(g=>{g.lathe([[.001,-.13],[.055,-.13],[.055,.02],[.02,.06],[.02,.12]],9,[.5,.27,.1]);g.lathe([[.024,.12],[.022,.15],[.001,.152]],7,[.7,.55,.36]);g.box(0,-.1,.056,.07,.08,.004,[.86,.8,.62])});
function showDraw(){const f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],rt=[-cos(cam.yaw),0,sin(cam.yaw)],up=cross(rt,f),D=.62*46/max(cam.fov,20),P=[0,1,2].map(i=>[cam.x,cam.y,cam.z][i]+f[i]*D-up[i]*.0),M=mul(T(...P),RY(cam.yaw+PI+sin(tm*.9)*.45),RX(-cam.pitch*.6));gl.clear(gl.DEPTH_BUFFER_BIT);draw(S.show==='key'?KEYM:S.show==='bot'?BOTM:STAR,'white',mul(M,Sc(S.show==='badge'?.085:S.show==='key'?.72:.8)),ONE,.42)}
/* ============ the deputy. He can tell when you're lying ============ */
const DQ=[
{q:'Who gave you that key?',o:['I found it','The judge sold it to me','The sheriff did'],y:[1],a:'He would.'},
{q:'So you work for him.',o:['I took his money','No, sir'],y:[0],a:'Well. At least you said it.'},
{q:'What did you do before you rode in here?',o:['I sold Bibles','A little of everything','I cheat at cards'],y:[2],a:'I know. I watched you do it.'},
{r:1,q:'It got quiet at night. You know who it was, don\\'t you?',o:['It was Oscar','I know, and I can\\'t tell you'],y:[1],a:'Good. I\\'d have thrown you out if you had.'},
{r:1,s:['Sheriff Dunn rode south to meet that man. He told me to stay put.','His horse came back that night.'],q:'I didn\\'t go looking for him.',o:['You did the right thing','You were scared','You could still go'],y:[1,2],a:'Yeah. I was.',a2:'I tell myself that every morning.'}];
async function depTalk(){cut(1);const p=MP[3],me=run,name='Deputy Hale',q=(t,o)=>say(name,t,o);p.stare=1;await faceUp(p,.6,1.2,42);
if(S.badge){await q(pick(['You still got it on you?','I\\'m thinking about going out there. I\\'m still thinking about it.','I moved the bed back. That\\'s a start.']));await back(.4);cut(0);return}
if(!S.tr){A.t(1500,.05,.3,'square',900);A.n(.04,.5,3000,900);await q('Don\\'t take another step.')}else await q(S.tr===3&&!S.ros?'You came back.':'All right. Tell it straight this time.');
while(S.tr<DQ.length){const d=DQ[S.tr];if(d.r&&!S.ros){await q('Something\\'s out there at night, counting. I\\'m not saying another word till it quits.');await back(.4);cut(0);cap('He\\'s starting to talk to me.',0,4);return}
for(const l of d.s||[])await q(l);const i=await q(d.q,d.o);if(!d.y.includes(i)){S.quiet=1;await wait(.8);if(S.tr===4){await q('Don\\'t do that. Don\\'t tell me what I want to hear.')}else{const a=p.aR||[.6,1,0];await tween(.35,t=>p.aR=[lerp(a[0],1.5,t),lerp(a[1],.08,t),0]);A.t(1500,.05,.3,'square',900);await q(S.tr===3?'And you just come out and say it. What\\'ll you say about me?':'That\\'s a lie. Get out.')}S.quiet=0;save();if(run!==me)return;await go('hall',.35,.4,PI,'He can tell when I\\'m lying.');return}
await q(i===2&&d.a2||d.a);S.tr++;save();if(S.tr===2){const a=[1.32,.22,-.05];await tween(.9,t=>p.aR=[lerp(a[0],.62,t),lerp(a[1],.9,t),lerp(a[2],.1,t)])}if(S.tr===4)p.hold=null,p.aR=null}
/* he gives it to you */
await wait(.6);p.lean=.05;await tween(.8,t=>{p.lean=lerp(.05,.22,t);p.aR=[lerp(.3,1.2,t),lerp(.8,.5,t),0,0,0,1.2*t,.4]});await q('This was his. It was pinned to the saddle.');S.show='badge';A.bell();await say('','A sheriff\\'s badge. It\\'s still got some of the coat stuck in the pin.');S.show=0;S.badge=1;save();p.aR=null;await tween(.6,t=>p.lean=lerp(.22,.05,t));
await q('He ran a medicine man out of town with that. Fella sold something in a brown bottle.');await q('I never did believe he left.');await back(.5);cut(0);cap('Somebody in this town isn\\'t going to like seeing this badge.',0,5)}
/* Nobody, before he gets his name back */
async function potion(){cut(1);const n=MP[4],y0=n.yaw;S.quiet=1;n.stare=1;await tween(.4,t=>n.yaw=y0+angd(y0,atan2(pl.x-n.x,pl.z-n.z))*t);n.aR=null;await faceUp(n,.6,1.05,42);S.show='bot';await say('','You hold out the bottle.');S.show=0;await say(n.name,'What does it do?',['It\\'s a new face. It\\'d be yours']);await wait(1);await say(n.name,'I never had one that was mine.');cam.sy=0;
const lip=()=>reach(n,xf(bodyM(n).hd,[-.03,-.2,.16]));await tween(1,t=>{const b=lip(),a=[.4,.9,.1];n.aR=a.map((v,i)=>lerp(v,b[i],t));track(n,.12)()});await tween(.9,t=>{n.hp=-.4*sin(t*PI*.9);n.aR=lip();track(n,.12)()});A.gulp();await tween(.5,t=>{n.hp=lerp(-.12,.1,t);n.aR=[lerp(1.6,.4,t),lerp(2,.6,t),.1]});n.aR=null;await wait(1.2);
/* it takes */
A.t(98,3,.3,'sawtooth',62);A.drone(.3,1);let k=0;await tween(1.5,t=>{n.hr=calm?0:sin(tm*34)*.09*t;n.lean=.2*t;n.aR=[1.55*t,2.05*t,-.35*t];n.aL=[1.5*t,2.1*t,-.3*t];if(floor(t*8)!==k){k=floor(t*8);A.crack()}track(n,.14)()});S.pk={h:n.h,w:n.w};dark=.03;await wait(.3);S.sv=1;S.pot=2;ownFace(1);Object.assign(n,{stare:1,hr:0,lean:.2,aR:[1.55,2.05,-.35],aL:[1.5,2.1,-.3]});S.peel=.001;dark=1;A.drone(.03,1.2);for(let i=0;i<10;i++)A.n(.09,.22,R(500,1500),R(150,400),'bandpass',i*R(.1,.16));
await tween(2.4,t=>{S.peel=max(.001,t);n.lean=.2*(1-t);n.aR=[lerp(1.55,.95,t),lerp(2.05,1.2,t),lerp(-.35,.35,t)];n.aL=[lerp(1.5,.3,t),lerp(2.1,.5,t),lerp(-.3,.1,t)];track(n,.12)()},t=>t);await tween(.5,t=>S.peel=1);S.peel=0;A.n(.2,.3,500,150);n.aL=null;A.t(196,2.6,.08,'sine',196);A.t(294,2.6,.05,'sine',294,.5);await wait(.7);
await tween(1.1,t=>{const b=reach(n,xf(bodyM(n).hd,[-.09,-.06,.13]));n.aR=b.map((v,i)=>lerp([.6,1,.2][i],v,t))});await say(n.name,'It doesn\\'t come off.');n.aR=null;await say(n.name,'I left my name with that little fella over there. I\\'d like to have it back now.');n.home=[n.x,n.z,n.yaw,'stand'];save();S.quiet=0;await back(.5);cut(0)}
/* and after, when he has it */
async function thanks(n){await say(n.name,'I remember.');A.drone(.02,2);await camTo(.5,{fov:58});await walkP(n,[[-6.3,-.95],[-3.1,-.7],[-2.75,3.7]],1.7,track(n,.14));n.yaw=atan2(cam.x-n.x,cam.z-n.z);await camTo(.5,{...aim(cam,headPos(n)),fov:44,sy:-.18});S.sv=2;ownFace(2);n.stare=1;n.yaw=atan2(cam.x-n.x,cam.z-n.z);save();await say(n.name,EN+'. That\\'s me. I\\'m '+EN+'.');await say(n.name,'I laid track. Seven of us went in the ground out past that gate, and nobody wrote down our names.');await say(n.name,'I came back up without a face, so I took one. Then I took some more. I\\'m sorry for every one of them.');
A.t(196,2.6,.08,'sine',196);A.t(247,2.6,.05,'sine',247,.4);A.t(294,2.6,.05,'sine',294,.8);n.aR=[1.2,.35,-.05,0,0,-.4,.2];await wait(.5);await say(n.name,'You gave me mine back. Thank you.',['You\\'re welcome, '+EN.split(' ')[0]]);n.aR=null;await camTo(.5,{fov:62,sy:0});walkP(n,[[-3.1,-.7],[-6.3,-.95],[-7.2,-1.6]],1.6).then(()=>{n.yaw=PI/2;n.home=[-7.2,-1.6,PI/2,'stand']});cut(0);S.quiet=0;cap('He shook my hand. His was warm.',0,5)}
/* say who he was before a year and a day""")
r("n.home=[n.x,n.z,n.yaw,'stand'];await wait(.6);await say(n.name,'I remember.');A.drone(.25,2);","n.home=[n.x,n.z,n.yaw,'stand'];await wait(.6);if(S.sv){await thanks(n);return}await say(n.name,'I remember.');A.drone(.25,2);")
r("f:()=>m===MP[4]&&S.cab&&!S.conf?confront():chat(m)}))","f:()=>m===MP[4]&&S.cab&&!S.conf?confront():m===MP[4]&&S.pot===1&&!S.debt?potion():chat(m)}))")
r("l:()=>'Talk to '+(m.known?","l:()=>m===MP[4]&&S.pot===1&&!S.debt&&!S.cab?'Give him the bottle':'Talk to '+(m.known?")
r("const s=S.social,tier=s>=5?2:s>=3?1:0;m.known=1;","if(S.sv&&m===MP[4]){m.known=1;await say(m.name,pick(S.sv>1?[EN+'. I like saying it.','I found the stone. I\\'m going to go scratch my name on it.','You want a drink? I can taste it now.']:['I keep touching it. It\\'s warm.','That little fella\\'s still asleep over there. He\\'s got my name.']));m.yaw=y0;m.stare=0;await back(.35);cut(0);return}\nconst s=S.social,tier=s>=5?2:s>=3?1:0;m.known=1;")
# ---- Mr. Sly has something for a badge
r("async function cutTalk(){cut(1);const p=kell;await camTo(.5,{...aim(cam,headPos(p)),fov:44,sy:-.14});","async function cutTalk(){cut(1);const p=kell;await camTo(.5,{...aim(cam,headPos(p)),fov:44,sy:-.14});\nif(S.badge&&!S.pot){if(await say(p.name,'Back so soon?',['Show him the badge','Just looking'])===0){S.show='badge';A.bell();await wait(1.6);S.show=0;p.stare=1;const h0=p.hp;await tween(.5,t=>{p.hp=lerp(h0,-.1,t);track(p,.15)()});await wait(1);if(!S.sb){await say(p.name,'Where\\'d you get that.');await wait(.6);await say(p.name,'You\\'re not him. All right.')}S.sb=1;S.show='bot';const i=await say(p.name,'It changes how a man looks. I\\'ve had good luck with it.',['Buy it for $'+POTP,'Not now']);S.show=0;if(i===0){if(S.money<POTP)await say(p.name,'Come back when you\\'ve got it.');else{S.money-=POTP;A.cash();hud();S.pot=1;save();await say(p.name,'One swallow. And it doesn\\'t wear off, so be sure.')}}p.stare=0;p.hp=h0}await back(.4);cut(0);return}\n")
# ---- skip list
r("['The little man','Guess his name.'","['The deputy\\'s room','You bought the key off the judge.',{...DONE,key:1},()=>go('hall',.2,1.8,PI)],\n['Mr. Sly and the badge','He sells something in a brown bottle.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:5,badge:1},()=>go('cel',0,1.6,PI)],\n['A face for Nobody','You\\'ve got the bottle. The little man\\'s still asleep.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:5,badge:1,pot:1},()=>go('sal',0,4.6,PI)],\n['The little man','Guess his name.'")
r("jn:0,btn:0,rul:0,","jn:0,key:0,tr:0,badge:0,pot:0,sv:0,btn:0,rul:0,",s.count("jn:0,btn:0,rul:0,"))
open(p,'w').write(s);open('/tmp/a.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
