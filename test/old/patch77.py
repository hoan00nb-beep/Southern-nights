p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("n.aR=null;if(cb){await tween(.7,t=>{n.yaw+=angd(n.yaw,atan2(real.x-n.x,real.z-n.z))*.2;n.hp=.2*t});" if "n.aR=null;if(cb){await tween(.7" in s else "await gloves(n);if(cb){await tween(.7,t=>{n.yaw+=angd(n.yaw,atan2(real.x-n.x,real.z-n.z))*.2;n.hp=.2*t});","await gloves(n);if(cb){await jumped(n);")
r("async function potion(cb){","""/* the bandaged man wanted that bottle */
async function jumped(n){const m=real,me=run,mum=(d,v=.5)=>{A.t(R(150,185),d,.26*v,'sawtooth',R(210,280));A.t(R(300,370),d*.9,.12*v,'square',R(280,460),.04);A.n(d,.4*v,620,260,'bandpass')},tall=innerHeight>innerWidth,F=v=>tall?v+16:v,cy=()=>atan2(cam.x-m.x,cam.z-m.z);cam.sy=0;
/* you hear the cot first */A.s('wood2',1.1);mum(.5,.6);n.hy=0;const Q={x:clamp(cam.x,-1.1,-.2),y:1.55,z:clamp(cam.z,.9,1.7)};Object.assign(m,{hide:0,pose:'stand',sr:9,x:1.75,z:-1.0,y:0,yaw:cy(),aL:[.3,1.1,.2,0,0,0,.9],aR:[.3,1.1,.2,0,0,0,.9],lean:.3,hp:-.1,stare:1});await camTo(.45,{...Q,...aim(Q,[1.6,1.35,-.9]),fov:F(52)});
await tween(.95,t=>{m.hr=calm?0:sin(tm*43)*.09;m.lean=.3+.12*t;m.yaw+=angd(m.yaw,cy())*.2});mum(1.3,1.5);A.wail();
/* and he comes at you */m.sr=0;const x0=m.x,z0=m.z,d0=hypot(cam.x-x0,cam.z-z0),e=1-1/d0;m.walk=1;A.s('beat',1.3);await tween(.62,t=>{m.x=lerp(x0,cam.x,e*t);m.z=lerp(z0,cam.z,e*t);m.ph+=dtNow*13;m.aR=[lerp(.3,1.75,t),lerp(1.1,.15,t),-.02,0,0,0,.1];m.aL=[lerp(.3,1.75,t),lerp(1.1,.15,t),-.02,0,0,0,.1];m.yaw+=angd(m.yaw,cy())*.3;const h=headPos(m),a=aim(cam,[h[0],h[1]-.05,h[2]]);cam.yaw+=angd(cam.yaw,a.yaw)*.3;cam.pitch+=(a.pitch-cam.pitch)*.3},t=>t*t);m.walk=0;
A.n(.3,1.1,420,60);A.t(60,.35,.8,'sine',30);rumble(500,1,1);const cx=cam.x,cz=cam.z,f=[sin(m.yaw),cos(m.yaw)],mx=m.x,mz=m.z;let g=0,on=1;const hold=()=>{m.aR=[1.72+.1*sin(tm*17),.42+.1*sin(tm*13),-.12,0,0,0,.75];m.aL=[1.72+.1*sin(tm*15),.42+.1*sin(tm*19),-.12,0,0,0,.75];m.hr=calm?0:.16*sin(tm*19);m.hp=-.05+.08*sin(tm*23);if((g-=dtNow)<0){g=R(.35,.6);mum(R(.3,.6),1.3);A.n(.09,.3,900,300)}};
/* you go down with him on top of you */
await tween(.4,t=>{cam.x=cx+f[0]*.34*t;cam.z=cz+f[1]*.34*t;cam.y=lerp(1.55,.92,t);m.x=mx+f[0]*.3*t;m.z=mz+f[1]*.3*t;m.lean=lerp(.42,.6,t);hold();track(m,.4)();cam.roll=.16*t},t=>t*t);A.n(.25,1,300,50);shake=calm?0:.02;
n.x=m.x-f[0]*1.25;n.z=m.z-f[1]*1.25;n.yaw=m.yaw;n.stare=1;void tween(1.9,t=>{hold();track(m,.25)();cam.roll=.16+(calm?0:.07*sin(tm*9));cam.fov=lerp(F(52),F(44),t);shake=calm?0:.012;n.x=m.x-f[0]*lerp(1.25,.42,min(1,t*1.4))+f[1]*.3*t;n.z=m.z-f[0]*.3*t-f[1]*lerp(1.25,.42,min(1,t*1.4));n.lean=.25;n.aR=[1.75,.35,.05,0,0,0,.2];n.aL=[1.75,.35,.05,0,0,0,.2]},t=>t);await wait(1.9);
/* somebody gets hold of him */
void say(n.name,'Get off him!').then(()=>0);A.crack();A.n(.3,.9,900,150);rumble(300,.8,1);const m1=[m.x,m.z],n1=[n.x,n.z];await tween(.55,t=>{const k=t*(2-t);m.x=m1[0]-f[0]*1.15*k;m.z=m1[1]-f[1]*1.15*k;n.x=n1[0]-f[0]*1.1*k;n.z=n1[1]-f[1]*1.1*k;m.lean=lerp(.6,-.18,k);n.lean=lerp(.25,-.1,k);hold();m.aR=[2.2,.5+.3*sin(tm*21),.5,0,0,0,.2];m.aL=[2.2,.5+.3*sin(tm*17),.5,0,0,0,.2];n.aR=n.aL=[1.35,1.25,-.25,0,0,0,1];cam.y=lerp(.92,1.2,t);{const h=headPos(m),q=aim(cam,[h[0],h[1]-.12,h[2]]);cam.yaw+=angd(cam.yaw,q.yaw)*.45;cam.pitch+=(q.pitch-cam.pitch)*.45}cam.roll=.16*(1-t);shake=calm?0:.012*(1-t)},t=>t);shake=0;await wait(.8);if(dl)dlgEnd(0);
/* and that's where he can go */
const K={x:-.55,y:1.5,z:2.15};await camTo(.35,{...K,...aim(K,[1.7,1.0,1.1]),fov:F(56),roll:0});A.s('door2',.8,1)||A.door();void tween(.4,t=>S.wd=t);S.rc=0;m.sr=n.sr=0;const m2=[m.x,m.z,m.yaw],n2=[n.x,n.z,n.yaw];m.walk=n.walk=.8;
await tween(1.5,t=>{const w=.13*sin(tm*8);m.x=lerp(m2[0],1.78,t);m.z=lerp(m2[1],1.25,t)+w*(1-t);n.x=m.x-.52;n.z=m.z-.05;m.yaw=m2[2]+angd(m2[2],-PI/2)*min(1,t*2);n.yaw=n2[2]+angd(n2[2],PI/2)*min(1,t*2);m.ph+=dtNow*7;n.ph+=dtNow*7;m.lean=-.15+.12*sin(tm*11);hold();m.aR=[2.1+.3*sin(tm*13),.4,.6,0,0,0,.1];m.aL=[2.1+.3*sin(tm*16),.4,.6,0,0,0,.1];n.lean=.18;n.aR=n.aL=[1.5,.5,-.1,0,0,0,.6];if(random()<.1)A.step(.6)},t=>t);
A.n(.3,1.2,500,60);A.t(62,.4,.8,'sine',34);rumble(260,.9,1);await tween(.28,t=>{m.x=lerp(1.78,2.72,t);m.lean=-.35*t;m.hp=.2;n.x=lerp(1.26,1.62,t);n.aR=n.aL=[1.6,.1,0,0,0,0,0]},t=>t*(2-t));m.walk=n.walk=0;
A.s('door1',1.1,.8)||A.door();await tween(.16,t=>S.wd=1-t,t=>t*t);S.wd=0;m.hide=1;A.n(.3,1.1,700,80);n.x=1.86;n.z=1.25;n.lean=.28;n.aR=n.aL=[1.45,.35,.1,0,0,0,0];
/* he doesn't want to be in there */let b=0,c=0;await tween(2.6,t=>{const k=max(0,sin(t*2.6*PI*2.2));S.wd=calm?0:.035*k**6*(1-t*.6);if((b-=dtNow)<0){b=.36;A.n(.12,.9*(1-t*.4),360,70);A.t(80,.14,.5,'sine',45);rumble(90,.4,.5);mum(.3,.9)}n.lean=.28+.03*k;n.hr=.04*sin(tm*9);if(t>.55&&!c){c=1;A.lock();A.s('chain',.5,1.4)}},t=>t);S.wd=0;S.clo=1;save();
await wait(.4);n.aR=n.aL=null;n.lean=.05;n.hr=0;{const y0=n.yaw;await camTo(.8,{...aim(cam,headPos(n)),fov:F(44)});await wait(.5);n.hp=.2;/* he says it to the door */
void y0}}
async function potion(cb){""")
r("m.lean=.35*t}).then(()=>{m.pose='sit'});await potion(1)}","m.lean=.35*t}).then(()=>{m.pose='sit'});await potion(1)}")
r("real.hide=S.rip?1:0;","real.hide=S.rip||S.clo?1:0;")
r("tail:null,tw:0,","tail:null,clo:0,tw:0,");r("fc:S.fc,fs:S.fs","fc:S.fc,clo:S.clo,fs:S.fs")
r("l:()=>S.rip?'Look in the closet':'Try the closet',f:()=>S.rip?","l:()=>S.rip?'Look in the closet':'Try the closet',f:()=>S.clo?(A.n(.12,.8,360,70),A.t(80,.14,.4,'sine',45),note('Locked. He\\'s still in there.')):S.rip?")
r("l:()=>'Look at the cot',on:()=>S.rip,","l:()=>'Look at the cot',on:()=>S.rip||S.clo,");r("f:()=>note('Just his wrappings.')","f:()=>note(S.clo?'It\\'s still warm.':'Just his wrappings.')")
r("{x:1.9,z:-1.15,r:2,on:()=>!S.rip,","{x:1.9,z:-1.15,r:2,on:()=>!S.rip&&!S.clo,")
r("real.stare=1;const h=headPos(real),y0=real.hy","if(S.clo){await back(.6);cut(0);if(S.fam===15)cap('He killed that whole family. He can stay in that closet.',0,6);return}real.stare=1;const h=headPos(real),y0=real.hy")
r("['jack','The man in the cabin',()=>S.rip?","['jack','The man in the cabin',()=>S.clo?{d:'Nobody shut the bandaged man in the closet out at the cabin, and locked it.'+(S.fam===15&&S.tb?' He killed that family in the woods. He can stay in there.':'')}:S.rip?")
open(p,'w').write(s)
