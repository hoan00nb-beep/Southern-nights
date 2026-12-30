p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---- the gun: smaller, and the grip sits in the palm
i=s.index("gun:mk(g=>{");j=s.index("})};",i);
s=s[:i]+"""gun:mk(g=>{const k=[.5,.5,.52],K=[.3,.3,.33],w=[.46,.26,.13];at(RX(.2),()=>{g.box(0,-.06,-.004,.026,.102,.036,w);g.box(0,-.068,-.004,.03,.012,.042,w.map(v=>v*.75))});g.box(0,.034,.03,.024,.046,.085,k);g.box(0,.036,.042,.043,.04,.05,K);g.box(0,.056,.137,.018,.021,.14,k);g.box(0,.044,.115,.01,.012,.09,K);g.box(0,.077,.2,.006,.011,.012,k);g.box(0,.076,-.012,.009,.022,.015,K);g.box(0,.008,.052,.007,.006,.05,K);g.box(0,.008,.076,.007,.03,.006,K)"""+s[j:]
r("if(p.hold==='gun')draw(MS.gun,'white',mul(H,T(0,-.06,0),RX(PI/2),Sc(1.3)))","if(p.hold==='gun'){const Q=mul(H,T(.02,-.072,-.004),RX(PI/2),Sc(1.06/s0));draw(MS.gun,'white',Q);p.gm=xf(Q,[0,.066,.215])}".replace("/s0",""))
r("else if(p.hold==='gun'){t[6]=1;t[7]=.6}","else if(p.hold==='gun'){t[6]=.9;t[7]=.35}")
# ---- the deputy has nothing in his hands till the end
r("hold:S.badge||S.tr>4?null:'gun',aR:S.badge||S.tr>4?null:S.tr>1?[.62,.9,.1]:[1.32,.22,-.05],aL:null","hold:null,aR:S.badge||S.tr>1?null:DHR,aL:S.badge||S.tr>1?null:DHL")
r("async function depTalk(){","/* he hasn't got a gun. He's got his hands up in front of him */\nconst DHR=[.95,1.15,.06,-.1,.1,0,.08,0],DHL=[.8,1.3,.1,-.05,.1,0,.1,0];\nasync function depTalk(){")
r("if(!S.tr){A.t(1500,.05,.3,'square',900);A.n(.04,.5,3000,900);await q('Don\\'t take another step.')}","if(!S.tr){A.s('wood1',.8,1.2);await q('Don\\'t take another step.')}")
r("else{const a=p.aR||[.6,1,0];await tween(.35,t=>p.aR=[lerp(a[0],1.5,t),lerp(a[1],.08,t),0]);A.t(1500,.05,.3,'square',900);await q(","else{const a=arm8(p.aR||REST);A.s('wood1',.8,1.2);await tween(.35,t=>p.aR=a.map((v,i)=>lerp(v,[1.4,.12,.1,0,0,0,1,1][i],t)));await q(")
r("if(S.tr===2){const a=[1.32,.22,-.05];await tween(.9,t=>p.aR=[lerp(a[0],.62,t),lerp(a[1],.9,t),lerp(a[2],.1,t)])}if(S.tr===5)p.hold=null,p.aR=null}","if(S.tr===2){p.aR=p.aL=null;await wait(.6)}}")
# ---- the shootout
r("if(S.gfl){const g=S.gfl;draw(","if(S.smk){S.smk=S.smk.filter(q=>(q.t+=dtNow)<q.l);for(const q of S.smk){const u=q.t/q.l;if(u<0)continue;draw(MS.ball,'white',mul(T(q.x+q.a*u+sin(q.t*3+q.b)*.03,q.y+.42*u,q.z+q.b*.03*u),Sc((.028+.075*u)*(1-u*u))),[.46,.43,.41],.12)}}\nif(S.gfl)for(const g of S.gfl){draw(")
i=s.index("draw(MS.ball,'white',mul(T(...g),Sc(.11)),[1,.92,.6],1);for(let i=0;i<7;i++)draw(MS.cube,'white',mul(T(...g),RY(i*.9),RX(i*1.7),Sc(.02,.3,.02)),[1,.8,.35],1)}")
s=s.replace("draw(MS.ball,'white',mul(T(...g),Sc(.11)),[1,.92,.6],1);for(let i=0;i<7;i++)draw(MS.cube,'white',mul(T(...g),RY(i*.9),RX(i*1.7),Sc(.02,.3,.02)),[1,.8,.35],1)}",
 "const e=g[3],z=innerHeight>innerWidth?.7:1;draw(MS.ball,'white',mul(T(...g.slice(0,3)),Sc(.09*z)),[1,.94,.66],1);draw(MS.ball,'white',mul(T(g[0]+sin(e)*.1,g[1],g[2]+cos(e)*.1),RY(e),Sc(.055*z,.055*z,.15*z)),[1,.86,.42],1);for(let i=0;i<9;i++)draw(MS.cube,'white',mul(T(...g.slice(0,3)),RY(i*.9),RX(i*1.7),Sc(.02*z,.26*z,.02*z)),[1,.8,.35],1)}")
r("li[min(5,li.length)]=S.gfl?[...S.gfl,7,6,4.6,2.6]:[S.sg===2?-.9:.2,1.9,-8.9,4,1.25,.95,.68];","{if(S.gfl)for(const g of S.gfl)li[min(5,li.length)]=[g[0],g[1],g[2],5.5,4.6,3.6,2.1];else li[min(5,li.length)]=S.sg===3?[-.1,2.05,-9.6,4.6,1.5,1.15,.82]:[S.sg===2?-.9:.2,1.9,-8.9,4,1.25,.95,.68]}")
r("const flash=()=>{const h=p.hand;S.gfl=null;A.shot();rumble(500,1,1)};","const flash=()=>{A.shot();rumble(500,1,1)};")
i=s.index("/* from the side, so you see both of them do it */");j=s.index("/* he goes first */")
s=s[:i]+"""/* side on. They both draw down, and they both fire */
const AIM=[1.46,.06,-.05],KICK=[2.0,.5,-.02],kk=(n,t)=>n.aR=AIM.map((v,i)=>lerp(v,KICK[i],t)),DX=tall?-1.22:-1.55,PX=tall?1.08:1.4,dz=-8.5,pz0=-9.0;sh=0;tw=tw.filter(w=>w.d!==150);S.sg=3;
Object.assign(D,{x:DX,z:dz,yaw:atan2(PX-DX,pz0-dz),aR:AIM,aL:[.12,.3,.18],hold:'gun'});Object.assign(p,{aL:[.1,.3,.16],x:PX,z:pz0,hy:0,lean:.2,aR:co});{const e=atan2(DX-PX,dz-pz0),C={x:tall?-.4:-.72,y:1.72,z:-11.62};p.yaw=e+1.15;Object.assign(cam,{...C,...aim(C,[-.08,1.36,-8.75]),fov:tall?88:51});let on=1;
void tween(151,()=>{if(on)D.aR=[AIM[0]+(calm?0:.022*sin(tm*29)),AIM[1],AIM[2]+(calm?0:.022*sin(tm*23))]},t=>t);await wait(.45);
/* Mr. Sly comes round on him */await tween(.42,t=>{p.yaw=e+1.15*(1-t);if(t>.25)p.hold='gun';p.aR=co.map((v,i)=>lerp(v,AIM[i],t));p.lean=.2*(1-t)});for(const d of[0,.16]){A.t(1500,.04,.28,'square',900,d);A.n(.03,.4,3000,900,'bandpass',d)}await wait(.75);on=0;tw=tw.filter(w=>w.d!==151)}
const gm=n=>[...(n.gm||[n.x+sin(n.yaw)*.9,1.4,n.z+cos(n.yaw)*.9]),n.yaw],G=[gm(D),gm(p)];S.gfl=G;A.shot();setTimeout(()=>{if(run===me)A.shot()},55);rumble(600,1,1);dark=1.5;await tween(.2,t=>{shake=calm?0:.03;kk(D,min(1,t*1.6));kk(p,min(1,t*1.6))},t=>t);S.gfl=null;dark=1;
S.smk=[];for(const g of G)for(let i=0;i<7;i++)S.smk.push({x:g[0]+sin(g[3])*R(0,.12),y:g[1]+R(-.02,.05),z:g[2]+cos(g[3])*R(0,.12),a:R(-.1,.1),b:R(-3,3),t:-i*.13,l:R(1.3,2.1)});D.bld=[.8,.14,.105];p.bld=[.8,.32,.13];
/* and they both take it */
await tween(.34,t=>{shake=calm?0:.03*(1-t);D.lean=.05+.42*t;D.hp=.2*t;D.x=DX-.16*t;p.x=PX+.14*t;p.lean=-.22*t;p.hp=-.12*t});shake=0;A.t(2350,5,.03,'sine',2330);await tween(1.35,t=>{kk(D,1);kk(p,1);D.aR=KICK.map((v,i)=>lerp(v,[.62,.7,.1][i],t));D.lean=.47+.08*sin(t*3);p.aR=KICK.map((v,i)=>lerp(v,[1.1,.35,.05][i],t));p.hr=.1*sin(t*4)});S.sg=1;await wait(.15);
"""+s[j:]
r("D.hold=null;A.s('wood1',.7);","D.hold=null;S.smk=null;A.s('wood1',.7);")
r("p.lean=-.2+.45*t;p.aR=[lerp(1.42,.3,t),lerp(.1,.5,t),.1];","p.lean=-.22+.47*t;p.aR=[lerp(1.1,.3,t),lerp(.35,.5,t),.1];")
r("sg:0,gfl:null,","sg:0,gfl:null,smk:null,fc:0,")
# ---- the last night waits for you
r("if(!S.fin&&S.od&&(S.conf||S.sv===2)&&S.cutr&&!(S.el&&S.ev<7)){lastNight();return}","")
r("async function lastNight(){cut(1);S.quiet=1;S.fin=1;","/* it only comes when you tell the judge you're done */\nconst ready=()=>!S.fin&&S.od&&S.cutr&&(S.conf||S.sv>0)&&S.nm!==1&&(S.conf||!S.debt);\nasync function imDone(){const q=(t,o)=>say(rider.name,t,o),me=run;await q('Are you?');if(await q('There\\'s nobody else you\\'d like to see first?',['Nobody','Not yet'])!==0){await q('Take it. I don\\'t sleep.');await back(.4);cut(0);return}await tween(1.2,t=>{rider.smile=.1+.6*t});await q('Then go on outside.');if(run!==me)return;await go('town',10.6,-3,-PI/2);if(run===me)await lastNight()}\nasync function lastNight(){cut(1);S.quiet=1;S.fin=S.fc=1;")
r("ev:S.ev,hp:S.hp","fc:S.fc,ev:S.ev,hp:S.hp")
r("Object.assign(S,d,{ch2:1,","if(d.fin&&!d.fc)d.fin=0;/* saves the last night walked in on */Object.assign(S,d,{ch2:1,")
r("const O=['All right',...(trueEnd()?['I quit']:[]),","const O=['All right',...(ready()?['I\\'m done here']:[]),...(trueEnd()?['I quit']:[]),")
r("if(k==='I quit')return quitting();if(nm.length&&k===nm[0])return named();if(k!=='All right')","if(k==='I\\'m done here')return imDone();if(k==='I quit')return quitting();if(nm.length&&k===nm[0])return named();if(k!=='All right')")
r(":'Nobody\\'s asking for me right now. That feels worse.',up=",":S.ev<7&&!S.badge?S.key?'The deputy\\'s still shut up in that room.':'There\\'s a door at the hotel I\\'ve never seen open.':ready()?'The judge never did send for me.':'Nobody\\'s asking for me right now. That feels worse.',up=")
r("{...DONE,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1,debt:1,board:1,cab:1,conf:1}],","{...DONE,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1,debt:1,board:1,cab:1,conf:1},()=>go('town',10.6,-3,-PI/2).then(lastNight)],")
# ---- you can still get to the man in the cabin after Nobody's gone
r("if(pl.z>14.6&&!S.conf&&(S.debt||S.sct||S.cab||S.nm===1))","if(pl.z>14.6&&!S.fin&&(S.conf?S.cab&&!S.rip:S.debt||S.sct||S.cab||S.nm===1))")
r("S.cab?note('He writes something else. \"He cries the whole time he\\'s here.\"')","S.cab?note(S.conf?'He writes, \"He didn\\'t come back.\"':'He writes something else. \"He cries the whole time he\\'s here.\"')")
# ---- the cabin's shut and dark till you've got a reason to be there
r("const OZ=50,","const cabOK=()=>S.nm!==1&&(S.cab||S.debt||S.tl>0);\nconst OZ=50,")
r("on:()=>S.nm!==1&&(S.cab||S.debt||S.tl)&&(!S.tail||S.tail.done),f:()=>S.tl===1","on:()=>cabOK()&&(!S.tail||S.tail.done),f:()=>S.tl===1")
r("{x:0,z:OZ-.1,r:2.3,l:()=>'Go in',","{x:0,z:OZ-.1,r:2.3,l:()=>'Try the door',on:()=>!cabOK(),f:()=>{A.lock();note('Locked. There aren\\'t any lights on.')}},{x:0,z:OZ-.1,r:2.3,l:()=>'Go in',")
r("li.push([1.85,1.6,OZ-1.3,6.5,1.7*fl,1.2*fl,.55*fl],","li.push(cabOK()?[1.85,1.6,OZ-1.3,6.5,1.7*fl,1.2*fl,.55*fl]:[1.85,3.4,OZ-3.5,9,.3,.24,.26],")
r("[1.2*fl,1.05*fl,.9*fl],1);","cabOK()?[1.2*fl,1.05*fl,.9*fl]:[.05,.045,.055],1);")
r("if(!S.cab&&!S.o3&&!S.tail","if(cabOK()&&!S.cab&&!S.o3&&!S.tail")
open(p,'w').write(s)
