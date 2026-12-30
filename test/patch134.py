p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- the badge can still be bought after Nobody's all right ----------
rep("if(S.bk&&!S.badge){await sell('badge'","if((S.bk||S.sv&&S.tr>3)&&!S.badge){await sell('badge'")
# ---------- Oscar really cuts your hair ----------
rep("const o=.1+(calm?0:.1*(1+sin(tm*9)));for(const q of[-1,1])dr(MS.snip","const o=p.sno!=null?.03+.3*p.sno:.1+(calm?0:.1*(1+sin(tm*9)));for(const q of[-1,1])dr(MS.snip")
rep("async function haircut(){","""/* a lock at a time: he lifts it, takes a snip or two under his fingers, and lets it go. He stops when he's talking */
const HCS=[[.07,1.13,-2.22],[.02,1.17,-2.18],[.1,1.09,-2.25],[-.05,1.16,-2.19],[-.1,1.1,-2.24],[-.02,1.18,-2.22]];
async function cutting(){const me=run,p=osc,L=onto(p,1),R_=onto(p,-1),l=[-.1,1.2,-1.99],r=[.3,1.27,-1.94],ln=[...l],rn=[...r],v=[0,0,0,0,0,0],on=()=>run===me&&S.seat;let x0=p.x,lk=0,sp=0;
const put=(dt,k)=>{for(let i=0;i<3;i++){for(const[a,b,o]of[[l,ln,0],[r,rn,3]]){v[i+o]+=(k*k*(b[i]-a[i])-1.7*k*v[i+o])*dt;a[i]+=v[i+o]*dt}}L(l,{o:.42,f:lk,wf:-.1,tw:.2,k:0});R_(r,{o:.42,f:.75,wf:-.1,tw:-.15,k:0});const talk=dl&&dl.who===p.name&&!dl.done;sp+=((talk?1:0)-sp)*min(1,dt*4);p.hp=lerp(.34,.02,sp);p.hy=lerp(clamp((l[0]-p.x)*.9,-.3,.3),0,sp);p.lean=.1-.05*sp},go_=(d,k=9)=>tween(d,()=>put(min(.05,dtNow||.016),k),t=>t),idle=async()=>{while(on()&&dl&&dl.who===p.name&&!dl.done){ln[0]=p.x-.24+.01*sin(tm*1.3);ln[1]=1.17;ln[2]=-1.98;rn[0]=p.x+.2;rn[1]=1.25+.008*sin(tm*1.7);rn[2]=-1.95;lk=.3;await go_(.12,6)}};
for(let i=0;on();i++){await idle();if(!on())break;const h=HCS[i%HCS.length];if(i%3===2)x0=x0>0?-.12:.22;const x1=p.x;let u=0;
/* down into it with two fingers, and up */ln[0]=h[0]-.05;ln[1]=h[1]-.03;ln[2]=h[2]+.02;rn[0]=h[0]+.17;rn[1]=h[1]+.09;rn[2]=h[2]+.12;lk=.15;await tween(i%3===2?1:.55,t=>{p.x=lerp(x1,x0,t);p.yaw=PI+clamp(p.x*.5,-.2,.2);put(min(.05,dtNow||.016),8)});if(!on())break;lk=.7;A.n(.05,.05,3600,1800);ln[1]=h[1]+.075;await go_(.45,7);
/* the blades go in under his fingers */rn[0]=h[0]+.055;rn[1]=h[1]+.07;rn[2]=h[2]+.035;p.sno=.9;await go_(.35,10);for(let c=0;c<2+i%2&&on();c++){A.n(.035,.2,5400,2600,'highpass');await tween(.09,t=>{p.sno=.9*(1-t);put(min(.05,dtNow||.016),10)});S.hf={x:h[0],y:h[1]+.02,z:h[2],t:0,q:i*3+c};if(!calm)cam.roll=.004*(c%2?1:-1);await tween(.13,t=>{p.sno=.7*t;cam.roll*=.9;rn[0]-=.0009;put(min(.05,dtNow||.016),10)})}
/* and he lets it fall */lk=.1;ln[1]=h[1]+.03;ln[2]=h[2]+.07;rn[0]=h[0]+.17;rn[1]=h[1]+.1;rn[2]=h[2]+.1;p.sno=.25;await go_(.4,7)}
p.sno=null}
const hairD=()=>{const q=S.hf;if(!q)return;for(let i=0;i<4;i++){const a=i*2.4+q.q,t=q.t;draw(MS.cube,'white',mul(T(q.x+sin(a)*(.01+.05*t),q.y-1.6*t*t-.05*t,q.z+cos(a)*(.01+.05*t)),RY(a+t*5),RX(a*2+t*7),Sc(.003,.03,.004)),[.2,.12,.08])}};
async function haircut(){""")
rep("Object.assign(osc,{J:null,x:.42,z:-1.6,yaw:PI+.2,hold:'snip',aR:[1.35,.9,-.15],aL:[1.1,1,.1]});const c={x:0,y:1.2,z:-2.3};S.seat=1;","Object.assign(osc,{J:null,x:.22,z:-1.62,yaw:PI+.1,hold:'snip',sno:.25,aR:null,aL:null,hy:0});const c={x:0,y:1.1,z:-2.3};S.seat=1;S.hf=null;void cutting();")
rep("aim(c,[.2,1.42,-6.2]),fov:27,sy:-.42,sx:0,roll:0});osc.look=[0,1.25,-5.7];await fade(0,.6);snip();","aim(c,[.05,1.42,-6.3]),fov:18.5,sy:-.2,sx:0,roll:0});osc.look=[0,1.25,-5.7];await fade(0,.6);")
rep("o.push('That\\'ll do. Looks good.');snip();const i=","o.push('That\\'ll do. Looks good.');const i=")
rep("for(const a of(q.b||q.a)){await say(osc.name,a);snip()}osc.hold='snip';osc.aR=[1.35,.9,-.15];\nsave()}","for(const a of(q.b||q.a))await say(osc.name,a);save()}")
rep("S.hc=1;save();await fade(1,.4);S.seat=0;","S.hc=1;save();await fade(1,.4);S.seat=0;S.hf=null;")
rep("hold:null,aR:null,aL:null,look:null});Object.assign(cam,{x:-.8,z:-1.4","hold:null,sno:null,aR:null,aL:null,hp:0,hy:0,lean:0,look:null});Object.assign(cam,{x:-.8,z:-1.4")
rep("person(osc);if(mode==='title')person(you);","person(osc);hairD();if(mode==='title')person(you);",2)
rep("if(scn==='bsh'){const go=mode==='play'","if(scn==='bsh'){if(S.hf&&(S.hf.t+=dt)>.8)S.hf=null;const go=mode==='play'")
# ---------- the woman in the water ----------
rep("const far=q=>{let m=-1","""/* first just her eyes. She waits there a second, then the rest of her face comes up */
const sirY=k=>k<.36?.62*ease(k/.36):k<.62?.62+.03*ease((k-.36)/.26):.65+.35*ease((k-.62)/.38);
const far=q=>{let m=-1""")
rep("lerp(q.oy==null?-1:-.42,q.oy==null?.64:.052,min(q.k,1))","lerp(q.oy==null?-1:-.42,q.oy==null?.62:.052,q.oy==null?sirY(min(q.k,1)):min(q.k,1))")
rep("(q.k>1?.17*(q.k-1):0)","(q.k>1?(q.oy==null&&!(m>1)?.1:.17)*(q.k-1):0)")
rep("q.k=clamp(q.k+(q.up?dt/3.8:-dt/2.4))","q.k=clamp(q.k+(q.up?dt/4.8:-dt/2.4))")
rep("draw(MS.chest,'scale',mul(M,T(0,-.84,-.05),RX(.08),Sc(.86,1.05,.62)),SK,.12);","draw(MS.chest,'scale',mul(M,T(0,-.88,-.05),RX(.08),Sc(1.02,1.05,.62)),SK,.12);if(sz>1)for(const s of[-1,1]){const a=xf(M,[s*.02,-.26,-.045]),b=xf(M,[s*.235,-.37,-.05]);limbD(a,b,.125,SK,'scale',.12);draw(MS.ball,'scale',mul(T(...b),Sc(.125)),SK,.12)}")
rep("q.hr=.1*sin(tm*.7)*q.k;q.smile=","""/* she's the one singing. Her head goes with it */
{const v=q.k>.62&&!calm?clamp((q.k-.62)/.3):0,o=.5+.5*sin(tm*1.9+.7*sin(tm*.8));q.mo+=(v*(.06+.2*o*o)-q.mo)*min(1,dt*5);const dr=.09*sin(tm*.43)*dt;q.x+=cos(b)*dr;q.z-=sin(b)*dr;q.hp=-.05*v*o+.03}
q.hr=(.1*sin(tm*.7)+.07*sin(tm*1.15+1))*q.k;q.smile=""")
rep("tween(.7,t=>{cam.yaw+=angd(cam.yaw,a0.yaw)*.15;","const mo0=q.mo,hr0=q.hr,hp0=q.hp;tween(.7,t=>{q.mo=mo0*(1-t);q.hr=hr0*(1-t);q.hp=hp0*(1-t);cam.yaw+=angd(cam.yaw,a0.yaw)*.15;")
# ---------- he touches his hat ----------
rep("yaw:PI,walk:0,hy:0,hp:.3,lean:.1,aR:[1.25,.5,-.05],aL:null,hold:null","yaw:PI,walk:0,hy:0,hp:.3,lean:.1,aR:null,aL:null,hold:null")
rep("tween(.75,t=>{rider.hr=.2*t});await wait(.8);await say(rider.name,'Pardon.');rider.hr=0;rider.aR=null;rider.hp=0;rider.lean=0;","""{rider.aL=[.1,.25,.06];const R_=onto(rider,-1),br=(u,d=0)=>{const b=xf(bodyM(rider).hd,[-.265,.055-.012*d,.15]),o=xf(bodyM(rider).t,[-.3,.12,.24]),c=[0,1,2].map(i=>lerp(o[i],b[i],u)+(i===1?.03*sin(u*PI):0));rider.aR=R_(c,{o:.62,f:.2+.35*u,pt:.6*u,wf:-.1*u,tw:-.3*u,k:0})};
await tween(.75,t=>{rider.hr=.1*t;br(t)});await tween(.4,t=>{rider.hp=.3+.12*t;br(1,t)});tween(.55,t=>{rider.hp=.42-.16*t;br(1,1-t)});await say(rider.name,'Pardon.');void tween(.6,t=>{rider.hr=.1*(1-t);rider.hp=.26*(1-t);rider.lean=.1*(1-t);br(1-t)}).then(()=>{rider.aR=rider.aL=null});await wait(.35)}""")
#@@MORE
open(p,'w').write(s)
