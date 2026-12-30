p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- he buries you with a shovel that's in his hands ----------
rep("function pitDraw(){if(S.sh)draw(SHV,'white',mul(T(rider.x,rider.y,rider.z),RY(rider.yaw),T(-.04,lerp(.62,.95,S.sw||0),lerp(.36,.55,S.sw||0)),RZ(.3-.2*(S.sw||0)),RX(lerp(-.35,-1.5,S.sw||0))));",
"""/* the shovel goes where his two hands are. C is the blade and T is the grip, in feet out from him: right, toward you, up */
const DGS=1.25,DGG=.72,DIG={P:{ready:{C:[.72,.8,.5],T:[-.3,.34,1.3],yaw:-.3,lean:.2,hp:.32,sq:.04,roll:0,at:0},
stab:{C:[1.02,.5,.02],T:[-.06,.36,1.16],yaw:-.72,lean:.46,hp:.16,sq:.28,roll:0,at:1},push:{C:[1.1,.52,-.14],T:[.06,.42,1.0],yaw:-.78,lean:.56,hp:.12,sq:.4,roll:0,at:1},
pry:{C:[1.06,.6,.2],T:[-.12,.3,.86],yaw:-.7,lean:.42,hp:.14,sq:.34,roll:0,at:1},lift:{C:[.72,1.1,1.0],T:[-.32,.24,1.18],yaw:-.36,lean:.14,hp:.26,sq:.06,roll:0,at:.4},
over:{C:[-.02,1.4,1.32],T:[-.3,.2,1.2],yaw:.02,lean:.26,hp:.36,sq:.05,roll:0,at:0},tip:{C:[-.06,1.45,1.12],T:[-.32,.24,1.28],yaw:.08,lean:.34,hp:.42,sq:.08,roll:2.1,at:0}}},
digW=v=>[.05+v[0],1.75+v[2],1.62-v[1]],
digSet=(k)=>{DIG.c=JSON.parse(JSON.stringify(DIG.P[k]));DIG.tl=DIG.tr=0;DIG.on=[onto(rider,1),onto(rider,-1)];DIG.ld=0},
digUp=()=>{const p=rider,c=DIG.c,A=digW(c.C),B=digW(c.T),d=vN(sub(A,B)),L=B.map((v,i)=>v+d[i]*DGG);p.yaw=PI+c.yaw;p.lean=c.lean;p.hp=lerp(c.hp,.3,c.at);p.look=c.at>.5?[A[0],A[1],A[2]]:null;sqt(p,c.sq,.05);
/* turn each wrist till the fingers go round the handle */for(const[H,k,e]of[[p.HL,'tl',1],[p.HM,'tr',-1]])if(H&&p.J){const n=i=>vN([H[i*4],H[i*4+1],H[i*4+2]]),X=n(0),Y=n(1),Z=n(2),q=d[0]*Y[0]+d[1]*Y[1]+d[2]*Y[2],v=d.map((o,i)=>o-q*Y[i]),dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];let a=atan2(dt(v,X),dt(v,Z));if(a>PI/2)a-=PI;if(a<-PI/2)a+=PI;{let w=(e>0?p.J.L:p.J.R)[5]+e*a;while(w-DIG[k]>PI/2)w-=PI;while(w-DIG[k]<-PI/2)w+=PI;if(w>1.75)w-=PI;if(w<-1.75)w+=PI;DIG[k]=lerp(DIG[k],w,.5)}DIG['e'+k]=a}
DIG.L=L;DIG.on[0](B,{o:.55,f:.9,wt:DIG.tl});DIG.on[1](L,{o:.4,f:.9,wt:DIG.tr})},
digTo=(k,t,e)=>{const a=JSON.parse(JSON.stringify(DIG.c)),b=DIG.P[k];return tween(t,q=>{for(const i of['yaw','lean','hp','sq','roll','at'])DIG.c[i]=lerp(a[i],b[i],q);for(let i=0;i<3;i++){DIG.c.C[i]=lerp(a.C[i],b.C[i],q);DIG.c.T[i]=lerp(a.T[i],b.T[i],q)}digUp()},e)},
digHold=t=>tween(t,()=>digUp(),t=>t);DIG.sg=-1;
function pitDraw(){const HL=rider.HL,HM=rider.HM;if(S.sh&&HL&&HM){const a=xf(HM,[.027,-.07,0]),b=xf(HL,[-.027,-.07,0]),d=vN(sub(b,a)),r=DIG.c.roll,u0=vN(sub([0,1,0],d.map(v=>v*d[1]))),x0=cross(d,u0),z=u0.map((v,i)=>v*cos(r)+x0[i]*sin(r)),x=cross(d,z),M=mul([x[0],x[1],x[2],0,...d,0,...z,0,...b,1],Sc(DGS),T(0,-1.08,0));DIG.M=M;draw(SHV,'white',M);if(DIG.ld>0)for(let i=0;i<14;i++){const[q,b2,,,,g,o]=CLD[i];draw(MS.cube,'dirt',mul(M,T(q*.26,-.27+b2*.42,.03+.05*DIG.ld*((i*7%5)/5)),RY(o),RX(o*2),Sc(g*.75*DIG.ld)),[.5,.33,.26])}}""")
rep("draw(MS.cube,'dirt',mul(T(lerp(a*.6,a*1.2,u),lerp(3.0+b,.35,u*u),lerp(1.0,d,u))","const B=S.shB||[0,2.7,.5];draw(MS.cube,'dirt',mul(T(lerp(B[0]+a*.5,a*1.2,u),lerp(B[1]+b*.4,.35,u*u),lerp(B[2]+c*.4,d,u))")
a=s.index("for(let j=0;j<8;j++){A.n(.28,.45,2400,700,'bandpass');");b=s.index("await fade(1,.5);for(let j=0;j<3;j++){A.n(.4,.35-j*.09,170,60)")
s=s[:a]+"""for(let j=0;j<8;j++){const q=j<2?1:.84;
/* into the pile, a shove, and pry it loose */await digTo('stab',.55*q);A.n(.3,.55,2600,700,'bandpass');A.n(.12,.4,300,120);await digTo('push',.2*q);A.n(.2,.4,1700,500,'bandpass');tween(.3,t=>DIG.ld=t);await digTo('pry',.34*q);
/* up, and round, and over you */await digTo('lift',.42*q);A.n(.1,.3,900,300);await digTo('over',.42*q);if(j<2)await digHold(.25);
{const w=digTo('tip',.3*q,t=>t*t);S.shB=xf(DIG.M,[0,-.27,.04]);S.dt0=tm+.1;tween(.26,t=>DIG.ld=1-t);A.n(.1,.35,1500,500,'bandpass');await w}
const m=1-j/9;tween(.3,()=>{},t=>t).then(()=>{A.n(.4,.75,900*m+120,110);A.t(70,.18,.22,'sine',46);rumble(110,.7,.2);const a=S.pile,b=min(1,(j+1)/7.4);tween(.22,t=>{S.pile=lerp(a,b,t);cam.pitch=1.02+.02*sin(t*PI)})});p.smile=lerp(1.7,2.2,j/7);p.hr=.1*sin(j*2.1);await digHold(j<2?.55:.2);await digTo('ready',.4*q);if(j<2)await digHold(.3)}await digHold(.2);
"""+s[b:]
rep("await fade(0,1.8);await wait(1.5);\nfor(let j=0;j<8;j++){const q","digSet('ready');fade(0,1.8);await digHold(3.2);\nfor(let j=0;j<8;j++){const q")
rep("scn='pit';dark=1;S.pile=0;S.sh=1;S.sw=0;","scn='pit';dark=1;S.pile=0;S.sh=1;S.shB=null;")
rep("{const k=scn==='town'&&!S.fin?dark:0;gl.clearColor","{const k=scn==='town'&&!S.fin||scn==='pit'?dark:0;gl.clearColor")
# ---------- the deputy: the sheriff the first time, then one thing a visit ----------
rep("sct:0,badge:0,vq:0,bs:0,aq:{}","sct:0,hfl:0,badge:0,vq:0,bs:0,aq:{}")
rep("sct:S.sct,badge:S.badge","sct:S.sct,hfl:S.hfl,badge:S.badge")
a=s.index("{c:1},\n{r:1,q:'It got quiet");b=s.index("/* there's a man at the bar who isn't who he says he is */")
s=s[:a]+"""{s:['I was supposed to ride out with Sheriff Dunn, to meet that man upstairs.','He went by himself. His horse came back without him.','Then that man came walking into town all alone.'],q:'I told the sheriff I was sick.',o:['You did the right thing','You were scared','You could still go'],y:[1,2],a:'Yeah. I was.',a2:'I tell myself that every morning.'},
{c:1},
{r:1,q:'It got quiet at night. You know who it was, don\\'t you?',o:['It was Oscar','I know, and I can\\'t tell you'],y:[1],a:'Good. I\\'d have thrown you out if you had.'}];
"""+s[b:]
rep("await q('You\\'re a bad liar for a card cheat. Get out.');S.quiet=0;","await q('You\\'re a bad liar for a con. Get out.');S.quiet=0;S.hfl|=8;save();")
rep("await wait(.9);await q('So that\\'s what the walking\\'s for. He\\'s keeping him alive.');","await wait(.9);if(!S.rip)await q('So that\\'s why he goes out every night. He\\'s keeping him alive.');")
rep("S.sct=3;return'ok'}\nif(S.sct){await q('The graveyard, right by the gate. Hide in there and wait for him.');return'go'}\nawait q('I can see","""S.sct=3;S.tr++;save();return'end'}
if(S.tl){await q('Well? Where\\'s he go?',[S.tl>1?'There\\'s a cabin, out in the trees':'South. I lost him']);await q(S.tl>1?'Somebody\\'s out there with him, then. Go find out who.':'Then get back out there. Don\\'t lose him this time.');return'go'}
if(S.sct){await q('The graveyard, right by the gate. Hide in there and wait for him.');return'go'}
if(!(S.hfl&1)){S.hfl|=1;save();await q('I can see""")
rep("Somebody ought to follow him. I can\\'t make myself do it.');\n","Somebody ought to follow him. I can\\'t make myself do it.')}\n")
rep("if(S.ev===5&&S.tr>0){await tellHale(p,q);await back(.4);cut(0);if(S.ev===6){cap('Guess I\\'m on my own.',0,5);gW=goalNow();gN=32}return}if(","const sly=async()=>{await tellHale(p,q);await back(.4);cut(0);if(S.ev===6){cap('Guess I\\'m on my own.',0,5);gW=goalNow();gN=32}};if(S.ev===5&&S.tr>3)return sly();if(")
a=s.index("if(!S.tr){A.s('wood1',.8,1.2);await q('Don\\'t take another step.')}");b=s.index("/* he knows who's got it */")
s=s[:a]+"""const new_=S.tr<4,bye=async t=>{await back(.4);cut(0);if(t)cap(t,0,5)};
if(S.hfl&8){S.hfl&=~8;await q('All right. Tell it straight this time.')}else if(!S.tr){A.s('wood1',.8,1.2);await q('Don\\'t take another step.')}else if(!(S.hfl&16)){S.hfl|=16;save();await q('You came back.')}
/* he tells you about the sheriff before anything else, and then it's one thing at a time */
while(S.tr<DQ.length){const d=DQ[S.tr];if(d.c){if(new_){await wait(.9);if(S.ev===5)return sly()}const r=await favor(p,q);if(r==='go')return bye();if(scn!=='dep')return;if(r==='end')return bye(S.tr<DQ.length?'That deputy had something else to ask me.':'');S.tr++;save();if(new_)return bye('That deputy had something else to ask me.');continue}
if(d.r&&!S.ros){if(!S.clue.letter){await q('The man in black asked for Oscar Laboux by name. In a letter. A week before he ever got to town.');S.clue.letter=1;A.bell();save()}await q('Something\\'s out there at night, counting. I\\'m not saying another word till it quits.');return bye('He\\'s starting to talk to me.')}
if(d.s&&!(S.hfl&2)){await wait(.7);for(const l of d.s)await q(l);S.hfl|=2;save()}const i=await q(d.q,d.o);if(!d.y.includes(i)){S.quiet=1;await wait(.8);if(d.s){await q('Don\\'t do that. Don\\'t tell me what I want to hear.')}else{const a=arm8(p.aR||REST);A.s('wood1',.8,1.2);await tween(.35,t=>p.aR=a.map((v,i)=>lerp(v,[1.4,.12,.1,0,0,0,1,1][i],t)));await q(d.r?'And you just come out and say it. What\\'ll you say about me?':'That\\'s a lie. Get out.')}S.quiet=0;S.hfl|=8;save();if(run!==me)return;await go('hall',.35,.4,PI,'He can tell when I\\'m lying.');return}
await q(i===2&&d.a2||d.a);S.tr++;save();if(S.tr===2){p.aR=p.aL=null;await wait(.6)}}
"""+s[b:]
rep("if(S.tr<3)return['A deputy","if(S.tr<4)return['A deputy")
rep("if(S.tr===3&&!S.conf&&!S.sv){if(S.cab)","if(S.tr===4&&!S.conf&&!S.sv){if(S.cab)")
rep("S.tr===4&&!S.ros?'He won","S.tr===5&&!S.ros?'He won");rep("()=>S.tr>5||S.badge||S.bk?['Sheriff","()=>S.tr>3||S.badge||S.bk?['Sheriff")
a=s.index("JUMPS=[");s=s[:a]+s[a:].replace("tr:3,","tr:4,")
rep("'Barber locked himself in Tuesday. Man\\'s got a right to be scared of something.','That preacher asked","'The barber locked himself in when that man arrived.','He asked")
rep("await q('The sheriff ran a medicine man out of town with that badge. Fella would\\'ve known all about your visage.')","await q(S.sct===3?'The sheriff ran a medicine man out of town with that badge. Fella would\\'ve known all about your visage.':'The sheriff ran a medicine man out of town with that badge. Fella had a bottle for everything.')")
rep("['A visage. It\\'s wearing his face']","['A visage. It\\'s wearing his face.']")
# ---------- you can't keep your eyes open ----------
rep("#fade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}","""#fade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
#lids{position:absolute;inset:0;overflow:hidden;pointer-events:none;display:none}#lids i{position:absolute;left:-30%;width:160%;height:80%;background:#050203;will-change:transform}#lids i:first-child{bottom:100%;border-radius:0 0 50% 50%/0 0 26% 26%;box-shadow:0 0 6vh 5vh #050203}#lids i:last-child{top:100%;border-radius:50% 50% 0 0/18% 18% 0 0;box-shadow:0 0 6vh 5vh #050203}""")
rep('<canvas id="c" aria-label="Game view"></canvas>','<canvas id="c" aria-label="Game view"></canvas><div id="lids" aria-hidden="true"><i></i><i></i></div>')
rep("let mOn=0;function step(dt){","""/* Mr. Sly doesn't come till you're in bed, so your eyes start going wherever you are */
const SLP={c:0,t:5,p:-1,n:0,s:0},SLK=[[0,0],[.9,.62],[1.25,.4],[1.9,.8],[2.15,.72],[2.7,1],[3.1,1],[3.3,.3],[3.6,.12],[4.2,0]];
function sleepTick(dt){const q=SLP,on=S.ev===2&&mode==='play'&&!S.demo&&!S.fin&&S.nm!==1&&!S.chase&&!dl&&/^(town|sal|lob|hall|my|bsh|doc|cel)$/.test(scn);let c=0;
if(!on){if(S.ev!==2){q.n=0;q.t=5}q.p=-1;q.t=max(q.t,3)}else if(q.p<0){if((q.t-=dt)<0){q.p=0;q.n++;if(q.n%3===2)cap('I can\\'t keep my eyes open.',0,4)}}
else{const a=q.p;q.p+=dt*(q.n<3?1.12:.92);if(a<.3&&q.p>=.3)breath(.24,0,0);if(a<2.7&&q.p>=2.7)breath(.3,0,1);if(q.p>=4.2){q.p=-1;q.t=scn==='my'?8:max(9,20-q.n*2)+random()*4}else{let i=1;while(SLK[i][0]<q.p)i++;const A_=SLK[i-1],B_=SLK[i];c=lerp(A_[1],B_[1],ease((q.p-A_[0])/(B_[0]-A_[0])))}}
if(on)c=max(c,min(.2,.08+q.n*.02)*(1+.25*sin(tm*.7)));q.c+=(c-q.c)*min(1,dt*(on?14:6));if(q.c<.004)q.c=0;
if(q.c!==q.s){q.s=q.c;const L=$('#lids'),k=q.c;L.style.display=k?'block':'none';L.children[0].style.transform='translateY('+(k*86).toFixed(2)+'%)';L.children[1].style.transform='translateY('+(-k*56).toFixed(2)+'%)'}}
let mOn=0;function step(dt){""")
rep("dtNow=dt;tm+=dt;{const o=mode==='play'&&!S.demo;","dtNow=dt;tm+=dt;sleepTick(dt);{const o=mode==='play'&&!S.demo;")
rep("scn==='town'||scn==='out'?3.1*(1+.65*RUN.v):2.3*(1+.5*RUN.v)),s=sin(pl.yaw)","scn==='town'||scn==='out'?3.1*(1+.65*RUN.v):2.3*(1+.5*RUN.v))*(1-.55*SLP.c),s=sin(pl.yaw)")
rep("he walks out through it every few nights.","he walks out through it every night.")
#@@MORE
open(p,'w').write(s)
