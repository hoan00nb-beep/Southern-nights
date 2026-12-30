p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# ---------- textures
r("function signTex(name,text,sub,w=256,h=64)","""tex('water',256,256,(x,w,h)=>{fill(x,'#2c3834',w,h);for(let i=0;i<110;i++){x.fillStyle=`rgba(${random()<.5?'4,10,8':'110,140,120'},${R(.05,.16)})`;x.beginPath();x.ellipse(R(0,256),R(0,256),R(6,26),R(5,18),R(0,3),0,7);x.fill()}for(let i=0;i<11;i++){const a=R(0,256),b=R(0,256),q=R(9,24);for(let j=0;j<q*11;j++){const t=R(0,7),e=q*sqrt(random())*(1+.3*sin(t*3+i));x.fillStyle=pick(['#66753f','#566536','#76864a','#47552d']);x.fillRect((a+cos(t)*e+512)%256,(b+sin(t)*e+512)%256,R(1,4),R(1,3))}}});
tex('scale',64,64,(x,w,h)=>{fill(x,'#a9b69c',w,h);for(let j=0;j<9;j++)for(let i=0;i<9;i++){x.strokeStyle=`rgba(20,34,26,${R(.3,.7)})`;x.lineWidth=1.3;x.beginPath();x.arc(i*8+(j%2)*4,j*8,4.4,0,PI);x.stroke();x.fillStyle=`rgba(${random()<.5?'30,50,36':'220,235,205'},${R(.02,.14)})`;x.fillRect(i*8+(j%2)*4-3,j*8,6,4)}spk(x,w,h,140,.2)});
function signTex(name,text,sub,w=256,h=64)""")
r("signTex('sgU','Undertaker');","signTex('sgU','Undertaker');signTex('sgF','No  fishing');")
# ---------- needle teeth
r("/* the visage: no teeth at all. Strings,","""/* hers: thin as fish bones, and a lot of them */
if(o.teeth==='need'&&(g.mo??1)>.12)for(const k of[1,-1])for(let i=-9;i<=9;i++){const X=(i+(k<0?.5:0))*.06;if(abs(X)>MW(g.smile)*.94)continue;const a=lipP(X,k),q=(.02+((i*7+40)%5)*.0042)*(1-abs(i)*.045)*(g.mo??1)*(1+g.gape*.9),b=v.length/11,t=((i*5+40)%3-1)*.002;for(const[x,y]of[[-.0036,.004],[.0036,.004],[t,-q]])v.push(a[0]+x,a[1]+k*y,a[2]-.004,0,0,1,.01,.01,.86,.84,.66);ix.push(b,b+1,b+2)}
/* the visage: no teeth at all. Strings,""")
r("nob:F('#d6cfc0','#c9c2b0',{gaunt:1.2,sd:.95,sock:25,brow:0,taper:.6})}","nob:F('#d6cfc0','#c9c2b0',{gaunt:1.2,sd:.95,sock:25,brow:0,taper:.6}),sir:face({rx:.108,ry:.17,rz:.125,nose:.42,gaunt:1.1,taper:1.3,chin:.7,skin:'#8fa391',hairc:'',bald:1,mouth:1,teeth:'need',faint:1.2,old:1,brow:.5,U:44,V:54})}")
# ---------- the place
r("SC.out=scene((G,sign,col)=>{","""/* the swamp, off to the right of the road. A trail, then mud, then water that gets deep */
const SWX=-31,SWZ=31,swT=x=>29.5+1.3*sin((x+1.3)*.33),swE=(x,z)=>hypot((x-SWX)/16.5,(z-SWZ)/15.5),swR=a=>10.4+1.1*sin(3*a+1)+.6*sin(5*a+.4),swS=(x,z)=>hypot(x-SWX,z-SWZ)-swR(atan2(z-SWZ,x-SWX)),swOK=(x,z)=>swE(x,z)<=1||x>-17&&abs(z-swT(x))<1.5,swD=(x,z)=>x>-15?0:.78*ease(clamp(-swS(x,z)/3.4)),swHole=(x,z,k=1.08)=>x<-2.6&&x>-17&&abs(z-swT(x))<2.1||swE(x,z)<k,SPOT=[.5,1.75,2.95,4.15,5.4].map(a=>[SWX+cos(a)*(swR(a)-5.6),SWZ+sin(a)*(swR(a)-5.6)]);
const cyp=(w,W,x,z,h,q)=>{const k=[.27+q%3*.025,.25,.21],a0=q*2.1,s0=.8+(q%4)*.12;at(mul(T(x,-.05,z),RY(a0),RX(((q*5)%5-2)*.018)),()=>{w.lathe([[.66*s0,0],[.4*s0,.34],[.25*s0,1.05],[.18*s0,h*.55],[.07,h]],7,k);const n=3+q%3;for(let i=0;i<n;i++){const y=h*(.44+.46*i/n),l=1.1+((i*7+q)%5)*.32,a=i*2.2;at(mul(T(0,y,0),RY(a),RX(1.15+((i+q)%3)*.12)),()=>w.lathe([[.07,0],[.015,l]],4,k));
/* moss, hanging */for(let j=0;j<4;j++){const e=l*(.3+j*.21),X=sin(a)*e*.93,Z=cos(a)*e*.93,Y=y+e*.36,L=.6+((i*5+j*3+q)%6)*.24,b=.05+((j+i)%3)*.025;W.quad([X-b,Y,Z],[X+b,Y,Z],[X+b*.3,Y-L,Z+.03],[X-b*.3,Y-L,Z+.03],[.25,.3,.2]);W.quad([X,Y,Z-b],[X,Y,Z+b],[X+.03,Y-L*.8,Z+b*.3],[X+.03,Y-L*.8,Z-b*.3],[.2,.25,.17])}}});
for(let i=0;i<3+q%3;i++){const a=i*2.4+q,d=.75+((i*3+q)%4)*.17;at(T(x+cos(a)*d,-.03,z+sin(a)*d),()=>w.lathe([[.1,0],[.055,.18],[.001,.26+((i+q)%3)*.12]],5,k))}};
const swG=(G,col)=>{const w=G('wood'),W=G('white');
for(let i=0;i<54;i++){const a=i/54*2*PI+.03,k=1.05+((i*.6180339)%1)*.34,x=SWX+cos(a)*16.5*k,z=SWZ+sin(a)*15.5*k;if(x>-17.5&&abs(z-swT(x))<2.3||x>-7)continue;i%3?tree(w,x,z,5.6+(i*11)%4,i):cyp(w,W,x,z,6.4+i%3,i)}
/* some of them stand right in the water */
for(const[a,d,h]of[[.95,-1.2,7],[1.35,1.7,6.4],[2.35,-1.6,7.6],[3.6,-.8,6.6],[4.75,-1.8,7.2],[5.05,1.8,6.2],[5.95,-1.4,6.8],[3.1,2.2,6.5]]){const q=swR(a)+d,x=SWX+cos(a)*q,z=SWZ+sin(a)*q;cyp(w,W,x,z,h,round(a*7));col(x-.34,x+.34,z-.34,z+.34)}
cyp(w,W,SWX+.5,SWZ-.4,8.2,4);cyp(w,W,SWX-1.1,SWZ+1,6.8,9);
/* cattails */
for(let i=0;i<76;i++){const a=i/76*2*PI+.04;if(abs(angd(0,a))<.3||(i*7)%9<2)continue;const q=swR(a)-.35+((i*5)%7-3)*.17,x=SWX+cos(a)*q,z=SWZ+sin(a)*q;for(let j=0;j<4;j++)at(mul(T(x+((j*37+i)%9-4)*.07,-.02,z+((j*23+i)%9-4)*.07),RY(j*1.9+i),RX(.05+(j%3)*.07)),()=>{const h=.75+((i+j*3)%5)*.17;W.lathe([[.012,0],[.006,h]],3,[.33,.36,.2]);if(j%2)W.lathe([[.001,h-.03],[.026,h],[.026,h+.15],[.001,h+.18]],5,[.24,.14,.08])})}
/* lily pads, away from where she likes to be */
for(let i=0;i<64;i++){const a=i*2.39996,q=2.4+sqrt(i/64)*8.4,x=SWX+cos(a)*q,z=SWZ+sin(a)*q;if(swS(x,z)>-.7||SPOT.some(p=>hypot(p[0]-x,p[1]-z)<1.5))continue;const R0=.14+(i*5%7)*.026;at(mul(T(x,.05,z),RY(i)),()=>W.lathe([[R0,0],[R0*.6,.008],[.001,.002]],8,[.24+(i%3)*.03,.34,.18]))}
/* a rowboat nobody came back for */
at(mul(T(-20.4,.02,27.1),RY(.85),RZ(.2)),()=>{const k=[.34,.25,.19],P=[[-1.5,.12],[-.8,.44],[0,.52],[.8,.44],[1.55,.05]];for(let i=0;i<4;i++){const[a,b]=P[i],[c,d]=P[i+1];for(const e of[-1,1]){w.quad([e*b,.42,a],[e*d,.42,c],[e*d*.55,-.05,c],[e*b*.55,-.05,a],k,.8,.4)}w.quad([-b*.55,0,a],[b*.55,0,a],[d*.55,0,c],[-d*.55,0,c],[.2,.15,.12],.6,.6)}for(const z of[-.6,.5])w.box(0,.3,z,.86,.05,.2,k,1)});col(-21.4,-19.5,26.3,28);
at(mul(T(-18.6,.05,28.2),RY(1.9),RX(PI/2)),()=>w.lathe([[.02,-1],[.02,.6],[.075,.75],[.07,1.15],[.001,1.2]],5,[.4,.31,.24]));
at(mul(T(-24,.1,40.6),RY(1.1),RX(PI/2)),()=>w.lathe([[.001,-2.3],[.3,-2.3],[.22,2.2],[.001,2.2]],8,[.2,.18,.14]));
/* the sign where the trail starts */
at(mul(T(-3.75,0,27.75),RY(PI-.42),RZ(.07)),()=>{w.box(0,0,0,.11,1.75,.11,[.3,.24,.2]);w.box(0,1.18,.07,1.12,.36,.05,[.3,.2,.15],1);G('sgF').quad([-.53,1.2,.105],[.53,1.2,.105],[.53,1.52,.105],[-.53,1.52,.105],[1.5,1.4,1.2])});col(-3.85,-3.65,27.65,27.85)};
SC.out=scene((G,sign,col)=>{""")
r("if(abs(x-1.85*z/OZ)<.95)continue;tree(w,x,z,5.5+(i*11)%5,i)","if(abs(x-1.85*z/OZ)<.95||swHole(x,z))continue;tree(w,x,z,5.5+(i*11)%5,i)")
r("x=path(z)+(i%2?1:-1)*(1.3+(i*7)%5*.5);at(T(x,0,z)","x=path(z)+(i%2?1:-1)*(1.3+(i*7)%5*.5);if(!swHole(x,z))at(T(x,0,z)")
r("/* something to finish him with */","swG(G,col);\n/* something to finish him with */")
r("const pathM=mk(","""const mudM=mk(d=>{for(let i=0;i<40;i++){const a=i/40*2*PI,b=(i+1)/40*2*PI,P=(a,k,y)=>[SWX+cos(a)*16.5*k,y,SWZ+sin(a)*15.5*k];for(const v of[P(a,.5,.012),P(b,.5,.012),P(b,1.06,.012),P(a,.5,.012),P(b,1.06,.012),P(a,1.06,.012)])d.v.push(...v,0,1,0,v[0]*.22,v[2]*.22,.5,.46,.35)}for(let i=0;i<13;i++){const a=-1.4-i*1.2,b=a-1.2,q=x=>.62+.12*sin(x*2.3);d.quad([a,.02,swT(a)-q(a)],[b,.02,swT(b)-q(b)],[b,.02,swT(b)+q(b)],[a,.02,swT(a)+q(a)],i>8?[.5,.45,.34]:[.8,.68,.58],1,1)}}),
waterM=mk(d=>{const n=48,K=[0,.55,.86,1],c=[[.8,.95,.95],[.8,.95,.9],[.95,1,.85],[1.1,1.02,.75]];for(let i=0;i<n;i++){const a=i/n*2*PI,b=(i+1)/n*2*PI;for(let j=0;j<3;j++){const P=(t,k)=>[SWX+cos(t)*swR(t)*k,.03,SWZ+sin(t)*swR(t)*k],q=[P(a,K[j]),P(b,K[j]),P(b,K[j+1]),P(a,K[j+1])];for(const m of[0,1,2,0,2,3]){const v=q[m];d.v.push(...v,0,1,0,v[0]*.125,v[2]*.125,...c[m===0||m===1?j:j+1])}}}}),
ripM=mk(d=>{for(let i=0;i<24;i++){const a=i/24*2*PI,b=(i+1)/24*2*PI;d.quad([cos(a)*.93,0,sin(a)*.93],[cos(b)*.93,0,sin(b)*.93],[cos(b),0,sin(b)],[cos(a),0,sin(a)],ONE,1,1)}}),
discM=mk(d=>{for(let i=0;i<30;i++){const a=i/30*2*PI,b=(i+1)/30*2*PI,q=t=>1+.05*sin(t*3)+.03*sin(t*7);for(const v of[[0,0,0],[cos(a)*q(a),0,sin(a)*q(a)],[cos(b)*q(b),0,sin(b)*q(b)]])d.v.push(...v,0,1,0,.5,.5,1,1,1)}}),
finM=mk(d=>{const P=[[-.02,-.07],[.09,-.1],[.15,-.02],[.16,.08],[.1,.16],[-.01,.09]];for(let i=0;i<5;i++)d.quad([0,0,0],[P[i][0],P[i][1],i%2?.012:-.012],[(P[i][0]+P[i+1][0])*.46,(P[i][1]+P[i+1][1])*.46,0],[P[i+1][0],P[i+1][1],i%2?-.012:.012],i%2?[.8,.9,.78]:[1.1,1.15,1],1,1)}),
pathM=mk(""")
# ---------- walking
r("const FL=(x,z)=>scn==='lob'","const FL=(x,z)=>scn==='out'?-swD(x,z):scn==='lob'")
r("else if(scn==='out')pl.x=clamp(pl.x,-9,9);","""else if(scn==='out'){pl.x=min(pl.x,9);if(pl.x<-8.5&&!swOK(pl.x,pl.z)){const e=swE(pl.x,pl.z);if(e<1.2){pl.x=SWX+(pl.x-SWX)/e;pl.z=SWZ+(pl.z-SWZ)/e}else if(pl.x>-17&&abs(pl.z-swT(pl.x))<3)pl.z=clamp(pl.z,swT(pl.x)-1.5,swT(pl.x)+1.5);else pl.x=max(pl.x,-8.5)}
/* as far out as you can stand */const q=swS(pl.x,pl.z);if(pl.x<-15&&q<-3.7){const a=atan2(pl.z-SWZ,pl.x-SWX),k=swR(a)-3.7;pl.x=SWX+cos(a)*k;pl.z=SWZ+sin(a)*k}}""")
r("const sp=S.yg?.52:S.chase?3.95:","const wd=scn==='out'?swD(pl.x,pl.z):0,sp=wd>.02?3.1-1.7*min(1,wd/.6):S.yg?.52:S.chase?3.95:")
r("A.step(scn==='sal'?.09:.07);","{if(wd>.04)splash(pl.x,pl.z,wd);else A.step(scn==='sal'?.09:.07)}")
# ---------- singing
r("/* ============ state ============ */","""/* her song. It comes from where she is, and it's muffled until you're close */
const SING={on:0,go(){if(this.on||!A.c)return;const me=this.on={};MUS.get('siren').then(b=>{if(!b||this.on!==me){if(!b&&this.on===me)setTimeout(()=>{if(this.on===me)this.on=0},8000);return}const c=A.c,n=me.n=c.createBufferSource(),f=me.f=c.createBiquadFilter(),g=me.g=c.createGain(),p=me.p=c.createStereoPanner?c.createStereoPanner():null;n.buffer=b;n.loop=true;n.loopStart=.5;n.loopEnd=36.5;f.type='lowpass';f.frequency.value=700;g.gain.value=0;let o=n.connect(f).connect(g);if(p)o=o.connect(p);o.connect(A.o);n.start(0,.06)})},
set(v,w,k){const o=this.on;if(!o||!o.g)return;const t=A.c.currentTime;o.g.gain.setTargetAtTime(v,t,.35);o.f.frequency.setTargetAtTime(600+8400*k*k,t,.4);if(o.p)o.p.pan.setTargetAtTime(clamp(w,-.85,.85),t,.15)},
stop(d=.5){const o=this.on;if(!o)return;this.on=0;if(o.g){const t=A.c.currentTime;o.g.gain.cancelScheduledValues(t);o.g.gain.setTargetAtTime(0,t,d/3);o.n.stop(t+d*2)}}};

/* ============ state ============ */""")
r("this.vol(k,v,v<.05","if(scn==='out'&&S.sw){v*=1-S.sw;n*=(1-.4*S.sw)*(S.si&&S.si.s?.55:1)}\nthis.vol(k,v,v<.05")
r("pit:'under',out:'woods'}[S.fin","pit:'under',out:'woods',deep:'woods'}[S.fin")
# ---------- fates
r("law:['Shot dead','There\\'s a new sheriff in town.']}","siren:['Drowned','She only wanted you to come a little closer.'],law:['Shot dead','There\\'s a new sheriff in town.']}")
r("f==='law'?'Sit back down with him':S.ch2","f==='law'?'Sit back down with him':f==='siren'?'Back to the road':S.ch2")
r("go('cel',0,-8.6,PI)}:again0;el('#over',1)","go('cel',0,-8.6,PI)}:f==='siren'?()=>{$('#again').onclick=again0;resume();$('#fade').style.opacity=1;go('out',path(26),26,0)}:again0;el('#over',1)")
# ---------- behaviour + drawing
r("function outTick(dt){if(pl.z<-.9){go('town',0,13.2,PI);return}","""/* ============ the swamp ============ */
let RIP=[],DROP=[];const ripple=(x,z,s=1)=>{RIP.push([x,z,tm,s]);if(RIP.length>16)RIP.shift()};
const splash=(x,z,w)=>{ripple(x,z,.8);A.n(.16+w*.2,.16+w*.25,R(700,1000),R(240,340),'bandpass');A.n(.1,.08,3200,1500,'bandpass',R(.05,.12))},
burst=(x,z,n=44,v=1)=>{DROP=Array.from({length:n},()=>{const a=R(0,2*PI),q=R(.3,1.5)*v;return[x+cos(a)*.2,z+sin(a)*.2,cos(a)*q,R(1.6,4.4)*v,sin(a)*q,R(.007,.02),tm]});for(const k of[.6,1,1.5])ripple(x,z,k*1.6)};
function swTick(dt){const q=S.si||(S.si={t:0,k:0,s:0,st:0,i:0,x:0,z:0,yaw:0,m:0,up:0,rt:0,seen:0,h:0,smile:.12,mo:0,gape:0,hp:0,hr:0});S.sw=lerp(S.sw||0,clamp((-5-pl.x)/9),min(1,dt*1.6));
if(!S.o5&&pl.x<-4.4&&abs(pl.z-swT(pl.x))<2){S.o5=1;cap('The light\\'s the other way.',0,3.6)}
if(pl.x>-11){q.t=0;q.up=0;if(q.k<.02&&q.s){q.s=0;SING.stop(2)}else if(q.s)SING.set(0,0,0);q.k=max(0,q.k-dt*.6);return}
q.t+=dt;if(!q.s){if(q.t<8)return;/* she starts on the far side from you */q.s=1;q.st=0;far(q);SING.go();cap('Is somebody singing?',0,4);return}
q.st+=dt;const dx=q.x-pl.x,dz=q.z-pl.z,d=hypot(dx,dz),b=atan2(dx,dz),o=angd(pl.yaw,b),n=clamp(1-(d-2.6)/24);SING.set(.75*n**1.8*clamp(q.st/3),-sin(o)*.8,n);
q.yaw+=angd(q.yaw,b+PI)*min(1,dt*(q.k>.3?1.4:9));
/* only when you're looking, unless you're nearly on top of her */
if(!q.up&&q.st>4&&(d<13&&abs(o)<.6||d<6.5)){q.up=1;ripple(q.x,q.z,1);A.n(.5,.1,500,200,'bandpass')}
if(q.up&&d>18){q.up=0}
q.k=clamp(q.k+(q.up?dt/5.5:-dt/2.4));if(q.k>.02&&(q.rt-=dt)<0){q.rt=R(1.3,2.4);ripple(q.x,q.z,R(.5,.9))}
if(!q.up&&q.k<=0&&d>17&&q.st>30){q.st=5;far(q)}
q.hr=.1*sin(tm*.7)*q.k;q.smile=.12+.25*clamp(1-(d-3)/6);
if(q.up&&q.k>.8&&d<3.15){void pullUnder();return}}
const far=q=>{let m=-1;for(const p of SPOT){const e=hypot(p[0]-pl.x,p[1]-pl.z);if(e>m){m=e;q.x=p[0];q.z=p[1]}}q.yaw=atan2(pl.x-q.x,pl.z-q.z)};
async function pullUnder(){const me=run,q=S.si;cut(1);S.quiet=1;SING.stop(.12);A.drone(0,.1);const a0=aim(cam,[q.x,.02,q.z]);tween(.7,t=>{cam.yaw+=angd(cam.yaw,a0.yaw)*.15;cam.pitch+=(a0.pitch-cam.pitch)*.15;cam.fov=lerp(62,44,t)});await wait(1.1);
/* a little more of her comes up, and it's all teeth */
A.t(1180,2.2,.035,'sine',1240);await tween(1.9,t=>{q.k=1+.95*t;q.smile=lerp(.35,1.9,t);q.mo=clamp(t*1.5-.1);q.hr=.28*t;q.hp=.1*t;const a=aim(cam,[q.x,.02+.1*t,q.z]);cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.1;cam.fov=lerp(44,34,t)});await wait(.55);
/* gone */
A.n(.4,.5,700,120);ripple(q.x,q.z,1.6);await tween(.3,t=>{q.k=1.95-2.6*t},t=>t*t);q.mo=0;q.smile=.2;await wait(.5);const x0=q.x,z0=q.z,y=cam.yaw,fx=sin(y),fz=cos(y),tx=cam.x+fx*.82,tz=cam.z+fz*.82;
tween(1.5,t=>{cam.fov=lerp(34,64,t);cam.pitch=lerp(cam.pitch,-.62,.06)});for(let i=1;i<6;i++){ripple(lerp(x0,tx,i/5),lerp(z0,tz,i/5),.7);A.n(.12,.1,500,250,'bandpass');await wait(.24)}await wait(.75);
/* there */
Object.assign(q,{m:2,x:tx,z:tz,yaw:y+PI,k:1,h:1,b:-1.5,smile:.9,mo:1,gape:.2,hp:-.1,hr:0,arm:0});burst(tx,tz,60,1.1);A.n(.7,1.3,3600,260);A.wail();rumble(900,1,.9);shake=calm?0:.03;
await tween(.26,t=>{q.b=lerp(-1.5,.93,t);q.gape=.2+.5*t;q.arm=t;const a=aim(cam,[q.x,q.b,q.z]);cam.pitch+=(a.pitch-cam.pitch)*.5},t=>t*(2-t));
await tween(.75,t=>{q.x=lerp(tx,cam.x+fx*.46,t);q.z=lerp(tz,cam.z+fz*.46,t);q.gape=.7+(calm?0:.08*sin(tm*31));q.hr=calm?0:sin(tm*23)*.09;const a=aim(cam,[q.x,q.b-.02,q.z]);cam.pitch+=(a.pitch-cam.pitch)*.4;cam.fov=lerp(64,58,t)},t=>t);
const cy=cam.y,by=q.b;A.gulp();burst(cam.x+fx*.5,cam.z+fz*.5,50,.9);await tween(.3,t=>{cam.y=lerp(cy,.1,t);q.b=lerp(by,.06,t)},t=>t*t);$('#fade').style.opacity=1;shake=0;A.n(1.4,.9,420,50);await wait(.4);if(run!==me)return;
/* under */
scn='deep';DROP=[];RIP=[];S.dp0=tm;Object.assign(cam,{x:0,y:0,z:0,yaw:0,pitch:1.15,roll:.12,fov:64,sx:0,sy:0});Object.assign(q,{m:3,x:0,z:.62,b:-1.7,yaw:PI,h:2,smile:.3,mo:0,gape:0,hp:0,hr:0,arm:0});A.drone(.45,.4);A.t(44,4.5,.5,'sine',30);for(let i=0;i<12;i++)A.t(R(160,420),.09,.09,'sine',R(500,900),i*R(.1,.24));fade(0,.35);
await tween(2.1,t=>{cam.roll=.12-.3*t;cam.pitch=lerp(1.15,.9,t)},t=>t);
await tween(1.5,t=>{q.b=lerp(-1.1,.0,t);cam.pitch=lerp(.9,.02,t);q.z=lerp(.8,.52,t);q.hr=.25*t});await wait(.35);A.s('beat',1.3);await tween(1.0,t=>{q.mo=t;q.smile=lerp(.3,1.7,t);q.z=lerp(.52,.4,t);cam.fov=lerp(64,54,t)});await wait(.3);A.crack();rumble(400,1,1);await tween(.14,t=>{q.gape=.8*t;q.z=lerp(.4,.16,t)},t=>t*t);
$('#fade').style.opacity=1;A.drone(0,.05);await wait(1.8);if(run===me)over('siren')}
/* a limb, or a rope of hair, from one point to the next */
const alignM=(a,d,X0)=>{const Y=norm(d).map(v=>-v),X=norm(cross(Y,X0||(abs(Y[2])>.9?[1,0,0]:[0,0,1]))),Z=cross(X,Y);return[...X,0,...Y,0,...Z,0,...a,1]},limbD=(a,b,r1,c,t='white',e=0,m=MS.tube)=>{const d=sub(b,a),l=hypot(...d)||.001;draw(m,t,mul(alignM(a,d),Sc(r1*2,l,r1*2)),c,e)};
function sirenDraw(q){const f=FC.sir,m=q.m,y=m>1?q.b:lerp(-.42,.052,min(q.k,1))+(q.k>1?.17*(q.k-1):0)+(q.k>.05?.007*sin(tm*1.7):0),M=mul(T(q.x,y,q.z),RY(q.yaw)),hd=mul(M,RX(q.hp),RZ(q.hr),Sc(1.12)),SK=[.62,.72,.62],HR=[.25,.29,.18];
/* the rest of her goes behind her face */
const B=mul(M,T(0,-.86,-.05),RX(.1)),X=(x,y,z)=>xf(B,[x,y,z]);if(m>1){limbD(xf(hd,[0,-.09,-.05]),X(0,.5,-.02),.05,SK,'scale');draw(MS.chest,'scale',mul(B,Sc(.9,1.05,.62)),SK);draw(MS.shawl,'fur',mul(B,T(0,.02,0),Sc(.72,1,.66)),HR.map(v=>v*1.35));
const TL=[[0,.02,0],[0,-.3,-.12],[0,-.62,-.42],[0,-.7,-.86],[0,-.42,-1.25],[0,.02,-1.5]],tr=[.165,.15,.12,.085,.05];for(let i=0;i<5;i++)limbD(X(...TL[i]),X(...TL[i+1]),tr[i],[.36,.46,.36],'scale');for(const s of[-1,1])draw(finM,'white',mul(B,T(0,.02,-1.5),RZ(s*.5+PI/2),RY(.5*s),Sc(2.6)),[.3,.4,.3]);gl.clear(gl.DEPTH_BUFFER_BIT)}
if(f.m._k!==(f.m._k=[q.gape,q.smile,q.mo].map(v=>round(v*60)).join()))headMesh(f,q,f.m);draw(f.m,f.t,hd,ONE,m===3?.16:.07);
/* her eyes. They shine back at you, like a gator's */
for(const e of f.eyes){draw(MS.ball,'white',mul(hd,T(e[0]*1.02,e[1]-.002,e[2]-.004),Sc(.026,.019,.02)),[.05,.07,.05]);draw(MS.ball,'white',mul(hd,T(e[0]*1.02,e[1]-.002,e[2]+.002),Sc(.0195,.0135,.0185)),[.84,.95,.5],.85);draw(MS.ball,'white',mul(hd,T(e[0]*1.0,e[1]-.002,e[2]+.0165),Sc(.0032,.0118,.0055)),[.02,.03,.01],1)}
draw(MS.ball,'fur',mul(hd,T(0,.05,-.04),Sc(.119,.145,.115)),HR.map(v=>v*1.5));for(const s of[-1,1]){const w=.12*sin(tm*2.1+s);draw(finM,'white',mul(hd,T(s*.112,.0,-.02),RY((s<0?PI:0)-s*(.55+w)),Sc(.82)),[.4,.45,.4])}
/* hair in thick wet ropes. On the water it spreads out around her and moves by itself */
const N=11,E=6;for(let i=0;i<N;i++){const a=1.2+i/(N-1)*(2*PI-2.4),ca=cos(a),sa=sin(a);let p=xf(hd,[sa*.095,.075,ca*.08-.02]);for(let j=1;j<=E;j++){const w=sin(tm*1.25-j*.95+i*1.7)*.055*j**.7,g=(1+((i*5)%4)*.14);let n;
if(q.h===0){const r=(.11+j*.105)*g;n=[sa*r+ca*w,.034-y+.012*sin(tm*1.6-j*1.1+i),ca*r-sa*w]}else if(q.h===1){const r=.115+.028*j;n=[sa*r+w*.6,.07-.125*j*g,ca*r*.8-.03*j+w*.4]}else{const r=.1+.085*j*g;n=[sa*r+w*1.3,.07+.055*j+w*.8,ca*r*.55-.05*j]}
const b=xf(M,n);if(q.k>.25||m>1)limbD(p,b,.03-.0036*j,j%2?HR:HR.map(v=>v*1.2),'fur',.04);p=b}}
if(m<2)return;
for(const s of[-1,1]){const u=q.arm||0,sh=X(s*.18,.47,.02),cR=[-cos(cam.yaw),0,sin(cam.yaw)],hn=m===2?[lerp(sh[0],cam.x+cR[0]*s*.19+sin(cam.yaw)*.27,u),lerp(sh[1]-.4,cam.y-.07,u),lerp(sh[2],cam.z+cR[2]*s*.19+cos(cam.yaw)*.27,u)]:xf(M,[s*(.27+.03*sin(tm*1.3+s)),-.16+.04*sin(tm*1.7),.2]),el=xf(M,[s*.4,-.42+.12*u,.1]);limbD(sh,el,.044,SK,'scale');limbD(el,hn,.034,SK,'scale');draw(finM,'white',mul(alignM(el,sub(hn,el)),T(s*.02,-.1,0),RZ(s<0?PI:0),Sc(.8)),[.36,.46,.36]);draw(handM(s,1,2,2),'white',mul(alignM(hn,sub(m===2?[cam.x,cam.y+.12,cam.z]:hd.slice?xf(hd,[0,.05,.3]):hn,el)),RY(s*.5)),SK)}}
/* water: rings, drops, and her */
function swDraw(){if(cam.x>-1&&S.sw<.02)return;const c0=[.5,.6,.52];for(const[x,z,t0,s]of RIP){const u=(tm-t0)/2.6;if(u<0||u>=1)continue;for(const k of[0,.22]){const v=u-k*.5;if(v<=0)continue;const f=(1-u)*.5;draw(ripM,'white',mul(T(x,.042,z),Sc(.12+v*1.5*s,1,.12+v*1.5*s)),c0.map((q,i)=>q*(.42+f*[.9,1,.85][i])),.12)}}
for(const[x,z,a,b,c,r,t0]of DROP){const t=tm-t0,y=b*t-4.9*t*t;if(y<-.05||t>1.4||hypot(x+a*t-cam.x,z+c*t-cam.z)<.45)continue;draw(MS.cube,'white',mul(T(x+a*t,.05+y,z+c*t),RY(t*5),Sc(r,r*1.7,r)),[.62,.72,.6],.25)}
if(S.si&&(S.si.k>.02||S.si.m>1))sirenDraw(S.si)}
const BUB=Array.from({length:34},(_,i)=>[R(-.7,.7),R(0,3),R(.25,1.3),R(.006,.022),R(.5,1.2)]);
function deepDraw(){const t=tm-S.dp0;gl.uniform1f(U.sky,0);gl.depthMask(false);gl.uniform1f(U.fd,9);draw(skyM,'white',mul(T(cam.x,-26,cam.z),Sc(1,3,1)));gl.uniform1f(U.fd,.42);gl.depthMask(true);/* the top of the water, getting further away */const h=.7+t*.95;for(let i=0;i<4;i++)draw(discM,'white',mul(T(.05*sin(tm+i),h-i*.004,.5),Sc((1.15-i*.24)*(1+.03*sin(tm*3+i)),1,(.95-i*.2)),RY(i)),[.2+i*.1,.34+i*.13,.27+i*.1].map(v=>v/(1+t*.38)),1);
for(const[x,y,z,r,v]of BUB){const Y=-1.4+(y+t*v)%3.4;draw(MS.ball,'white',mul(T(x+.03*sin(tm*5+y*9),Y,z),Sc(r)),[.4,.6,.5],.5)}for(let i=0;i<9;i++){let p=[-1.3+i*.33,-2.2,1.3+(i%3)*.3];for(let j=1;j<7;j++){const n=[p[0]+.07*sin(tm*.9+j+i*2),p[1]+.42,p[2]];limbD(p,n,.035-.003*j,[.09,.15,.09],'fur');p=n}}sirenDraw(S.si)}
function outTick(dt){if(pl.z<-.9){go('town',0,13.2,PI);return}swTick(dt);if(mode!=='play')return;""")
# stop the song when it shouldn't be playing
r("dlgTick(dt);MUS.tick(dt);","dlgTick(dt);MUS.tick(dt);if(SING.on&&(scn!=='out'||mode==='over'||mode==='title'||!S.si||!S.si.s))SING.stop(.6);")
# ---------- light + fog
a=s.index("else if(scn==='out'){gl.uniform3f(U.a1,.36,.25,.25)");b=s.index("\n",a)
s=s[:a]+"""else if(scn==='out'){const k=S.sw||0,m=(a,b)=>a.map((v,i)=>lerp(v,b[i],k)),q=S.si;gl.uniform3fv(U.a1,m([.36,.25,.25],[.52,.58,.5]));gl.uniform3fv(U.a2,m([.17,.11,.11],[.23,.27,.22]));gl.uniform3fv(U.md,norm([.2,.6,.75]));gl.uniform3fv(U.mc,m([.3,.22,.2],[.26,.32,.27]));gl.uniform3fv(U.fc,m(OFC,SFC));gl.uniform1f(U.fd,lerp(.05,.068,k));li.push([1.85,1.6,OZ-1.3,6.5,1.7*fl,1.2*fl,.55*fl],k>.5?[SWX+4,4.5,SWZ,19,.34,.46,.36]:[0,2.4,-1,6,.75,.45,.3]);if(q&&(q.k>.05||q.m>1))li.push(q.m>1?[cam.x,cam.y+.25,cam.z,2.8,.8,.9,.72]:[q.x+sin(q.yaw)*.7,.55,q.z+cos(q.yaw)*.7,2.4,.55*min(1,q.k),.68*min(1,q.k),.5*min(1,q.k)])}"""+s[b:]
r("const OFC=[.27,.17,.15];","const OFC=[.27,.17,.15],SFC=[.15,.19,.155],mixC=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));")
r("cab:[[.86,.66,.45],","deep:[[.5,.62,.54],[.2,.3,.26],[.022,.075,.062],.42],cab:[[.86,.66,.45],")
r("if(scn==='doc'){const q=S.dl??1;li.push","if(scn==='deep')li.push([cam.x,cam.y+.5,cam.z+.1,2.4,.75,.95,.8]);\nif(scn==='doc'){const q=S.dl??1;li.push")
r("draw(pathM,'dirt');gl.disable","draw(mudM,'dirt');draw(pathM,'dirt');draw(waterM,'water');gl.disable")
r("gl.uniform1f(U.fd,.0165);{const D=","swDraw();if((S.sw||0)<.6){gl.uniform1f(U.fd,.0165);const D=")
s=s.replace("gl.uniform1f(U.fd,.05);gl.depthMask(true);for(const[t,m]of SC.out.g)","gl.uniform1f(U.fd,lerp(.05,.068,S.sw||0));gl.depthMask(true);for(const[t,m]of SC.out.g)")
r("}}}gl.uniform1f(U.fd,.05);drift()}","}}}gl.uniform1f(U.fd,lerp(.05,.068,S.sw||0));drift()}\nelse if(scn==='deep')deepDraw();")
# ---------- skip list
r("['Mr. Sly and the badge',","['The swamp','Somebody\\'s singing out there, off the road to the cabin.',{...DONE,key:1,tr:3,sct:1},()=>go('out',path(26.5),26.5,-.7)],\n['Mr. Sly and the badge',")
open(p,'w').write(s)
