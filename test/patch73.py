p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
i=s.index("const P={x:-2.2,y:.95,z:5.6};await camTo(.5,{...P,...aim(P,[q.x,.35,q.z]),fov:50});");j=s.index("S.rs=0;S.rump=2;S.jn=1;save();q.hide=1;await wait(2.8);",i)
s=s[:i]+"""const P={x:-2.35,y:.92,z:5.5};await camTo(.8,{...P,...aim(P,[q.x,.42,q.z]),fov:48});
/* he gets both hands in his mouth */
q.sl=0;q.hy=0;const hm=()=>reach(q,xf(bodyM(q).hd,[0,-.07,.15])),A0=[.5,1.3,.5];q.gape=.12;await tween(1,t=>{const b=hm();q.aR=A0.map((v,i)=>lerp(v,b[i],t));q.aL=[...q.aR];q.gape=.12+.28*t;q.smile=1.3*t});await wait(.5);
const wet=(v=1)=>{A.n(.3,.85*v,460,90);A.n(.16,.5*v,1500,300,'bandpass',.04);A.t(R(70,110),.22,.22*v,'sawtooth',45)},snap=()=>{A.n(.035,.35,R(3500,6000),1800,'highpass');if(random()<.4)A.t(R(500,900),.05,.06,'square',200)},
pose=()=>{const k=S.sp,b=hm(),u=min(1,k*2.4);q.aR=[lerp(b[0],1.9,u),lerp(b[1],.5,u),lerp(b[2],.75,u)];q.aL=[...q.aR];q.gape=.4+.35*min(1,k*1.6);q.lean=-.24*min(1,k*2)},
tug=async(to,d,v)=>{const a=S.sp||0;wet(v);for(let i=0;i<3+to*14;i++)setTimeout(()=>{if(run===RR)snap()},i*45);rumble(160,.4*v,.6*v);await tween(.17,t=>{S.sp=max(.001,lerp(a,to+.025,t));shake=calm?0:.012*v;pose()},t=>t*(2-t));await tween(d,t=>{S.sp=to+.025*(1-t);shake=calm?0:.012*v*(1-t);q.hr=calm?0:sin(tm*47)*.035;pose()})},RR=run;S.gut=0;
/* a little at a time. He has to work at it */
tween(5.4,t=>{cam.fov=lerp(48,37,t)});for(const[a,b,c]of[[.03,.75,.5],[.065,.6,.6],[.105,.6,.75],[.15,.5,.9],[.205,.5,1]])await tug(a,b,c);
/* there's no bones in there */await tween(1.5,t=>{q.hr=.05*sin(t*9);pose()},t=>t);A.t(300,.6,.1,'sawtooth',180);laugh(9,250);await tween(1.3,t=>{const w=sin(tm*40);q.mo=.6+.4*w;q.hr=.1*sin(tm*9);pose()},t=>t);
/* and then it gives */
{let c=0,g=0;const a=S.sp;A.t(64,3.8,.35,'sawtooth',38);A.drone(.4,2);const f0=cam.fov,p0=cam.pitch;await tween(3.8,t=>{S.sp=lerp(a,.6,t)+(calm?0:.012*sin(tm*23));S.gut=.62*t;q.hr=calm?0:sin(tm*37)*.05;q.mo=.5+.5*sin(tm*13);shake=calm?0:.005+.007*t;cam.fov=lerp(f0,50,t);cam.pitch=lerp(p0,p0-.05,t);pose();if((c+=dtNow)>.09){c=0;snap()}if((g+=dtNow)>.5){g=0;wet(.6+.5*t);rumble(120,.3,.5)}},t=>t*.55+t*t*.45)}
await tween(.85,t=>{S.sp=.6+.1*t+(calm?0:.03*sin(tm*61)*t);S.gut=.62+.1*t;shake=calm?0:.012+.02*t;pose()},t=>t);
/* all of it at once */
S.bu=mkBurst(q);S.sp=0;q.hide=1;A.n(1.4,1.6,5200,220,'bandpass');A.n(.5,1.4,700,50);A.wail();A.crack();A.t(55,.9,1,'square',22);rumble(900,1,1);dark=1.35;for(let i=0;i<16;i++)A.n(.05,.3,R(2500,6000),1500,'highpass',.1+i*R(.05,.12));
await tween(.9,t=>{shake=calm?0:.05*(1-t);dark=lerp(1.35,1,t)});shake=0;A.drone(.04,.4);await wait(1.5);{const C={x:-2.75,y:.62,z:5.2};await camTo(2.4,{...C,...aim(C,[q.x,.05,q.z]),fov:44})}await wait(.5);laugh(4,210);await wait(1.3);await fade(1,1.4);if(run!==RR)return;
q.aR=q.aL=null;q.lean=0;S.bu=null;S.gut=0;A.drone(0,.02);S.sp=0;"""+s[j:]
r("sg:0,gfl:null,","bu:null,gut:0,sg:0,gfl:null,")
# ================= what he's stuffed with
i=s.index("const STR=Array.from({length:70}");j=s.index("function salTick(dt){",i)
s=s[:i]+"""const STRW=[.9,.71,.28],YRN=[.5,.075,.06],
/* threads still holding the two halves together: height, depth, when it lets go, thickness, straw or yarn */
FIB=Array.from({length:44},(_,i)=>{const y=i%3===0;return[R(.02,.98),R(-1,1),.1+.56*((i*.618)%1),y?R(.006,.011):R(.0028,.0045),y,R(0,6)]}),
LMP=Array.from({length:9},(_,i)=>[.06+i*.098,R(-.6,.6),R(.032,.055),R(0,6)]),
GUT=Array.from({length:5},(_,i)=>[i%2?1:-1,.16+i*.075,R(-.5,.5),R(1.1,1.9),R(0,6),R(.013,.02)]),
PIL=Array.from({length:80},()=>{const a=R(0,2*PI),q=.12+.75*sqrt(random());return[cos(a)*q,sin(a)*q,R(0,3),R(.08,.2),random()<.22,R(0,.05)]});
function ripDraw(q,k){const n=[cos(q.yaw),0,-sin(q.yaw)],fw=[sin(q.yaw),0,cos(q.yaw)],Ms={},pt=(y,z)=>[q.x+fw[0]*z,q.y*.72+y+.1,q.z+fw[2]*z],dp=y=>.115*(1.2-.45*y);
for(const s of[-1,1]){const M=Ms[s]=mul(T(q.x,-.1,q.z),RY(q.yaw),T(s*.42*k,.12*k,0),RZ(-s*.75*k),RY(-q.yaw),T(-q.x,.1,-q.z)),c=xf(M,[q.x,0,q.z]),m=norm(sub(xf(M,[q.x+n[0],0,q.z+n[2]]),c)).map(v=>v*s);gl.uniform4f(U.cp,m[0],m[1],m[2],-(m[0]*c[0]+m[1]*c[1]+m[2]*c[2]));mir=M;person(q);gl.uniform4f(U.cp,0,0,0,1);
/* wet lumps, still going, and straw packed in around them */
for(const[y,z,a,o]of LMP){const b=1+.22*sin(tm*3.1+o)+.1*sin(tm*7.7+o);draw(MS.ball,'cloth',mul(T(...pt(y,z*dp(y))),RY(q.yaw),Sc(.03+.012*b,a*b,a*1.15*b)),[.44+.1*b,.07,.055],.06)}
for(let i=0;i<46;i++){const y=(i*.618%1)*.95,z=((i*.377)%1-.5)*2*dp(y),r0=i%5===0;draw(MS.cube,'white',mul(T(...pt(y,z)),RY(q.yaw),T(-s*.02,0,0),RZ(s*(PI/2+sin(i*5)*.7+(calm?0:.16*sin(tm*5+i*1.7)))),RX(sin(i*3)*.5),Sc(r0?.013:.0075,.05+.12*((i*.77)%1),r0?.013:.0075)),r0?YRN:STRW.map(v=>v*(.7+.4*((i*.37)%1))),r0?.08:.22)}mir=null}
/* the threads. They pull tight, and then they go */
for(const[y,z,th,r,yn,o]of FIB){const w=pt(y*.95,z*dp(y)*.8),a=xf(Ms[-1],w),b=xf(Ms[1],w),d=hypot(...sub(b,a)),K=yn?YRN:STRW,e=yn?.08:.22;if(d<.012)continue;if(k<th){const sg=.35*d*max(0,1-k/th),P=u=>[lerp(a[0],b[0],u),lerp(a[1],b[1],u)-sg*sin(u*PI)+(calm?0:.004*sin(tm*31+o+u*9)*(k/th)),lerp(a[2],b[2],u)];let p=a;for(let i=1;i<=4;i++){const c=P(i/4);limbD(p,c,r*(1-.45*(k/th)*sin(i/4*PI)),K,'white',e);p=c}}
else for(const[f,g]of[[a,b],[b,a]]){const u=min(1,(k-th)/.07),L=.06+.09*((o*7)%1),c=norm(sub(g,f)),sw=sin(tm*6+o)*.02,m=[f[0]+c[0]*L*.6*(1-u*.7)+sw,f[1]-L*.4*u,f[2]+c[2]*L*.6*(1-u*.7)],h=[m[0]+c[0]*L*.4*(1-u)+sw,m[1]-L*.7*u,m[2]+c[2]*L*.4*(1-u)];limbD(f,m,r,K,'white',e);limbD(m,h,r*.8,K,'white',e)}}
/* and what falls out of him, in ropes */
const G=S.gut||0;if(G>.01)for(const[s,y,z,L,o,r]of GUT){const st=xf(Ms[s],pt(y,z*dp(y))),ln=L*G*1.5,ox=fw[0]*.24+n[0]*s*.1*sin(o),oz=fw[2]*.24+n[2]*s*.1*sin(o),fall=st[1]+.12;let p=st;for(let i=1,N=Math.ceil(ln/.075);i<=N;i++){const u=min(i*.075,ln),f=min(1,u/fall),v=max(0,u-fall),a=o+v*13,rr=.05+.075*(v%.5)/.5;const c=[st[0]+ox*sin(f*PI/2)+(v?cos(a)*rr-cos(o)*.05:0)+.012*sin(tm*2.3+i),max(.02+.016*floor(v/.45),st[1]-(fall-.02)*f*f*(1.6-.6*f)),st[2]+oz*sin(f*PI/2)+(v?sin(a)*rr-sin(o)*.05:0)];limbD(p,c,r*(1+.18*sin(i*2.1-tm*4)),i%2?YRN:[.68,.14,.1],'cloth',.05);p=c}}
pileDraw(q,G*1.25)}
function pileDraw(q,G){const N=min(PIL.length,floor(G*PIL.length));for(let i=0;i<N;i++){const[x,z,a,l,y,h]=PIL[i],d=min(1,(G*PIL.length-i)/5);draw(MS.cube,'white',mul(T(q.x+x*(.4+.6*d),.012+h+(1-d)*.4,q.z+z*(.4+.6*d)),RY(a),RX(PI/2-.12+(1-d)*2),Sc(y?.013:.008,l,y?.013:.008)),y?YRN:STRW.map(v=>v*(.65+.35*((i*.37)%1))),y?.04:.14)}}
const mkBurst=q=>({t:tm,x:q.x,z:q.z,hat:q.hat,hc:q.hatc,sk:q.sk,p:Array.from({length:230},(_,i)=>{const y=i%4===0,at=i<46,a=at?atan2(cam.x-q.x,cam.z-q.z)+R(-.4,.4):R(0,2*PI),v=at?R(1.6,3.4):R(.4,3.1),o={x:q.x+R(-.12,.12),y:R(.1,.75),z:q.z+R(-.12,.12),vx:sin(a)*v,vz:cos(a)*v,vy:at?R(.6,2.1):R(.8,4.3),y1:y,l:y?R(.16,.42):R(.07,.2),a:R(0,6),w:R(-11,11),r:y?R(.007,.013):R(.0035,.006),g:y?1:R(.42,.75),c:R(.65,1.1),h:R(0,.05)};let t=0;while(t<4&&o.y+o.vy*(1-exp(-1.5*t))/1.5-4.9*o.g*t*t*(t<.6?1:.6+.4*.6/t)>.012)t+=.03;o.tl=t;return o}),
s:Array.from({length:7},(_,i)=>[R(-.17,.17),R(-.06,.1),R(-1.3,1.3),R(.03,.075),i%2,R(.08,.5)])});
function burstDraw(){const b=S.bu,t=tm-b.t;pileDraw(b,1);for(const o of b.p){const u=min(t,o.tl),e=(1-exp(-1.5*u))/1.5,x=o.x+o.vx*e,z=o.z+o.vz*e,dn=t>=o.tl,y=dn?.014+o.h*.4:max(.014,o.y+o.vy*e-4.9*o.g*u*u*(u<.6?1:.6+.4*.6/u));if(hypot(x-cam.x,y-cam.y,z-cam.z)<.22)continue;const K=o.y1?YRN.map(v=>v*(.8+.5*o.c)):STRW.map(v=>v*o.c),M=mul(T(x,y,z),RY(o.a+(dn?0:0)),RX(dn?PI/2:o.a*2+o.w*u));if(!o.y1){draw(MS.cube,'white',mul(M,Sc(o.r*2,o.l,o.r*2)),K,.2);continue}let p=xf(M,[0,0,0]);for(let i=1;i<4;i++){const c=xf(M,[.05*sin(o.a+i*2+(dn?0:t*6)),o.l*i/3,.05*cos(o.a*2+i*1.7)*(dn?.1:1)]);limbD(p,c,o.r,i%2?K:K.map(v=>v*1.35),'cloth',.05);p=c}}
/* his hat comes down last */{const e=min(t/1.5,1),y=max(.09,.8+2.6*t-3.6*t*t);draw(MS[b.hat]||MS.hat,'cloth',mul(T(b.x-.42*e,y,b.z-.3*e),RY(t<1.1?t*5:5.5),RX(y>.1?sin(t*7)*.6:.18),Sc(1.15)),b.hc||[.2,.15,.1])}
/* one hand's still got something to say */{const w=t>2.2&&t<7?abs(sin(t*5.5))*(.5+.5*sin(t*1.3)):.3;draw(handM(-1,0,round(10*clamp(.25+.6*w)),0),'white',mul(T(b.x+.05,.2,b.z+.2),RY(1.1),RX(PI-.35),RZ(.3),Sc(1.05)),b.sk||[.62,.54,.42]);limbD([b.x+.04,.17,b.z+.17],[b.x+.02,-.05,b.z+.09],.028,[.3,.25,.2],'cloth')}
/* some of it lands on you */if(t>.13&&t<5.5){const f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],rt=[-cos(cam.yaw),0,sin(cam.yaw)],up=cross(rt,f);for(const[x,y,a,l,yn,v]of b.s){const Y=y-.018*v*(t-.13)**1.7,at=(X,Z)=>[0,1,2].map(i=>[cam.x,cam.y,cam.z][i]+f[i]*.3+rt[i]*X+up[i]*Z),p=at(x-sin(a)*l,Y-cos(a)*l),q=at(x+sin(a)*l*.2,Y+cos(a)*l*.2+.004),c=at(x+sin(a)*l,Y+cos(a)*l);limbD(p,q,yn?.0028:.0014,yn?YRN:STRW,'white',.12);limbD(q,c,yn?.0026:.0012,yn?YRN:STRW,'white',.12)}}}
"""+s[j:]
i=s.index("if(p===LM&&S.sp>0){ripDraw(p,S.sp);continu")
r("for(const k in PE){const p=PE[k];if(p===LM&&S.sp>0){","if(S.bu)burstDraw();for(const k in PE){const p=PE[k];if(p===LM&&S.sp>0){")
open(p,'w').write(s)
