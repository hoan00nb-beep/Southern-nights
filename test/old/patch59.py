p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("tl:0,tail:null,","tl:0,nm:0,hz:0,hn:0,wh:0,tail:null,")
r("tl:S.tl};","tl:S.tl,nm:S.nm,hz:S.hz,wh:S.wh};")
r("name:['Nobody','He took your name.']","name:['Nobody','He laughed the whole time.']")
# ---- he takes it, and he leaves with it
r("await wait(1.8);$('#hud').style.opacity='';over('name')}","""await wait(1.6);$('#hud').style.opacity='';
S.nm=1;S.rs=0;S.wh=0;save();const C={x:-3.1,y:1.55,z:3.1};Object.assign(q,{J:null,pose:'stand',x:-1.5,z:5.3,y:0,mo:0,gape:0,smile:1.2,hr:0,hp:-.1,lean:0,hy:0,stare:1,blink:0,aR:null,aL:null});q.yaw=atan2(C.x-q.x,C.z-q.z);Object.assign(cam,{...C,...aim(C,headPos(q)),fov:44,sx:0,sy:0,roll:0});dark=1;await fade(0,.8);await giggle(1.5,q);await say(q.name,'Oh, that\\'s a good one. It fits me just right.');q.mo=0;q.gape=0;q.hr=0;await walkP(q,[[-.3,5.9],[0,7.9]],1.5,track(q,.14));A.door('swing');laugh(8,470);q.hide=1;await wait(1.4);
/* and they all look up */
const L=[PE.dol,PE.tul,...MP].filter(m=>m!==S.mark&&!m.hide);for(const m of L)if(MP.includes(m)&&m!==MP[4])m.yaw=atan2(cam.x-m.x,cam.z-m.z);for(const m of L)m.stare=1;const w=PE.tul;await camTo(1.2,{...aim(cam,headPos(w)),fov:innerHeight>innerWidth?24:15});await wait(.6);await say(w.name,'Who are you?');for(const m of L)m.stare=0;for(const m of MP)if(m!==S.mark&&!m.hide)m.yaw=m.home[2];Object.assign(pl,{x:C.x,z:C.z,yaw:cam.yaw,pitch:0});await back(.6);S.quiet=0;cut(0);cap('My name\\'s... What\\'s my name?',0,5)}
/* nobody knows you now */
async function whoAre(p,turn){cut(1);const y0=p.yaw,s0=p.stare,h0=p.hp,l0=p.look;p.stare=1;p.look=null;if(turn)await tween(.35,t=>p.yaw=y0+angd(y0,atan2(pl.x-p.x,pl.z-p.z))*t);await faceUp(p,.5,1.15);await wait(.4);await say(p.name,'Who are you?');if(!S.wh){S.wh=1;await wait(.4);await say('','It was right there on the tip of my tongue.')}Object.assign(p,{stare:s0,look:l0});p.yaw=y0;await back(.4);cut(0)}
async function judgeLaugh(){const q=rider;cut(1);S.quiet=1;await wait(.5);{const h=headPos(q),c={x:h[0]+sin(q.yaw)*2.1,y:1.6,z:h[2]+cos(q.yaw)*2.1};await camTo(1.6,{...c,...aim(c,h),fov:42,sy:-.16})}await wait(.8);await say(q.name,'Who are you?');await wait(1);
/* he already knows */let s0=q.smile;await tween(1.6,t=>{q.smile=lerp(s0,1.1,t);q.hr=.1*t;track(q,.15)()});const ha=async(d,v)=>{const n=floor(d/.2);for(let i=0;i<n;i++){A.t(R(74,92)*(1-i*.01),.17,.42*v,'sawtooth',50,i*.2);A.n(.12,.3*v,520,130,'bandpass',i*.2)}await tween(d,t=>{const w=sin(tm*31);q.mo=.6+.4*w;q.gape=.1+.1*w;q.hp=-.14+.06*w;q.hr=.14*sin(tm*5);track(q,.12)()},t=>t);q.mo=0;q.gape=0};
await ha(2.6,.8);q.hp=.05;await say(q.name,'You gave it to the little fella in the hat.');await ha(3.4,1);await tween(.5,t=>{q.hr=0;q.hp=.05*(1-t)});A.drone(0,.05);await wait(.9);await say(q.name,'Then there\\'s nobody to miss.');cam.sy=0;grinKill('name',{open:1.7,lean0:0,lean:.3,roll:.35})}""")
W=lambda fn,call:r("async function "+fn+"{","async function "+fn+"{if(S.nm===1)return "+call+";")
W("chat(m)","whoAre(m,1)");W("faceoff(m)","whoAre(m,1)");W("depTalk()","whoAre(MP[3])");W("oscTalk()","whoAre(osc)");W("corner()","whoAre(PE.cor)");W("docTalk()","whoAre(kell)");W("cutTalk()","whoAre(kell)");W("celTalk()","whoAre(PE.cor)");W("haircut()","whoAre(osc)");r("const dolores=()=>lesson(","const dolores=()=>S.nm===1?whoAre(PE.dol):lesson(");r("const tully=()=>lesson(","const tully=()=>S.nm===1?whoAre(PE.tul):lesson(");W("report()","judgeLaugh()")
W("table()","note('They all looked up at me like I had the wrong house.')")
r("async function deskTalk(){const q=t=>say(rec.name,t);","async function deskTalk(){const q=t=>say(rec.name,t);if(S.nm===1)return q('Who are you?');")
r("return go('room',-2,2.2,PI-.5).then(()=>{if(!S.met)meet()})","return go('room',-2,2.2,PI-.5).then(()=>{if(!S.met)meet();else if(S.nm===1)judgeLaugh()})")
r("canGive=()=>","canGive=()=>S.nm!==1&&")
r("return go('dep',-1.1,1.75,PI-.45).then(()=>f?depTalk():0)","return go('dep',-1.1,1.75,PI-.45).then(()=>f?(S.nm===1&&(S.sk=0),depTalk()):0)")
# ---- where he is
r("if(S.rump===2){LM.hide=1;S.hole=1}","if(S.rump===2||S.nm===1)LM.hide=1;if(S.rump===2&&!S.hz)S.hole=1;")
r("if(to==='sal'&&S.ch2)MP[4].hide=","if(to==='sal'&&S.ch2&&(S.nm===1||S.rump===2))LM.hide=1;if(to==='out'&&S.nm===1)hezSet();S.cf=0;if(to==='sal'&&S.ch2)MP[4].hide=")
r("if(to==='out'&&S.tl===1&&!S.cab)startTail(z)","if(to==='out'&&S.tl===1&&!S.cab&&S.nm!==1)startTail(z)")
r("if(S.hole||S.rump===2){","if(S.hole){");r("if(S.rump===2)for(let i=0;i<40;i++)","if(S.rump===2&&S.hole)for(let i=0;i<40;i++)")
r("l:()=>'Look in the hole',on:()=>S.rump===2,","l:()=>'Look in the hole',on:()=>S.rump===2&&S.hole,")
# gate
r("&&S.sct===1&&!S.tl&&!S.debt&&!S.cab){pl.z=cam.z","&&S.sct===1&&!S.tl&&!S.debt&&!S.cab&&S.nm!==1){pl.z=cam.z")
r("if(pl.z>14.6&&!S.conf&&(S.debt||S.sct||S.cab))","if(pl.z>14.6&&!S.conf&&(S.debt||S.sct||S.cab||S.nm===1))")
r("on:()=>S.sct===1&&!S.tl&&!S.debt&&!S.cab&&pl.x>12.4","on:()=>S.sct===1&&!S.tl&&!S.debt&&!S.cab&&S.nm!==1&&pl.x>12.4")
r("on:()=>(S.cab||S.debt||S.tl)&&","on:()=>S.nm!==1&&(S.cab||S.debt||S.tl)&&")
r("S.tl===1&&!S.cab?'There he is.':S.cab?'':'There\\'s a light way out there.');return}","S.nm===1?'':S.tl===1&&!S.cab?'There he is.':S.cab?'':'There\\'s a light way out there.');return}")
# thoughts
r("if(S.fin)return scn==='room'?'':","if(S.nm===1)return scn==='out'?S.sw>.35?'There\\'s a fire on the far side of that water.':pl.z>20?'Those little tracks go off to the right.':'He came this way.':scn==='town'?'Little boot tracks. They go south.':scn==='sal'?'Where did that little man go?':scn==='hall'||scn==='room'?'The judge would know my name. Wouldn\\'t he?':'I can\\'t remember my name.';if(S.fin)return scn==='room'?'':")
# ---- he comes for his name when you get back
r("await fade(0,2.4);await wait(1.8);const n=MP[4];if(n!==S.mark","await fade(0,2.4);await wait(1.8);await nameBack()}\n/* and Nobody gets his back too, whether he wants it or not */\nasync function nameBack(){const n=MP[4];if(n!==S.mark")
r("listen(dt);if(LM.hide&&S.rump===2)","if(S.hz===1&&mode==='play'&&!MP[4].hide&&MP[4]!==S.mark){S.hz=2;save();cut(1);S.quiet=1;const c={x:-2.4,y:1.62,z:5.3};void camTo(1.1,{...c,...aim(c,headPos(MP[4])),fov:50}).then(nameBack);return}listen(dt);if(LM.hide&&S.rump===2)")
# ---- the dance
r("/* ============ the firefly ============ */","""/* ============ he's got your name, and he's out here showing it off ============ */
const HEZ=[SWX+cos(2.7)*13.8,SWZ+sin(2.7)*13.8],SONG=()=>[[15,'"...got me a brand new name today..."'],[12.5,'"...tried it on and it fits that way..."'],[10,'"...they can guess till kingdom come..."'],[7.6,'"...'+LNAME+'. That\\'s the one..."']];
const hezSet=()=>{resetLM();Object.assign(LM,{hide:0,pose:'stand',x:HEZ[0]+1.3,z:HEZ[1],y:0,lean:0,hp:-.12,blink:0,smile:1.05,stare:0,sr:0});S.hn=0;S.dn={a:0,t:3,k:0}};
function hezDance(dt){const q=LM,D=S.dn;D.a+=dt*1.05;const w=tm*7;q.x=HEZ[0]+cos(D.a)*1.35;q.z=HEZ[1]+sin(D.a)*1.35;q.yaw=atan2(-sin(D.a),cos(D.a))+(tm%5<1.1?ease(tm%5/1.1)*2*PI:0);q.walk=1;gait(q,1.7,dt);q.y=.17*abs(sin(w*.5));q.aR=[2.1+.35*sin(w),.55,.25*sin(w*.5)];q.aL=[2.1-.35*sin(w),.55,.25*sin(w*.5)];q.hr=.24*sin(w*.5);q.mo=.35+.35*sin(w*1.6);q.gape=.05+.05*sin(w*1.6)}
function hezTick(dt){if(S.nm!==1||!S.dn)return;hezDance(dt);const D=S.dn,d=hypot(HEZ[0]-pl.x,HEZ[1]-pl.z);if((D.t-=dt)>0)return;if(d>24)return;D.t=4.1;
/* the closer you are, the more of it you can make out */
let i=-1;for(let j=0;j<4;j++)if(d<SONG()[j][0])i=j;if(i>2&&S.hn)i=D.k++%4;const v=.13*clamp(1.15-d/24)+.01,o=[[0,3,5,7,5,3,0,-2],[0,3,5,7,10,7,5,3],[7,5,3,5,7,5,3,0],[0,3,5,3,7,5,3,0]][max(0,i)];o.forEach((n,j)=>A.t(233*2**(n/12)*R(.99,1.01),.24,v,'triangle',233*2**((n+(j%3?0:1))/12),j*.27));if(i<0)return;cap(SONG()[i][1],0,3.7);if(i===3&&!S.hn){S.hn=1;S.nameK=1;save();A.bell()}}
/* his fire. You can see it from the other side of the water */
const LOGS=[0,1,2,3,4].map(i=>[i*1.26,.3+.05*(i%2)]);
function hezDraw(){if(S.nm!==1&&!S.cf||(S.sw||0)<.05&&cam.x>-6)return;const[x,z]=HEZ;for(const[a,q]of LOGS)draw(MS.tube,'wood',mul(T(x+cos(a)*q*.5,.06,z+sin(a)*q*.5),RY(-a),RZ(1.25),Sc(.05,.55,.05)),[.2,.13,.1]);gl.uniform1f(U.fd,.022);for(let i=0;i<30;i++){const[a,q,o,v,k]=FT[i],u=(o+tm*v*(calm?.5:1))%1,e=(1-u*.8)*k*.8,rr=lerp(q*.8,q*.2,u);draw(FLM,'white',mul(T(x+sin(a+u)*rr,u*.95+.05,z+cos(a+u)*rr),RY(a+tm*3),Sc(.17*e,.36*e,.17*e)),u<.25?[1,.88,.42]:u<.6?[1,.5,.1]:[.72,.16,.05],1)}
gl.uniform1f(U.fd,0);const p=[x,.72,z],a=aim(cam,p),K=hypot(cam.x-x,cam.z-z),fl=.85+.1*sin(tm*9)+.05*sin(tm*23);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.depthMask(false);draw(haloM,'halo',mul(T(...p),RY(a.yaw+PI),RX(a.pitch),Sc(1.45*max(1,K/13))),[.6*fl,.29*fl,.08*fl],1);gl.depthMask(true);gl.disable(gl.BLEND);gl.uniform1f(U.fd,lerp(.05,.068,S.sw||0));if(!LM.hide)person(LM)}
/* you heard him, and he knows it */
async function hezBack(){const me=run,q=LM,N=q.name;cut(1);S.quiet=1;S.cf=1;SING.stop(.4);if(S.si)Object.assign(S.si,{s:0,t:0,up:0,k:0});const b=aim(cam,[HEZ[0],.9,HEZ[1]]);await camTo(.7,{...b,fov:46});await tween(.7,()=>hezDance(dtNow),t=>t);let on=1;void tween(30,()=>{if(on)hezDance(dtNow)},t=>t);await say('','"'+LNAME+'."');on=0;tw=tw.filter(w=>w.d!==30);
/* everything stops */
A.drone(0,.03);Object.assign(q,{walk:0,mo:0,gape:0,smile:.1,hr:0,y:0});const a1=q.aR.slice(),a2=q.aL.slice();await wait(.9);const yc=()=>atan2(cam.x-q.x,cam.z-q.z),y0=q.yaw=angd(0,q.yaw),dy=angd(y0,yc());await tween(1.1,t=>{q.hy=clamp(dy,-1.5,1.5)*t;q.aR=a1.map(v=>v*(1-t*.6));q.aL=a2.map(v=>v*(1-t*.6));track(q,.12)()});q.stare=1;q.es=.027;const h0=q.hy;await tween(.4,t=>{q.yaw=y0+dy*t;q.hy=h0*(1-t)});const f=yc(),C={x:q.x+sin(f+.1)*1.9,y:1.12,z:q.z+cos(f+.1)*1.9};q.aR=q.aL=null;await camTo(.8,{...C,...aim(C,headPos(q)),fov:42});q.yaw=yc();
let sh=1;void tween(90,()=>{if(sh){q.hr=calm?0:sin(tm*41)*.045;q.lean=-.08}},t=>t);await say(N,'You heard that? How much of that did you hear?',['All of it']);A.t(520,.5,.12,'triangle',300);q.aR=[.8,1.5,.3];q.aL=[.8,1.5,.3];await say(N,'No. No, no, no. Don\\'t say it again. Please don\\'t say it.');
/* he can't get rid of it fast enough */
q.aR=[1.35,.4,.1];q.aL=[1.35,.4,.1];q.mo=1;q.gape=.2;await say(N,'Here! Take it! It never fit me anyhow!');A.n(1.7,.3,3600,300,'bandpass');A.t(70,1.7,.16,'sine',420);const f0=cam.fov;await tween(1.6,t=>{q.gape=.2+.35*sin(t*PI);cam.fov=lerp(f0,58,t);dark=1-.85*sin(t*PI);track(q,.1)()},t=>t);dark=1;q.gape=0;q.mo=0;A.bell();S.nm=2;S.hz=1;S.rump=2;S.nameK=1;save();await camTo(.4,{fov:46});await say('','There it is. I remember.');
/* and he's gone */
await say(N,'Take all of them! I don\\'t want any of them!');sh=0;tw=tw.filter(w=>w.d!==90);q.hr=0;const e=atan2(HEZ[1]-SWZ,HEZ[0]-SWX),far2=k=>[SWX+cos(e+.12)*k,SWZ+sin(e+.12)*k];q.lean=.3;q.aR=[2.3,.5,.2];q.aL=[2.3,.5,.2];q.mo=1;q.gape=.2;A.wail();laugh(5,640);await walkP(q,[far2(17.5),far2(30)],4.6,track(q,.2));q.hide=1;A.s('settle',.5);await wait(1.2);if(run!==me)return;S.cf=2;S.quiet=0;await back(.7);cut(0);cap('Mine wasn\\'t the only name he had.',0,5)}
/* little boots, all the way out there */
const bootM=(f,n)=>mk(d=>{for(let i=0;i<n;i++){const[x,z]=f(i),[X,Z]=f(i+.5),l=hypot(X-x,Z-z)||1,u=(X-x)/l,v=(Z-z)/l,s=i%2?.1:-.1,cx=x+v*s,cz=z-u*s,q=(a,b)=>[cx+u*a+v*b,.026,cz+v*a-u*b];d.quad(q(-.09,-.042),q(-.09,.042),q(.1,.05),q(.1,-.05),[.2,.11,.09]);}}),bootT=bootM(i=>[.35*sin(i*.35),-12.2+i*.52],56),bootO=bootM(i=>{const z=.4+i*.52,e=swT(-2);if(z<e)return[path(z)+(z>e-4?-(z-e+4)*.5:.25),z];const x=-2-(z-e);return[x,swT(x)]},84);
/* ============ the firefly ============ */""")
r("flyTick(dt);if(S.tail)","flyTick(dt);hezTick(dt);if(S.tail)")
r("swDraw();flyDraw();if(S.tail","swDraw();flyDraw();hezDraw();if(S.nm===1)draw(bootO,'white',ID);if(S.tail")
r("if(S.tw)person(MP[4]);if(S.chase){person(MP[4]);","if(S.tw)person(MP[4]);if(S.nm===1)draw(bootT,'white',ID);if(S.chase){person(MP[4]);")
r("kell,PE.cor,...(S.nc?[MP[4]]:[])]","kell,PE.cor,...(S.nc?[MP[4]]:[]),...(scn==='out'?[LM]:[])]")
r("if(q&&(q.k>.05||q.m>1))li.push(","if((S.nm===1||S.cf)&&k>.05)li.push([HEZ[0],.9,HEZ[1],9,1.9*fl,.95*fl,.35*fl]);if(q&&(q.k>.05||q.m>1))li.push(")
r("{x:0,z:OZ-.1,r:2.3,l:()=>'Go in'","{x:HEZ[0],z:HEZ[1],y:.7,r:4.8,l:()=>'Say his name',on:()=>S.nm===1&&S.hn,f:hezBack},{x:HEZ[0],z:HEZ[1],y:.3,r:2.4,l:()=>'Look at the fire',on:()=>S.cf===2,f:()=>note('It\\'s already going out. He left a boot behind.')},{x:0,z:OZ-.1,r:2.3,l:()=>'Go in'")
# skip list
r("['The walk to the cabin',","['Who are you?','He took your name, and nobody knows you. Don\\'t go see the judge.',{...DONE,doc:1,cutr:1,cel:1,door:4,nm:1},()=>go('sal',0,4.6,PI)],\n['The dance in the swamp','The little man\\'s out there with your name.',{...DONE,doc:1,cutr:1,cel:1,door:4,nm:1},()=>go('out',path(26.5),26.5,-.7)],\n['The walk to the cabin',")
r("if(!S.o5&&pl.x<-4.4","if(!S.o5&&S.nm!==1&&pl.x<-4.4")
r("&&S.fill>.02)li[2]=[","&&S.fill>.02)li[scn==='out'?min(5,li.length):2]=[")
open(p,'w').write(s)
