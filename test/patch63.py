p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("pk:0,lb:null,","pk:0,lb:null,ev:0,vt:0,tg:null,sg:0,gfl:null,pool:0,")
r("pk:S.pk","pk:S.pk,ev:S.ev")
r("law:['Shot dead',","sly:['Shot dead','Nobody knew you were down there.'],law:['Shot dead',")
# ---- asking about him starts it
r("await q('The good doctor is always busy. Leave him be.')}","await q('The good doctor is always busy. Leave him be.');if(!S.ev)S.ev=1;save()}")
r("async function go(to,x,z,yaw,t){","async function go(to,x,z,yaw,t){if(to==='town'&&S.ev===1){S.ev=2;t='I\\'m worn out. I ought to get some rest.'}")
# ---- the last night waits for him
r("(S.conf||S.sv===2)&&S.cutr)","(S.conf||S.sv===2)&&S.cutr&&!(S.el&&S.ev<7))")
# ---- thoughts
r("if(!S.conf&&!S.sv&&!S.debt&&(S.sct===1||S.sct===2)&&","if(S.pk&&S.ev<7&&!(S.debt&&!S.conf)){const e=S.ev,T=scn,A1=/town|sal|lob|hall|my/.test(T);if(e===0&&/cel|sal|town/.test(T))return T==='cel'?'I could ask Mr. Sly about the doctor.':'Mr. Sly hears about everything. Maybe he knows what the doctor\\'s up to.';if(e===2&&A1)return T==='my'?'That bed looks good.':'I ought to get some rest.';if(e===3&&A1)return T==='my'?'He dropped something.':'Something fell out of his pocket last night.';if(e===4&&(A1||T==='doc'))return T==='doc'?'I want to hear him explain this.':'The doctor works for Mr. Sly.';if(e>4&&T==='cel')return'It\\'s too quiet back there.';if(e>4&&A1)return e===5?'Somebody with a badge ought to know about this.':'He said to leave it alone.'}\nif(S.ev<7&&!S.conf&&!S.sv&&!S.debt&&(S.sct===1||S.sct===2)&&")
r("if(scn==='cel'&&S.cutr&&S.wall>.9&&!S.pot&&S.badge","if(S.ev<5&&scn==='cel'&&S.cutr&&S.wall>.9&&!S.pot&&S.badge")
# ---- bed
i=s.index("l:()=>'Go to sleep',on:()=>S.cu&&!S.slept,f:sleep}");s=s.replace("l:()=>'Go to sleep',on:()=>S.cu&&!S.slept,f:sleep}","l:()=>'Go to sleep',on:()=>S.cu&&!S.slept||S.ev===2,f:()=>S.ev===2?knock():sleep()},{x:1.2,z:1.95,r:1.7,l:()=>'Pick it up',on:()=>S.ev===3,f:pickLabel}")
# ---- the label, a gun flash
r("const ELXM=mk(","const LBLM=mk(g=>{for(const z of[.001,-.001])g.quad([-.12,-.075,z],[.12,-.075,z],[.12,.075,z],[-.12,.075,z],[.9,.84,.66]);for(const e of[.004,-.004]){for(let i=0;i<3;i++)g.box(-.02+(i%2)*.012,.028-i*.032,e,.16-(i%2)*.035,.009,.001,[.24,.17,.13]);g.box(0,.058,e,.22,.005,.001,[.5,.24,.18]);g.box(0,-.068,e,.22,.005,.001,[.5,.24,.18])}});\nconst ELXM=mk(")
r("S.show==='elx'?ELXM:STAR,","S.show==='elx'?ELXM:S.show==='lbl'?LBLM:STAR,")
r("M=S.show==='elx'?","M=S.show==='elx'||S.show==='lbl'?")
r("S.show==='key'?.56:.62)","S.show==='key'?.56:S.show==='lbl'?1:.62)")
# ---- sitting on a floor, and a wound
r("k=-lift*1.35+lerp(-J.w*(.06+.85*((1+cos(q))/2)**2.4),-1.42,k0),A=mul(r,T(s*.085*w+J.sx,hip,0),RZ(-J.sx/.83*(1-k0)),RX(-a))","k=p.flo?(s>0?-1.25:-.12):-lift*1.35+lerp(-J.w*(.06+.85*((1+cos(q))/2)**2.4),-1.42,k0),A=mul(r,T(s*.085*w+J.sx,hip,0),RZ(-J.sx/.83*(1-k0)+(p.flo?s*.16:0)),RX(-(p.flo?s>0?2.02:1.5:a)))")
r("if(p.round){draw(MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);","if(p.bld)draw(MS.ball,'white',mul(t,T(.02,p.bld[1],p.bld[2]),Sc(.075*p.bld[0],.09*p.bld[0],.017)),[.34,.015,.015],.06);\nif(p.round){draw(MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);")
# ---- the doctor
r("if(!S.hyde)while(1){const L=Q.map(","if(S.ev===4){if(await showLabel(p))return}\nif(!S.hyde)while(1){const L=Q.map(")
r("{get x(){return kell.x},get z(){return kell.z},r:2.1,l:()=>'Talk to the doctor',f:docTalk}","{get x(){return kell.x},get z(){return kell.z},r:2.1,l:()=>'Talk to the doctor',on:()=>S.ev<5,f:docTalk}")
r("r:3,l:()=>S.od?'Go in':'Try the door',f:()=>{if(S.od)","r:3,l:()=>S.od&&S.ev<5?'Go in':'Try the door',f:()=>{if(S.ev>=5){A.lock();return note(S.ev<7?'Locked. The lamp\\'s still on in there.':'Locked. The lamp burned out.')}if(S.od)")
r("doc:()=>S.doc?S.cutr&&S.el<2?","doc:()=>S.ev>4?'':S.doc?S.cutr&&S.el<2?")
# ---- the deputy
r("await faceUp(p,.6,1.2,42);\nif(S.badge){","await faceUp(p,.6,1.2,42);\nif(S.ev===5&&S.tr>0){await tellHale(p,q);await back(.4);cut(0);return}if(S.ev===6&&S.badge){await q('Stay out of that cellar.');await back(.4);cut(0);return}\nif(S.badge){")
r("hide:to==='dep'?0:1,x:.25,z:-.9,","hide:to==='dep'&&S.ev<7?0:1,flo:0,bld:null,dead:0,x:.25,z:-.9,")
r("return go('dep',-1.1,1.75,PI-.45).then(","return go('dep',-1.1,1.75,PI-.45,S.ev>=7?'It\\'s quiet in here.':'').then(")
r("()=>f?(S.nm===1","()=>f&&S.ev<7?(S.nm===1")
# ---- the cellar
r("stare:0,ges:0,hide:S.hyde?1:0,walk:0})","stare:0,ges:0,hide:S.hyde||S.ev===5||S.ev===6?1:0,walk:0,tip:0,bld:null,hsz:0,dead:0})")
r("asDoc=()=>Object.assign(kell,{J:null,","asDoc=()=>Object.assign(kell,{J:null,tip:0,bld:null,hsz:0,dead:0,")
r("const inCel=()=>{asCut();","const inCel=()=>{asCut();S.sg=S.pool=0;S.gfl=null;")
r("hide:0,stare:0,look:null,walk:0})};\nconst dim=","hide:0,stare:0,look:null,walk:0});if(S.ev>=7)laidOut()};\nconst dim=")
r("const pen=dt=>{if(kell.hide||","const pen=dt=>{if(S.ev>=5||kell.hide||")
r("if(scn==='cel'&&!S.cutr&&!S.hyde&&pl.z<-8.4){meetCut();return}","if(scn==='cel'&&!S.cutr&&!S.hyde&&pl.z<-8.4){meetCut();return}if(scn==='cel'&&(S.ev===5||S.ev===6)&&pl.z<-8.85){slyEnd();return}")
r("on:()=>S.cutr||S.hyde,f:()=>kell.hide?note(","on:()=>(S.cutr||S.hyde)&&S.ev<7,f:()=>kell.hide?note(")
r("on:()=>S.wall<.5,f:wallOpen},","on:()=>S.wall<.5,f:wallOpen},{x:-1,z:-8.3,y:.6,r:1.5,l:()=>'Look at the deputy',on:()=>S.ev>=7,f:()=>note('Deputy Hale. He came down here anyway.')},{x:.6,z:-9.3,y:.2,r:1.5,l:()=>'Look at the doctor',on:()=>S.ev>=7,f:()=>note('Mr. Sly\\'s coat is three sizes too big for him.')},{x:-.35,z:-10,y:.9,r:1.6,l:()=>'Take the bottle',on:()=>S.ev>=7&&S.vq&&!S.pot,f:async()=>{cut(1);S.show='bot';A.s('glass',.5,1.2);S.pot=1;save();await say('','The one he wouldn\\'t stop bragging about. A whole new face.');S.show=0;await back(.3);cut(0);cap('Who would want this?',0,5)}},")
r("await say(p.name,S.cutr?'You met him, then.","await say(p.name,S.ev>=7?'I didn\\'t hear anything. You didn\\'t either.':S.cutr?'You met him, then.")
r("if(scn==='cel'){person(PE.cor);person(kell);","if(scn==='cel'){person(PE.cor);person(kell);if(S.sg||S.ev>=7)endDraw();")
r("...(scn==='out'?[LM]:[])])","...(scn==='out'?[LM]:[]),...(scn==='cel'?[MP[3]]:[])])")
r("if(S.dh)doorHand(S.dh);","if(S.dh)doorHand(S.dh);if(S.vt)person(kell);{const g=S.tg||(S.ev===3?{x:1.25,y:.02,z:1.95,a:0,b:0}:null);if(g)draw(LBLM,'white',mul(T(g.x,g.y,g.z),RY(.5+g.a),RX(-PI/2+g.b)),ONE,.25)}")
r("if(town&&S.ud>0)","if(S.vt&&!kell.hide){const n=kell,d=hypot(cam.x-n.x,cam.z-n.z)||1,e=min(1,d*.5)/d;li[min(5,li.length)]=[lerp(n.x,cam.x,e)+.4,1.75,lerp(n.z,cam.z,e),3.3,1.5,1.12,.8]}if(S.sg)li[min(5,li.length)]=S.gfl?[...S.gfl,7,6,4.6,2.6]:[S.sg===2?-.9:.2,1.9,-8.9,4,1.25,.95,.68];\nif(town&&S.ud>0)")
# ---- skip list
r("['The deputy\\'s room','You bought the key off the judge.'","['A knock at the door','You asked Mr. Sly about the doctor.',{...DONE,doc:1,cutr:1,cel:1,door:4,el:3,cat:1,pk:1,ev:2},()=>go('my',1.5,2.1,PI)],\n['The label','Go show it to the doctor.',{...DONE,doc:1,cutr:1,cel:1,door:4,el:3,cat:1,pk:1,ev:4},()=>go('doc',0,2.6,PI)],\n['Alone with Mr. Sly','The deputy told you not to go down there.',{...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,el:3,cat:1,pk:1,ev:6},()=>go('cel',0,-3.6,PI)],\n['The deputy\\'s room','You bought the key off the judge.'")
# ======== the scenes
r("/* ============ the undertaker's cat ============ */",r"""/* ============ Mr. Sly pays a visit ============ */
const thump=(n,v=1)=>{for(let i=0;i<n;i++){A.n(.1,.95*v,330,70,'lowpass',i*.3);A.t(92,.15,.55*v,'sine',48,i*.3)}rumble(180,.4*v,.1)};
async function knock(){const me=run,p=kell,bed={x:-2.15,y:.92,z:-2.35},BAR=()=>{A.n(.12,1,900,90);A.t(80,.3,.8,'square',36);A.s('door2',1,.8);shake=calm?0:.02;rumble(400,1,.6)};cut(1);await camTo(1.6,{...bed,yaw:.1,pitch:.5,fov:60});await camTo(1,{pitch:1.25});await fade(1,1.6);S.nt=1;S.cur=1;S.quiet=1;A.drone(0,1);
asCut();Object.assign(p,{hide:1,x:1.5,z:3.26,y:0,yaw:PI,pose:'stand',lean:.24,hp:-.1,stare:1,look:null,htilt:.08,smile:0});await wait(2.4);Object.assign(cam,{...bed,yaw:.1,pitch:1.2});await fade(0,2);await wait(.8);thump(3,.8);await wait(1.5);await camTo(1.1,{...aim(cam,[1.5,1.15,3]),fov:46});await wait(.8);thump(3,1.1);await wait(1.3);
const k=await say('','Somebody\'s at the door.',['Answer it','Stay in bed']);
if(k===0){await camTo(1.2,{y:1.55,pitch:-.05});await camTo(2.2,{x:1.42,z:1.85,y:1.6,yaw:0,pitch:0,fov:56});await wait(.6);for(let i=0;i<4;i++)A.t(R(170,260),.22,.05,'sawtooth',R(140,300),i*.2);S.vt=1;await tween(1.1,t=>S.yd=.2*t);await wait(.5);
/* he doesn't wait to be asked */BAR();p.hide=0;const z0=cam.z;tween(.45,t=>{cam.z=lerp(z0,.15,t);cam.x=lerp(1.42,1.15,t)});await tween(.14,t=>S.yd=lerp(.2,1.75,t));shake=0;await walkP(p,[[1.46,2.3],[1.32,1.35]],1.7,track(p,.2));p.lean=.1}
else{await camTo(1,{...aim(cam,[1.5,1.2,3])});await wait(1.7);thump(2,1.5);await wait(1.7);S.vt=1;p.hide=0;BAR();await tween(.13,t=>S.yd=1.75*t);await tween(.25,t=>shake=calm?0:.02*(1-t));shake=0;await tween(.8,track(p,.12));await wait(.7);await walkP(p,[[1.2,1.5],[-.1,-.35],[-.98,-1.5]],1.0,track(p,.13));camTo(.8,{pitch:cam.pitch,fov:54})}
{const y0=p.yaw;await tween(.45,t=>{p.yaw=y0+angd(y0,atan2(cam.x-p.x,cam.z-p.z))*t;p.lean=lerp(.1,k?.42:.2,t);track(p,.2)()})}await camTo(.5,{...aim(cam,headPos(p)),fov:k?52:44,sy:-.14});await wait(.5);
await say(p.name,'You\'ve been meddling.');await say(p.name,'Poking around. Looking in windows. Asking after folks who\'ve got nothing to do with you.');await tween(.6,t=>{p.lean=lerp(k?.42:.2,k?.52:.34,t);p.hr=.1*t;track(p,.2)()});await say(p.name,'I\'m keeping my eyes on you.');await wait(.6);cam.sy=0;
/* on his way out */await tween(.5,t=>{p.lean=.1*t+.3*(1-t);p.hr=.1*(1-t)});p.stare=0;let dr=0;const fall=()=>{dr=1;const x=p.x-.12,z=p.z-.1;S.tg={x,y:1.05,z,a:0,b:1};void tween(1.5,t=>{const u=t;Object.assign(S.tg,{x:lerp(x,1.25,u)+.09*sin(u*13)*(1-u),y:lerp(1.05,.02,u*u*.55+u*.45),z:lerp(z,1.95,u),a:4*(1-u),b:.9*sin(u*13)*(1-u)})},t=>t)},fol=()=>{if(!dr&&p.z>(k?1.35:1.75))fall();if(dr){const a=aim(cam,[S.tg.x,S.tg.y,S.tg.z]);cam.yaw+=angd(cam.yaw,a.yaw)*.08;cam.pitch+=(a.pitch-cam.pitch)*.08}else track(p,.1)()};
await walkP(p,k?[[-.1,-.35],[1.2,1.5],[1.5,2.4],[1.5,3.4]]:[[1.4,1.9],[1.5,2.5],[1.5,3.4]],1.2,fol);p.hide=1;S.vt=0;if(!dr)fall();await tween(.3,t=>S.yd=1.75*(1-t));S.yd=0;A.s('door1',.9,.9);thump(1,.6);await tween(1,fol);await camTo(1,{...aim(cam,[1.25,.02,1.95]),fov:k?16:30});await wait(1.4);await fade(1,1.8);if(run!==me)return;
S.tg=null;S.nt=0;S.quiet=0;S.ev=3;save();await wait(1.8);Object.assign(cam,{x:-1.05,z:-.9,y:1.62,yaw:.7,pitch:0,fov:62,sx:0,sy:0});await fade(0,1.8);cut(0);cap('He dropped something.',0,4)}
async function pickLabel(){cut(1);const c={x:lerp(cam.x,1.25,.5),y:1.05,z:lerp(cam.z,1.95,.5)-.1};await camTo(.7,{...c,...aim(c,[1.25,.02,1.95]),fov:46});S.ev=4;S.show='lbl';A.card();await wait(.5);await say('','"Abrams. One spoonful. No more than that."');await say('','That\'s off the jar I brought the doctor.');S.show=0;await wait(.7);await say('','No.');await say('','The doctor works for Mr. Sly.');save();await back(.5);cut(0)}
/* he has an answer for everything */
async function showLabel(p){const q=(t,o)=>say(p.name,t,o);if(await q('What can I do for you?',['Show him the label','Never mind'])!==0){await q('Any time. The door\'s always open.');await back(.4);cut(0);return 1}
S.show='lbl';A.card();await wait(1.2);S.show=0;S.quiet=1;p.ges=0;await wait(.8);await q('Now where did you find that?',['It fell out of Mr. Sly\'s pocket']);await wait(.4);await q('Well. That\'s a coincidence, I\'m sure. I\'ve never met the man.',['In a town this small, you two have never met?']);await tween(1.3,t=>p.hp=.2*abs(sin(t*PI*2)));p.hp=0;const k=await q('Quite unbelievable, isn\'t it?',['I don\'t believe you','I guess so']);if(k===1){S.quiet=0;p.ges=1;await q('You get some rest, now.');await back(.4);cut(0);return 1}
/* and that's the end of the nice doctor */A.drone(.25,1);const s0=p.smile,f0=cam.fov;await tween(1.1,t=>{p.smile=lerp(s0,0,t);track(p,.1)()});await wait(.6);cam.sy=0;await tween(1.5,t=>{p.lean=.3*t;p.hp=-.18*t;p.hr=.08*t;p.lens=t;cam.fov=lerp(f0,30,t);track(p,.14)()});await q('Then do something about it.');A.drone(0,.6);await wait(.7);const y0=p.yaw;await tween(1.2,t=>{p.lean=.3*(1-t);p.hp=-.18*(1-t);p.hr=.08*(1-t);p.yaw=y0+PI*t});p.stare=0;p.look=null;S.ev=5;S.quiet=0;save();await back(.5);cut(0);cap('He\'s done talking to me.',0,4);return 1}
/* the only law in town */
async function tellHale(p,q){if(await q('What is it? You look like you saw something.',['The doctor works for Mr. Sly','It\'s nothing'])!==0)return;await wait(.5);await q('Doc Abrams? He sat up two nights with me when I had the fever.',['Show him the label']);S.show='lbl';A.card();await wait(1.4);S.show=0;await tween(.6,t=>p.hp=.2*t);await wait(.6);await tween(.4,t=>p.hp=.2*(1-t));await q('Oh, Lord.');await q('Listen to me. That\'s too dangerous. You leave Mr. Sly alone, you hear? Don\'t you go down there.');const k=await q('Tell me you won\'t.',['I won\'t','I can\'t do that']);S.ev=6;save();if(k===1)await q('Then I can\'t help you. I\'m sorry. I can\'t.');await tween(.6,t=>p.hy=.8*t);await wait(.8);await tween(.5,t=>p.hy=.8*(1-t));await say('','He keeps looking at his gun belt.')}
/* ============ down in his office ============ */
const HB=()=>Object.assign(MP[3],{J:null,hide:0,flo:1,pose:'sit',x:-1.02,z:-8.2,y:-.4,yaw:PI-.12,lean:-.06,hold:null,look:null,stare:0,walk:0,gape:0,mo:0,smile:0,bld:[1.25,.14,.105]});
function laidOut(){Object.assign(kell,{J:null,...SLYS,h:1.0,w:1.24,limb:1.34,hs:.9,hsz:.62,name:BAD,f:KF[0],tash:1,hat:null,x:-.5,z:-9.3,y:.13,yaw:-PI/2,tip:-1.5,pose:'stand',acc:[['kerch',[.86,.8,.66]],['chain',GOLD]],hide:0,dead:1,lean:0,hp:.12,hr:.25,hy:.2,aR:[.35,.5,.35],aL:[.25,.7,.4],stare:0,look:null,bld:[1.2,.32,.13],smile:0,mo:0});HB();Object.assign(MP[3],{dead:1,hp:.55,hr:.16,aR:[.25,.75,.12],aL:[.1,.2,.2]});S.pool=1}
function endDraw(){person(MP[3]);const k=S.pool;if(k>0){for(const[x,z,a,b]of[[-1.0,-8.5,.4,.33],[.42,-9.22,.36,.42]])draw(MS.ball,'white',mul(T(x,.004,z),Sc(a*k,.006,b*k)),[.2,.012,.012],.05);draw(MS.hat,'cloth',mul(T(1.2,.02,-8.72),RY(.8),RZ(.1)),SHAT)}
if(S.gfl){const g=S.gfl;draw(MS.ball,'white',mul(T(...g),Sc(.11)),[1,.92,.6],1);for(let i=0;i<7;i++)draw(MS.cube,'white',mul(T(...g),RY(i*.9),RX(i*1.7),Sc(.02,.3,.02)),[1,.8,.35],1)}
if(S.ev>=7&&S.vq&&!S.pot)draw(BOTM,'white',mul(T(-.35,.91,-9.98),RY(.3),Sc(.85)),ONE,.25)}
async function slyEnd(){const me=run,p=kell,D=MP[3],tall=innerHeight>innerWidth,F=v=>tall?v+16:v,q=(t,o)=>say(p.name,t,o),told=S.ev===6;cut(1);S.quiet=1;A.drone(.06,.6);asCut();Object.assign(p,{hide:0,x:0,z:-7.92,y:0,yaw:PI,pose:'stand',lean:.2,hp:-.1,stare:1,look:null,htilt:.08});D.hide=1;S.sg=1;
await camTo(.7,{x:-.1,z:-9.3,y:1.6,yaw:PI,pitch:-.16,fov:56});await wait(1);A.s('wood3',1.1,.8);await wait(.75);
/* he was behind you */
const up=()=>{const h=headPos(p);return[h[0],h[1]-.12,h[2]]};await camTo(.7,{...aim(cam,up()),fov:F(54)});A.t(1180,2,.05,'sine',1230);await wait(.8);await q('You don\'t know what\'s good for you.');await q('Why are you even here?');
/* he walks you away from the door */
void camTo(1.6,{x:-.6,z:-9.32});await walkP(p,[[.45,-8.4],[1.02,-8.8]],.75,track(p,.17));p.yaw=atan2(cam.x-p.x,cam.z-p.z);await camTo(.5,{fov:F(46)});await q('What\'s the judge want with you?');await walkP(p,[[.42,-9.02]],.6,track(p,.2));{const y0=p.yaw;await tween(.3,t=>{p.yaw=y0+angd(y0,atan2(cam.x-p.x,cam.z-p.z))*t;track(p,.2)()})}
await tween(.7,t=>{p.lean=.2+.12*t;p.hr=.08*t;track(p,.2)()});await q('Well.');await tween(1,t=>{p.smile=.8*t;track(p,.2)()});const co=[.55,2.05,-.55];await q('He\'ll have to do without his little errand boy.');await tween(.8,t=>{p.aR=co.map((v,i)=>lerp([.2,.4,.1][i],v,t));track(p,.15)()});await wait(.5);
const flash=()=>{const h=p.hand;S.gfl=null;A.shot();rumble(500,1,1)};
if(!told){p.hold='gun';A.t(190,.06,.5,'square',120);await tween(.35,t=>{p.aR=co.map((v,i)=>lerp(v,[1.42,.1,-.05][i],t));p.lean=.32-.2*t});await wait(.7);flash();dark=4;await tween(.07);$('#fade').style.opacity=1;dark=1;p.hold=null;await wait(2.2);if(run===me)over('sly');return}
/* somebody else is down here */
A.drone(0,.02);A.t(210,.05,.4,'square',140);A.n(.05,.8,2600,900);tween(.25,t=>{p.smile=.8*(1-t)});await say('Deputy Hale','FREEZE!');
const a0=atan2(p.x,p.z+7.88);Object.assign(D,{J:null,hide:0,flo:0,bld:null,dead:0,pose:'stand',x:0,y:0,z:-7.88,yaw:a0,hold:'gun',aR:[1.42,.1,-.05],aL:null,lean:.05,hp:.05,hr:0,hy:0,stare:0,look:null,walk:0});let sh=1;void tween(150,()=>{if(sh){D.aR=[1.42+(calm?0:.018*sin(tm*29)),.1,-.05+(calm?0:.018*sin(tm*23))]}},t=>t);
{const C={x:1.24,y:1.72,z:-9.8};Object.assign(cam,{...C,...aim(C,[.16,1.42,-8.2]),fov:F(50),sx:0,sy:0})}await wait(1.7);await tween(.8,t=>p.hy=.5*t);await wait(.5);
/* from the side, so you see both of them do it */{const C={x:-1.42,y:1.6,z:-9.42};Object.assign(cam,{...C,...aim(C,[.35,1.42,-8.5]),fov:tall?92:54})}const y0=p.yaw,y1=atan2(D.x-.62,D.z+9.3),sx=p.x,sz=p.z;await tween(.5,t=>{p.x=lerp(sx,.62,t);p.z=lerp(sz,-9.3,t);p.yaw=y0+angd(y0,y1)*t;p.hy=.5*(1-t);if(t>.3)p.hold='gun';p.aR=co.map((v,i)=>lerp(v,[1.42,.1,-.05][i],t));p.lean=.32*(1-t)});
const muz=n=>[n.x+sin(n.yaw)*.92*n.h-cos(n.yaw)*.2*n.w,1.27*n.h,n.z+cos(n.yaw)*.92*n.h+sin(n.yaw)*.2*n.w];S.gfl=muz(p);A.shot();rumble(600,1,1);dark=2.2;shake=calm?0:.05;await tween(.07);S.gfl=muz(D);A.shot();await tween(.07);S.gfl=null;dark=1;sh=0;tw=tw.filter(w=>w.d!==150);D.bld=[.7,.14,.105];p.bld=[.7,.32,.13];
await tween(.3,t=>{shake=calm?0:.05*(1-t);D.lean=.05+.3*t;D.x=-.28*t;D.aR=[lerp(1.42,.5,t),lerp(.1,.9,t),.1];p.lean=-.2*t;p.hp=-.1*t});shake=0;A.t(2350,5,.03,'sine',2330);await wait(1);
/* he goes first */
D.hold=null;A.s('wood1',.7);const px=p.x,pz=p.z,py=p.yaw;HB();{const C={x:.3,y:1.74,z:-7.15};Object.assign(cam,{...C,...aim(C,[.2,1.02,-9.2]),fov:F(58)})}await tween(1.5,t=>{p.x=lerp(px,-.5,t);p.z=lerp(pz,-9.3,t);p.yaw=py+angd(py,-PI/2)*t;p.walk=.4;p.ph+=dtNow*3;p.hr=.2*sin(t*7);p.lean=-.2+.45*t;p.aR=[lerp(1.42,.3,t),lerp(.1,.5,t),.1];if(t>.4&&p.hold){p.hold=null;A.s('wood2',.9)}p.bld=[.7+.4*t,.32,.13]});p.walk=0;await wait(.3);await tween(.62,t=>{p.tip=-1.5*t;p.y=.13*t;p.lean=.25*(1-t);p.hr=.1*t},t=>t*t);A.n(.35,1,260,60);A.t(50,.4,.8,'sine',30);shake=calm?0:.03;p.hat=null;S.pool=.15;await tween(.3,t=>shake=calm?0:.03*(1-t));shake=0;await wait(1);
/* and he isn't who he was */
{const C={x:.62,y:1.5,z:-8.3};await camTo(1.3,{...C,...aim(C,[.72,.15,-9.3]),fov:F(48)})}await wait(.4);const B={h:1.0,w:1.24,limb:1.34,hs:.9};let sw=0,ck=0;p.acc=[['kerch',[.86,.8,.66]],['chain',GOLD]];await tween(3.4,t=>{for(const i in B)p[i]=lerp(SLYS[i],B[i],t);p.hsz=lerp(1,.62,t);S.pool=lerp(.15,.75,t);const f=floor(t*8);if(f!==ck){ck=f;A.crack()}p.hr=.1+(calm?0:.1*sin(tm*34)*(1-t));p.lean=calm?0:.05*sin(tm*21)*(1-t);if(t>.55&&!sw){sw=1;Object.assign(p,{f:KF[0],tash:1,sk:null})}dark=t>.5&&t<.6?.25:1},t=>t);dark=1;Object.assign(p,{dead:1,lean:0,hr:.25,hp:.12,hy:.2,aR:[.35,.5,.35],aL:[.25,.7,.4]});await wait(1.3);await say('','It\'s Doctor Abrams.');
/* the deputy */
HB();A.n(.5,.2,500,200,'bandpass');const belly=()=>reach(D,xf(bodyM(D).t,[.03,.13,.2]));D.aL=[.1,.25,.25];D.hp=.1;D.stare=1;const br=()=>{D.aR=belly();D.lean=-.06+(calm?0:.025*sin(tm*3.4));S.pool=min(1,S.pool+dtNow*.03)};let on=1;void tween(300,()=>{if(on)br()},t=>t);S.sg=2;{const C={x:-.55,y:1.3,z:-9.95};await camTo(1.5,{...C,...aim(C,[-1.0,.5,-8.35]),fov:F(44)})}await wait(1.8);{const C={x:-.72,y:.98,z:-9.42},h=headPos(D);await camTo(1.4,{...C,...aim(C,[h[0],h[1]-.24,h[2]]),fov:F(50),sy:-.1})}const h=(t,o)=>say('Deputy Hale',t,o);await wait(.6);await h('Did I get him?',['You got him']);await h('I was scared the whole way down those stairs.');await h('I stayed home the last time. I couldn\'t do it twice.');await h('Thank you. I never had any courage till you came along.');await wait(.8);
on=0;tw=tw.filter(w=>w.d!==300);D.stare=0;const a1=[...D.aR];await tween(1.8,t=>{D.hp=lerp(.1,.55,t);D.hr=.16*t;D.aR=a1.map((v,i)=>lerp(v,[.25,.75,.12][i],t))});D.dead=1;A.bell();await wait(2.2);await fade(1,1.6);if(run!==me)return;cam.sy=0;S.ev=7;S.sg=0;laidOut();save();await wait(1.4);Object.assign(pl,{x:.2,z:-8.45,yaw:PI-.35,pitch:-.62});Object.assign(cam,{x:.2,z:-8.45,y:1.62,yaw:PI-.35,pitch:-.62,fov:62,sx:0,sy:0,roll:0});S.quiet=0;await fade(0,1.6);cut(0);cap('It was the same man.',0,5)}
/* ============ the undertaker's cat ============ */""")
# ======== somebody's in the tub
r("y=m>1?q.b:lerp(-.42,.052,min(q.k,1))","y=(q.oy||0)+(m>1?q.b:lerp(-.42,.052,min(q.k,1)))")
r("await tween(2.6,t=>S.cur=t,t=>t);await wait(1.6);A.drone(.05,.4);\ncounting();await wait(1.4);await camTo(1.3,{...aim(cam,[1.5,.7,3]),fov:46});","""/* somebody's in the tub */S.tub={m:0,x:5.02,z:-1.42,yaw:-PI/2-.12,k:.35,h:1,hp:-.04,hr:0,gape:0,smile:.14,mo:0,oy:.6,f:0};await tween(2.6,t=>{S.cur=t;S.tub.k=.35+.3*t},t=>t);const ta=aim(cam,[4.95,.72,-1.42]);await camTo(1.9,{...ta,fov:innerHeight>innerWidth?22:14});A.n(.25,.1,900,300,'bandpass');await tween(1.5,t=>{S.tub.k=lerp(.65,1.04,t);S.tub.f=clamp(t*1.6)});await wait(.5);await tween(1.3,t=>S.tub.hr=.24*t);await wait(1);A.drone(.05,.4);
counting();void tween(1.1,t=>{S.tub.k=lerp(1.04,.2,t);S.tub.f=1-t}).then(()=>S.tub=null);await wait(.9);await camTo(1.3,{...aim(cam,[1.5,.7,3]),fov:46});""")
r("if(S.dh)doorHand(S.dh);if(S.vt)","if(S.tub){const q=S.tub;sirenDraw(q);if(q.f>0)for(const s of[-1,1])for(let i=0;i<4;i++){const z=q.z+s*(.17+i*.026),y=.575+.035*q.f;limbD([4.93,y-.02*(1-q.f),z],[4.815,y,z],.0125,[.62,.72,.62],'white',.05);limbD([4.815,y,z],[4.802,y-.05*q.f,z],.011,[.62,.72,.62],'white',.05)}}if(S.dh)doorHand(S.dh);if(S.vt)")
r("pk:0,lb:null,ev:0,","pk:0,lb:null,tub:null,ev:0,")
r("if(S.vt&&!kell.hide){","if(S.tub)li[min(5,li.length)]=[4.45,1.15,-1.35,1.9,.5,.72,.62];if(S.vt&&!kell.hide){")
open(p,'w').write(s)
