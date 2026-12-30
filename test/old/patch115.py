import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# ================= the siren: nothing of her shows under the water, and she takes it with both hands
r("if(S.si&&(S.si.k>.02||S.si.m>1))sirenDraw(S.si);if(S.her){","{const cl=S.si&&S.si.m===2;if(cl)gl.uniform4f(U.cp,0,1,0,-.034);if(S.si&&(S.si.k>.02||S.si.m>1))sirenDraw(S.si);if(S.her){")
r("draw(MS.flame,'white',L,[1,.86,.5],1)}lanDraw()}\nconst BUB","draw(MS.flame,'white',L,[1,.86,.5],1)}if(cl)gl.uniform4f(U.cp,0,0,0,1)}lanDraw()}\nconst BUB")
r("if(m<2)return;\nfor(const s of[-1,1]){const u=q.arm||0,","""if(m<2)return;
if(q.ik){/* real arms, that bend, with hands that stay on what they're holding */
const R0=norm(sub(xf(M,[1,0,0]),xf(M,[0,0,0]))),F0=norm(sub(xf(M,[0,0,1]),xf(M,[0,0,0])));for(const s of[-1,1]){const h=q.ik[s>0?1:0],sh=X(s*.18,.47,.02),rest=xf(M,[s*.3,-.62,.12]),hn=rest.map((v,i)=>lerp(v,h.p[i],h.u)),d=sub(hn,sh),D=hypot(...d)||.01,a=max(.31,D*.505),b=max(.33,D*.505),x=(a*a-b*b+D*D)/(2*D),w=sqrt(max(0,a*a-x*x)),dn=norm(d),P0=[0,1,2].map(i=>R0[i]*s*.75-F0[i]*.35-(i===1?.9:0)),dt=P0[0]*dn[0]+P0[1]*dn[1]+P0[2]*dn[2],P=norm(P0.map((v,i)=>v-dn[i]*dt)),el=sh.map((v,i)=>v+dn[i]*x+P[i]*w);
limbD(sh,el,.044,SK,'scale');draw(MS.ball,'scale',mul(T(...el),Sc(.043)),SK);limbD(el,hn,.034,SK,'scale');draw(finM,'white',mul(alignM(el,sub(hn,el)),T(s*.02,-.1,0),RZ(s<0?PI:0),Sc(.8)),[.36,.46,.36]);
/* fingers go where she's reaching, palm to the thing */const fw=norm(sub(hn,el)),dir=norm(fw.map((v,i)=>lerp(v,h.d[i],h.u))),N=h.n,Y=dir.map(v=>-v),Z=norm(sub(N,Y.map(v=>v*(N[0]*Y[0]+N[1]*Y[1]+N[2]*Y[2])))).map(v=>v*h.z),Xx=cross(Y,Z);draw(handM(s,1,round(h.c||0),2),'white',[...Xx,0,...Y,0,...Z,0,...hn,1],SK)}return}
for(const s of[-1,1]){const u=q.arm||0,""")
i=s.index("/* both hands */\nawait tween(1.7");j=s.index("/* what she's been singing for */",i)
s=s[:i]+"""/* she reaches for it. She stops short, like it might not be there */
const Rg=[-fz,0,fx],Hh=(o={})=>({u:0,p:[0,0,0],d:[-fx,0,-fz],n:[0,0,1],z:1,c:1,...o}),M=mul(lanM(),T(0,-.17,.075)),g=[M[12],M[13]-.13,M[14]];q.ik=[Hh(),Hh()];
/* where each hand goes on the lantern, once she's got it. Rg is to her left */
const on=(c,o=0,h=0)=>{for(const s of[-1,1]){const k=q.ik[s>0?1:0],e=Rg.map(v=>v*s);k.p=[c[0]+e[0]*(.088+o)+fx*.03,c[1]-.035-.03*h+(s>0?.02:-.02),c[2]+e[2]*(.088+o)+fz*.03];k.n=e.map(v=>-v);k.d=norm([-fx*.8-e[0]*.55,.12+.1*h,-fz*.8-e[2]*.55])}};
on(g,.05);await tween(2.1,t=>{on(g,.05+.02*sin(t*PI));q.ik[HS].u=.93*ease(clamp(t*1.25));q.ik[1-HS].u=.9*ease(clamp((t-.25)/.75));q.hp=lerp(.12,.26,t);q.hr=.1*t},t=>t);await wait(.7);
/* got it */
await tween(.6,t=>{on(g,.05*(1-t));for(const k of q.ik){k.u=lerp(k.u,1,t);k.c=1+3*t}});A.s('chain',.3,1.1);await wait(.35);S.her=[...g,y];S.lh=0;S.lw=.001;void tween(1.1,t=>S.lw=max(.001,t)).then(()=>S.lw=0);
const ln=u=>{const c=herX(q,[0,.37,.235]);return[lerp(g[0],c[0],u),lerp(g[1],c[1],u)+.05*sin(u*PI),lerp(g[2],c[2],u)]},hold=(u,k=1)=>{const c=ln(u);S.her=[...c,y];on(c,0,u);const w=clamp((c[1]-.02)/.35);S.hugL=[c[0]-fx*.16,max(.14,c[1]+.06),c[2]-fz*.16,5.5,3.6*w*k,2.3*w*k,.95*w*k]},keep=()=>hold(1);
await tween(2.6,t=>{hold(t);q.hr=.1*(1-t)},t=>t*t*(3-2*t));
await tween(1.8,t=>{q.hp=lerp(.26,.42,t);keep()});await wait(.5);
"""+s[j:]
r("A.n(2.6,.14,700,180,'bandpass');ripple(tx,tz,1);await tween(5,t=>{q.b=lerp(1.0,-1.75,t);","A.n(2.6,.14,700,180,'bandpass');ripple(tx,tz,1);await tween(5.4,t=>{q.b=lerp(1.0,-1.15,t);")
r("S.her=null;q.k=0;q.m=0;q.s=0;q.up=0;{const c=[tx,.2,tz];","S.her=null;q.ik=null;q.k=0;q.m=0;q.s=0;q.up=0;for(let i=0;i<5;i++)ripple(tx+R(-.15,.15),tz+R(-.15,.15),R(.3,.6));{const c=[tx,.2,tz];")
r("async function herLamp(){","/* which of her hands is nearer the lantern */const HS=1;\nasync function herLamp(){")
r("hp:.12,hr:0,arm:0,hug:0});ripple(tx,tz,1.2);","hp:.12,hr:0,arm:0,hug:0,ik:[0,1].map(()=>({u:0,p:[0,0,0],d:[0,0,1],n:[0,0,1],z:1,c:1}))});ripple(tx,tz,1.2);")
r("Object.assign(q,{m:2,x:tx,z:tz,yaw:y+PI,k:1,h:1,b:-1.5,smile:.9,","Object.assign(q,{ik:null,m:2,x:tx,z:tz,yaw:y+PI,k:1,h:1,b:-1.5,smile:.9,")
# my hand lets go and drops out of sight
r("function lanDraw(){if(!(S.lh>0)||S.show)return;const M=lanM(),","function lanDraw(){const lw=S.lw||0;if(!(S.lh>0)&&!lw||S.show)return;const l0=S.lh;if(lw)S.lh=1;const M=lw?mul(T(0,-.75*lw*lw,0),lanM()):lanM();S.lh=l0;const ")
r("Sc(.1,.95,.1)),[.34,.23,.17]);const L=mul(M","Sc(.1,.95,.1)),[.34,.23,.17]);if(lw)return;const L=mul(M")
r("scn=to;S.lh=S.hg=0;","scn=to;S.lh=S.lw=S.hg=0;")
# ================= Nobody's face: he takes it at the hairline and pulls it down
i=s.index("function peel(p){");j=s.index("\n",s.index("gl.uniform4f(U.cp,0,0,0,1)}",i))
s=s[:i]+"""let PLM=null;const PLI=16,PLJ=26;
function peel(p){const k=S.peel,fm=p.fm||p.f0,{hd}=bodyM(p),W=PLI+1;if(!PLM)PLM={b:gl.createBuffer(),i:gl.createBuffer(),n:0};
if(!fm.pl){fm.pl=[];for(let j=0;j<=PLJ;j++)for(let i=0;i<=PLI;i++){const th=(i/PLI*2-1)*1.42,ph=lerp(.3,2.86,j/PLJ),nx=sin(th)*sin(ph),ny=cos(ph),nz=cos(th)*sin(ph),q=skull(fm,{gape:0,smile:0,mo:0},nx,ny,nz);fm.pl.push([q[0]*1.045,q[1]*1.03+.002,q[2]*1.045+.004,th/(2*PI)+.5,ph/PI])}}
const G=fm.pl,o=xf(hd,[0,0,0]),Fz=norm(sub(xf(hd,[0,0,1]),o)),Rx=norm(sub(xf(hd,[1,0,0]),o)),hs=hypot(...sub(xf(hd,[1,0,0]),o)),mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],off=(a,x,y,z)=>[a[0]+Rx[0]*x+Fz[0]*z,a[1]+Rx[1]*x+y+Fz[1]*z,a[2]+Rx[2]*x+Fz[2]*z],
D=clamp(k/.8),e0=clamp((k-.8)/.2),e=1-(1-e0)**3,rel=ease(clamp((k-.87)/.13));let gr=p.grip,gl_=p.handL||gr;
if(S.pf){const t=tm-S.pf.t,y=max(.05,S.pf.g[1]-4.9*t*t);gr=[S.pf.g[0],y,S.pf.g[2]];gl_=gr}else if(!gr)return;const HL=mix(gl_,off(gr,.045,-.015,.01),S.pf?1:rel),
at=(a,rw)=>{const y=clamp(rw)*PLJ,j=min(PLJ-1,floor(y)),i=round((a+1)/2*PLI),q=n=>G[n*W+i];return xf(hd,mix(q(j),q(j+1),y-j))},sway=calm?0:.012*sin(tm*2.3)*e,fl=S.pf?clamp((.42-(gr[1]-.05))/.3):0,
/* how far down the line's got, a bit behind at the sides */Dl=a=>clamp(D*(1+.1*(1-D))-.13*a*a*sin(D*PI)),
flap=(a,u,Da)=>{const L=at(a,Da),H=off(mix(gr,HL,(a+1)/2),0,-.022*(1-a*a),.012*cos(a*8)*(1-.5*e)),B=off(mix(gr,HL,.5),a*.062+sway,-.3*hs*1.05*(1-fl)-(fl?.02:0),.02+fl*.14),P0=mix(L,B,e),m=mix(gr,HL,.5),P1=mix(off(L,a*.012,-.012,.085*hs*(.35+.65*D)),off(m,a*.15,-.13*(1-fl),.035+fl*.05),e),v=1-u;return[0,1,2].map(i=>v*v*P0[i]+2*v*u*P1[i]+u*u*H[i])},P=[],K=[];
for(let j=0;j<=PLJ;j++)for(let i=0;i<=PLI;i++){const a=i/PLI*2-1,rw=j/PLJ,Da=k<.012?0:Dl(a);if(Da<.004||D<1&&rw>=Da){/* still on */const g=xf(hd,G[j*W+i]),q=exp(-(rw-Da)*13)*(D>0?1:0)*(1-e);P.push(off(g,0,-.012*q,.014*q));K.push([1-.12*q,1-.3*q,1-.32*q])}else{const u=clamp((Da-rw)/Da);P.push(flap(a,u,Da));const c=1-e*.94,s1=.82+.18*u;K.push([lerp(1,.92*s1,c),lerp(1,.42*s1,c),lerp(1,.36*s1,c)])}}
const v=[],ix=[],AT=(i,j)=>P[clamp(j,0,PLJ)*W+clamp(i,0,PLI)];for(let j=0;j<=PLJ;j++)for(let i=0;i<=PLI;i++){const n=norm(cross(sub(AT(i,j+1),AT(i,j-1)),sub(AT(i+1,j),AT(i-1,j)))),q=j*W+i;v.push(...P[q],...n,G[q][3],G[q][4],...K[q])}
for(let j=0;j<PLJ;j++)for(let i=0;i<PLI;i++){const a=j*W+i,b=a+W;ix.push(a,b,a+1,a+1,b,b+1)}
gl.bindBuffer(gl.ARRAY_BUFFER,PLM.b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.DYNAMIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,PLM.i);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.DYNAMIC_DRAW);PLM.n=ix.length;draw(PLM,fm.t);
/* what was holding it on */
if(D>.05&&e<.4)for(let i=0;i<9;i++){const a=-.82+i*.205,Da=Dl(a),w=.5+.5*sin(i*2.7+D*19);if(Da<.05||w<.18)continue;const A0=at(a,max(0,Da-.05-.05*w)),q=off(A0,0,0,-.012),B0=flap(a,min(1,.1+.14*w),Da);limbD(q,mix(q,B0,1-e*2.4),.0022+.002*w,[.5,.13,.11])}}
/* he digs in at the hairline with both hands, and pulls. It stretches, and it comes down off him, and then it lets go */
const rch=(p,q,s,o=.5)=>{const t=bodyM(p).t,h=p.h,S0=xf(t,[s*(p.round?.192:.215)*p.w,p.round?.475:.5,0]),d=sub(q,S0),ax=i=>[t[i*4]/h,t[i*4+1]/h,t[i*4+2]/h],l=[0,1,2].map(i=>{const v=ax(i);return(v[0]*d[0]+v[1]*d[1]+v[2]*d[2])/h}),a=.3,b=.37,D=clamp(hypot(...l),.14,.66),k=D/(hypot(...l)||1),L=l.map(v=>v*k),dd=[s*sin(o),-cos(o),0],m=dd[0]*L[0]+dd[1]*L[1],R_=hypot(m,L[2])||.01,c=(a*a+D*D-b*b)/2,u=atan2(L[2],m)-acos(clamp(c/(a*R_),-1,1)),e=PI-acos(clamp((a*a+b*b-D*D)/(2*a*b),-1,1)),E=[a*cos(u)*dd[0],a*cos(u)*dd[1],a*sin(u)],F=sub(L,E),/* the forearm, seen from the upper arm */F1=F[0]*cos(o)+s*F[1]*sin(o),Fy=-F[0]*s*sin(o)+F[1]*cos(o),Fz=F[2]*cos(u)+Fy*sin(u);return[u,e,o,s*atan2(F1,Fz)]};
async function skinOff(n,d,swap,each=()=>{}){const ca=[0,0,0],cb=[0,0,0],pt=(x,y,z)=>xf(bodyM(n).hd,[x,y,z]),pose=(y,z,w,c,m=1,A0,B0)=>{const f=[-.1,.1,c,0],oo=lerp(.38,.62,clamp((y+.3)/.45)),TA=pt(-w,y,z),TB=pt(w,y,z);
/* steer by where the fingers really are */if(m>=1&&n.grip&&n.handL)for(const[c0,g,t]of[[ca,n.grip,TA],[cb,n.handL,TB]])for(let i=0;i<3;i++)c0[i]=clamp(c0[i]+(t[i]-g[i])*.08,-.14,.14);const a=[...rch(n,TA.map((v,i)=>v+ca[i]),-1,oo),...f],b=[...rch(n,TB.map((v,i)=>v+cb[i]),1,oo),...f];n.aR=a.map((v,i)=>lerp((A0||a)[i]||0,v,m));n.aL=b.map((v,i)=>lerp((B0||b)[i]||0,v,m))};n.snp=26;const a0=n.aR||[.1,.2,.08],b0=n.aL||[.1,.2,.08],h0=n.hp,Z=.125;
await tween(.7,t=>{pose(.15,Z,.05,.25,min(.999,t),a0,b0);n.hp=lerp(h0,.12,t);each(0)});A.n(.12,.3,900,300,'bandpass');await tween(.45,t=>{pose(.15,Z,.05,.25+.6*t);each(0)});
/* two short tugs */
for(const e of[0,1]){A.n(.1,.32,1500,400,'bandpass');await tween(.24,t=>{pose(.15-.02*sin(t*PI),Z+.012*sin(t*PI),.05,.85);n.hp=.12+.07*sin(t*PI);each(0)})}
swap();S.peel=.002;S.pf=null;A.t(95,d,.3,'sawtooth',50);let nx=0;const y1=x=>.15-.52*x,z1=x=>Z+.15*sin(min(1,x*1.15)*PI*.5)+.02*x;
await tween(d*.74,t=>{const j=calm?0:.018*sin(t*37)*(1-t*.4),x=clamp(ease(t)*1.0+j*.5);pose(y1(x),z1(x),.05+.016*sin(x*PI),.85);S.peel=max(.012,.8*clamp(ease(clamp((t-.05)/.95))**1.12*.985));n.hr=(calm?0:sin(t*30)*.05)*(1-t);n.hp=.12+.16*sin(t*PI*.8);if(t>=nx){nx=t+R(.05,.1);A.n(.09,.3,R(500,1800),R(150,500),'bandpass')}each(t)},t=>t);
/* it won't let go of his chin */
A.t(150,d*.24,.2,'sawtooth',330);await tween(d*.24,t=>{pose(y1(1)-.05*t,z1(1)+.11*t,.05+.012*t,.85);n.hp=lerp(.215,-.1,t);n.hr=calm?0:.03*sin(tm*41)*t;S.peel=.79+.008*t;each(1)});
A.crack();A.n(.22,.9,2600,300);rumble(180,.7,.4);const a1=n.aR,b1=n.aL;await tween(.55,t=>{S.peel=max(.8,.8+.2*t);n.aR=[.72,.82,.32,0,0,0,.85].map((v,i)=>lerp(a1[i],v,ease(clamp(t*1.3))));n.aL=[.25,.45,.1,0,0,0,.2].map((v,i)=>lerp(b1[i],v,ease(clamp((t-.15)/.85))));n.hr=0;n.hp=lerp(-.1,.05,t);each(1)},t=>t);S.peel=1;n.snp=0}
/* and he lets it drop */
async function skinDrop(n){S.pf={t:tm,g:[...(n.grip||headPos(n))]};n.aR=[...n.aR];n.aR[6]=.05;await wait(.45);A.n(.2,.35,420,120);await wait(.5)}"""+s[j:]
# where he does it
RAW="Object.assign(n,{f:FC.raw,mo:0,gape:0,smile:.5,es:.0175,eem:.7})"
i=s.index("n.aR=[1.55,2.05,-.35];n.aL=[1.5,2.1,-.3];await wait(.9);\n/* off it comes */");j=s.index("n.seam=0;n.open=0;",i)
s=s[:i]+"/* off it comes */\n{const h=headPos(n);void camTo(1.3,{...aim(cam,[h[0],h[1]-.13,h[2]]),fov:innerHeight>innerWidth?44:33})}await skinOff(n,3.1,()=>"+RAW+",t=>{if(t>0){const h=headPos(n),a=aim(cam,[h[0],h[1]-.13,h[2]]);cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.1}});"+s[j:]
i=s.index("n.aR=[1.55,2.05,-.35];n.aL=[1.5,2.1,-.3];await wait(.5);Object.assign(n,{f:FC.raw");j=s.index("n.seam=0;n.rawh=1;",i)
s=s[:i]+"await skinOff(n,2.2,()=>"+RAW+",t=>{n.smile=lerp(.5,1.4,t);n.mo=t;cam.fov=lerp(36,27,t);track(n,.12)()});"+s[j:]
i=s.index("S.peel=.001;dark=1;A.drone(.03,1.2);");j=s.index("n.aL=null;A.t(196,2.6",i)
s=s[:i]+"S.peel=.001;dark=1;A.drone(.03,1.2);await wait(.3);await skinOff(n,3.1,()=>{},t=>{n.lean=.2*(1-t);track(n,.12)()});await wait(.4);await skinDrop(n);S.peel=0;S.pf=null;"+s[j:]
# the curtain
r("await say('','Huh. Must have been my imagination.');","await say('','Nice\\u2026');")
open(p,'w').write(s)
