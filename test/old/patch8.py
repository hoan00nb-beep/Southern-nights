p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# ---- a clip plane, so something can come apart
r("uniform vec4 lp[6];","uniform vec4 lp[6],cp;");r("void main(){vec4 s=texture2D(X,uv);","void main(){if(dot(vec4(w,1.),cp)<0.)discard;vec4 s=texture2D(X,uv);")
r("'dark','rs'])U[n]","'dark','rs','cp'])U[n]")
r("gl.clearColor(0,0,0,1);gl.clear(gl.COLOR","gl.uniform4f(U.cp,0,0,0,1);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR")
# ---- him
r("parson:mk(g=>{","slouch:mk(g=>{g.soft([[.001,.02],[.2,-.01],[.21,-.03],[.14,.0],[.001,0]],12,ONE,2);g.soft([[.138,.0],[.125,.08],[.085,.17]],10,ONE,2);at(mul(T(0,.165,0),RX(-.75)),()=>g.soft([[.087,-.01],[.055,.1],[.012,.2],[.001,.21]],9,ONE,2))}),\nparson:mk(g=>{")
r("drk:F('#b47a5c','#5a3a1c',{beard:1})","drk:F('#c0845e','#8b8172',{mouth:1,old:6,nose:1.9,rx:.126,ry:.15,rz:.132,chin:1.2,gaunt:.8,taper:.9,brow:1.5,sock:17,sd:.85,U:34,V:46})")
r("drk:L({name:'Drunk',f:FC.drk,x:-5.4,z:4.0,yaw:.3,pose:'sit',lean:.95,hp:.5,coat:[.3,.27,.16],blink:1})","drk:L({name:'Little man',f:FC.drk,x:-5.4,z:4.0,y:.13,yaw:.3,pose:'sit',lean:.95,hp:.5,h:.72,hs:1.6,w:1.12,mo:0,smile:.1,coat:[.55,.4,.1],pants:[.22,.3,.17],shirt:[.4,.12,.09],hat:'slouch',hatc:[.42,.13,.09],straw:1,es:.019,blink:1})")
r("'Man in the corner':215}","'Man in the corner':215,'Little man':390}")
r("if(p===rider&&(p.gape!==p._g","if(p.f.mouth&&(p.gape!==p._g")
r("if(p.hat)draw(MS[p.hat]","if(p.straw){const Y=[.88,.7,.28];for(let i=0;i<11;i++){const a=i/11*2*PI;draw(MS.cube,'white',mul(t,T(sin(a)*.085,.52,cos(a)*.075),RY(a),RX(.5+(i%3)*.25),Sc(.008,.13,.008)),Y)}draw(MS.tube,'fur',mul(hd,T(0,-.115,.075),RX(-.18),Sc(.17,.2,.07)),[.8,.76,.7]);for(const q of[-1,1]){draw(MS.tube,'fur',mul(hd,T(q*.05,-.052,.125),RZ(q*1.0),RX(-.2),Sc(.035,.09,.03)),[.85,.8,.74]);draw(MS.ball,'white',mul(hd,T(q*.15,.045,-.02),RZ(-q*.85),Sc(.022,.075,.03)),sk)}draw(MS.ball,'white',mul(hd,T(0,-.018,.158),Sc(.03,.03,.042)),[sk[0]*1.05,sk[1]*.72,sk[2]*.68])}\nif(p.hat)draw(MS[p.hat]")
r("draw(MS.tube,'white',mul(H,Sc(.042,.085,.07)),sk);","draw(MS.tube,'white',mul(H,Sc(.042,.085,.07)),sk);if(p.straw)for(let i=0;i<7;i++){const a=i/7*2*PI;draw(MS.cube,'white',mul(H,T(sin(a)*.035,-.05,cos(a)*.035),RY(a),RX(-.35-(i%2)*.3),Sc(.007,.1,.007)),[.88,.7,.28])}")
r("wa=sin(q)*GA*J.w,a=lerp(wa,1.42,k0),k=lerp(","lift=s<0?(p.st||0):(p.sl||0),wa=sin(q)*GA*J.w,a=lerp(wa,1.42,k0)+lift*1.5,k=-lift*1.35+lerp(")
# ---- state
r("yd:0,nt:0,tk:0,ck:0,","yd:0,nt:0,tk:0,ck:0,rump:0,nameK:0,jn:0,lt:0,li:-1,sp:0,hole:0,")
r("br:S.br,cu:S.cu,slept:S.slept}","br:S.br,cu:S.cu,slept:S.slept,rump:S.rump,nameK:S.nameK,jn:S.jn}")
r("rug:['Taken','You opened the door.'],","rug:['Taken','You opened the door.'],name:['Nobody','He took your name.'],")
r("Object.assign(PE.cor,{J:null,x:-7.05,","resetLM();Object.assign(PE.cor,{J:null,x:-7.05,")
# ---- listening
r("function salTick(dt){","""/* the judge's real name. One place to change it */
const JNAME='Ephraim Gall';
const LM=PE.drk,resetLM=()=>Object.assign(LM,{J:null,x:-5.4,z:4.0,y:.13,yaw:.3,pose:'sit',lean:.95,hp:.5,hr:0,hy:0,mo:0,gape:0,smile:.1,st:0,sl:0,blink:1,stare:0,look:null,aR:null,aL:null,es:.019,hs:1.6,sr:0,hide:0});
const MUM=['"...round and round it goes. In goes the straw..."','"...she said anything. They always say anything..."','"...nobody knows it. Nobody ever knows it..."','"...Rumpelstiltskin. That\\'s what they call me..."'];
const mumble=n=>{for(let i=0;i<n;i++)A.t(R(120,210),R(.08,.17),.07,'triangle',R(100,190),i*R(.14,.2))};
function listen(dt){if(LM.hide||S.demo||hypot(pl.x-LM.x,pl.z-LM.z)>1.95){if(S.li>=0)cap('');S.lt=0;S.li=-1;return}S.lt+=dt;if(S.li<0&&S.lt>1.1){S.li=0;mumble(5);cap('He\\'s murmuring something.',0,3)}
const k=S.lt<4.6?0:1+floor((S.lt-4.6)/4.3);if(k>S.li&&S.li>=0){S.li=k;const m=(k-1)%(MUM.length+1);if(m===MUM.length){mumble(3);cap('He\\'s murmuring something.',0,2.6);return}mumble(m===3?6:9);cap(MUM[m],0,3.7);if(m===3&&!S.nameK){S.nameK=1;save()}}}
/* waking him */
const DECOY=['Caspar','Melchior','Balthazar','Jedediah','Short Ribs','Sheepshanks','Bandy Legs','Ezekiel','Cornelius','Old Nick','Hopfrog','Lazarus'];
async function wakeUp(){cut(1);S.quiet=1;const q=LM;A.n(.2,.4,500,150);await tween(.5,t=>q.lean=.95+(calm?0:sin(t*22)*.03));q.blink=0;q.stare=1;A.t(300,.3,.1,'triangle',420);await tween(.8,t=>{q.lean=lerp(.95,.1,t);q.hp=lerp(.5,-.05,t)});await faceUp(q,.5,1.25,40);
await say(q.name,'Who said you could wake me up?');await say(q.name,'I turn straw into gold for folks. All I ever ask for is one little thing back.');
if(await say(q.name,'Want to play? Guess my name. You get three.',['I\\'ll guess','Go back to sleep'])===1){await tween(.8,t=>{q.lean=lerp(.1,.95,t);q.hp=lerp(-.05,.5,t)});resetLM();S.quiet=0;await back(.4);cut(0);return}
const D=shuf(DECOY);for(let i=0;i<3;i++){const o=shuf([...D.slice(i*3,i*3+3),...(S.nameK?['Rumpelstiltskin']:[])]),k=await say(q.name,['Go on, then.','Two left.','Last one. Think hard.'][i],o);if(o[k]==='Rumpelstiltskin'){ripped();return}q.hy=0;tween(.5,t=>q.hr=sin(t*PI*2)*.18);await say(q.name,['That\\'s not my name.','No. That\\'s not it either.','No.'][i])}
taken()}
/* you couldn't guess, so he takes yours */
async function taken(){const q=LM;A.drone(.35,1);await tween(1.4,t=>{q.smile=lerp(.1,1.2,t);q.hr=.3*t});await say(q.name,'Then I\\'ll have yours.');A.n(2.2,.35,300,3800,'bandpass');A.t(420,2.2,.16,'sine',70);const f=cam.fov;q.mo=0;await tween(2.2,t=>{q.mo=clamp(t*2);q.gape=.5*t;cam.fov=lerp(f,22,t);dark=1-.92*t;$('#hud').style.opacity=1-t;track(q,.1)()},t=>t*t);$('#fade').style.opacity=1;A.drone(0,.05);await wait(1.8);$('#hud').style.opacity='';over('name')}
/* you guessed */
const laugh=(n,b=430)=>{for(let i=0;i<n;i++){A.t(b*R(.9,1.25)*(1-i*.012),.11,.2,'sawtooth',b*.62,i*.135);A.n(.06,.1,1900,900,'bandpass',i*.135)}};
const giggle=async(d,q)=>{laugh(floor(d/.135));await tween(d,t=>{const w=sin(tm*46);q.mo=.75+.25*w;q.gape=.16+.13*w;q.hr=sin(tm*9)*.22;q.hp=-.22+.1*w;track(q,.12)()},t=>t);q.mo=1;q.gape=.05};
async function ripped(){const q=LM;S.quiet=1;A.drone(0,.05);if(A.c)A.wg.gain.value=0;q.hr=0;q.hp=0;const f=cam.fov;await tween(2.3,t=>{cam.fov=lerp(f,24,t);q.es=lerp(.019,.027,t)},t=>t);
/* up, over, and into the open floor */
const x0=q.x,z0=q.z,C={x:-1.75,y:1.15,z:5.55};q.sr=14;q.pose='stand';A.scream();q.mo=1;q.gape=.35;q.smile=.2;await tween(.5,t=>{q.x=lerp(x0,-3.35,t);q.z=lerp(z0,4.55,t);q.y=lerp(.13,0,t)+sin(t*PI)*.9;q.yaw=.3+angd(.3,atan2(C.x+3.35,C.z-4.55))*t;cam.x=lerp(cam.x,C.x,.25);cam.y=lerp(cam.y,C.y,.25);cam.z=lerp(cam.z,C.z,.25);cam.fov=lerp(cam.fov,56,.25);track(q,.35)()},t=>t);
A.drone(.5,.3);q.aR=[-.5,1.5,.75];q.aL=[-.5,1.5,.75];const pound=async(d,v)=>{await tween(d,t=>{q.st=sin(t*PI*.5);q.y=.05*t;q.hr=.14*t;track(q,.2)()});await tween(.07,t=>{q.st=1-t;q.y=.05*(1-t);q.hr=.14*(1-t)});A.n(.35,1,700*v,50);A.t(62,.4,.9,'sine',26);if(!calm){shake=.02*v;tween(.22,t=>{if(shake)shake=.02*v*(1-t)})}};
for(const[d,v]of[[.55,.6],[.42,.8],[.3,1],[.24,1.1],[.2,1.2],[.18,1.3]])await pound(d,v);
await tween(.5,t=>{q.st=t;q.y=.35*t});A.n(.7,1.2,3000,60);A.crack();A.t(50,.8,1,'square',22);S.hole=1;q.st=0;shake=calm?0:.03;await tween(.12,t=>q.y=lerp(.35,-.53,t));tween(.5,t=>{shake=calm?0:.03*(1-t)});q.gape=0;q.mo=0;A.drone(.12,.3);await wait(1.1);
/* he looks at you */
q.aR=[.5,1.3,.5];q.aL=[.5,1.3,.5];const N={x:-2.55,y:.78,z:5.15};q.hp=.45;await camTo(1.5,{...N,...aim(N,headPos(q)),fov:46,sy:0});q.es=.024;await tween(.8,t=>{q.hp=lerp(.45,-.1,t);track(q,.2)()});await wait(.6);await tween(1.2,t=>q.smile=lerp(.2,1.35,t));
await giggle(2.6,q);cam.sy=-.12;await say(q.name,'You want a name? I\\'ve got a better one than mine.');await giggle(1.4,q);await say(q.name,'But the one name you don\\'t want to know is the judge\\'s. You know what he does to people who know it?');await giggle(2.9,q);
/* and then he stops */
A.drone(0,.03);q.mo=0;q.gape=0;q.smile=0;q.hr=0;q.hp=0;q.es=.027;cam.sy=0;const g0=cam.fov;await tween(1.9,t=>{cam.fov=lerp(g0,27,t);track(q,.2)()});await say(q.name,JNAME+'.');await wait(.5);
const P={x:-2.2,y:.95,z:5.6};await camTo(.5,{...P,...aim(P,[q.x,.35,q.z]),fov:50});q.sl=0;q.aR=[1.35,.35,-.35];q.aL=[1.35,.35,-.2];await tween(.55,t=>{q.sl=1.15*t;q.lean=-.12*t});A.t(180,.9,.2,'sawtooth',420);await tween(.9,t=>{q.lean=-.12-.12*t;q.hr=calm?0:sin(tm*50)*.06;q.smile=1.3;q.mo=t;q.gape=.3*t});
A.n(1.1,1.3,5200,300,'bandpass');A.wail();shake=calm?0:.025;S.spT=0;await tween(.62,t=>{S.sp=t;q.gape=.3+.5*t;q.aR=[1.35+1.1*t,.35,-.35+t];q.aL=[1.35+1.1*t,.35,-.2+t]},t=>t*t);
$('#fade').style.opacity=1;shake=0;A.drone(0,.02);S.sp=0;S.rump=2;S.jn=1;save();q.hide=1;S.arrow=null;await wait(2.8);
/* after: they all heard it */
Object.assign(cam,{x:pl.x=-2.4,z:pl.z=5.3,y:1.62,...aim({x:-2.4,y:1.62,z:5.3},[-3.35,0,4.55]),roll:0,fov:62,sx:0,sy:0});for(const m of[...MP,PE.dol,PE.tul])if(m!==S.mark&&!m.hide){m.yaw=atan2(pl.x-m.x,pl.z-m.z);m.stare=1}S.quiet=1;if(A.c)A.wg.gain.value=.03;await fade(0,2.4);cut(0);cap('Everybody heard it.',0,5)}
const STR=Array.from({length:70},()=>[R(-1,1),R(.1,.95),R(-1,1),R(0,6),R(1.2,3.4),R(.6,1.3)]);
function split(q,k){const n=[cos(q.yaw),0,-sin(q.yaw)];for(const s of[-1,1]){const M=mul(T(q.x,-.1,q.z),RY(q.yaw),T(s*.42*k,.12*k,0),RZ(-s*.75*k),RY(-q.yaw),T(-q.x,.1,-q.z)),c=xf(M,[q.x,0,q.z]),m=norm(sub(xf(M,[q.x+n[0],0,q.z+n[2]]),c)).map(v=>v*s);gl.uniform4f(U.cp,m[0],m[1],m[2],-(m[0]*c[0]+m[1]*c[1]+m[2]*c[2]));mir=M;person(q);gl.uniform4f(U.cp,0,0,0,1);
for(let i=0;i<34;i++){const y=(i*.618%1)*.95,z=((i*.377)%1-.5)*.2*(1.15-y*.5);draw(MS.cube,'white',mul(T(q.x,q.y*.72+y+.1,q.z),RY(q.yaw),T(-s*.03,0,z),RZ(s*(PI/2+sin(i*5)*.5)),Sc(.008,.05+.1*((i*.77)%1),.008)),[.9,.72,.28],.25)}mir=null}
for(const a of STR){const t=k*.75;draw(MS.cube,'white',mul(T(q.x+a[0]*t*1.6,.35+a[1]*.4+a[4]*t-3.2*t*t,q.z+a[2]*t*1.2),RY(a[3]+t*9),RX(a[3]*2+t*7),Sc(.009,.16*a[5],.009)),[.92,.74,.3],.3)}}
function salTick(dt){listen(dt);if(LM.hide&&S.rump===2)S.quiet=S.qk?0:S.quiet;""")
r("{x:-5.3,z:4.2,y:.9,r:1.9,l:()=>'Wake him',f:()=>note('He\\'s breathing. In, and in, and in.')}","{x:-5.3,z:4.2,y:.9,r:2,l:()=>'Wake him',on:()=>!LM.hide,f:()=>S.slept?wakeUp():note('He won\\'t wake up. He just keeps murmuring.')},{x:-3.35,z:4.55,y:.2,r:1.6,l:()=>'Look in the hole',on:()=>S.rump===2,f:()=>note('Straw. It goes down a long way.')}")
r("rider.hide=1;if(S.pen&&!S.slept)","rider.hide=1;if(S.rump===2){LM.hide=1;S.hole=1}if(S.pen&&!S.slept)")
# draw him, whole or not, and the hole he leaves
r("for(const k in PE){const p=PE[k];person(p);","for(const k in PE){const p=PE[k];if(p===LM&&S.sp>0){split(p,S.sp);continue}person(p);")
r("if(GL){const g=GL.h?","""if(S.hole||S.rump===2){draw(holeM,'white',T(-3.35,.008,4.55),ONE,1);for(let i=0;i<13;i++){const a=i/13*2*PI,L=.16+.12*((i*7)%5)/5;draw(MS.cube,'wood',mul(T(-3.35+sin(a)*.4,.0,4.55+cos(a)*.4),RY(a),RX(-.7-(i%3)*.2),Sc(.13,L,.025)),[.5,.33,.22])}if(S.rump===2)for(let i=0;i<40;i++)draw(MS.cube,'white',mul(T(-3.35+STR[i][0]*.85,.02,4.55+STR[i][2]*.8),RY(STR[i][3]),RX(PI/2),Sc(.009,.17*STR[i][5],.009)),[.85,.68,.28],.1)}
if(GL){const g=GL.h?""")
r("const cdoor=mk(","const holeM=mk(g=>g.lathe([[.4,0],[.001,.001]],11,[.008,.005,.005]));\nconst cdoor=mk(")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
