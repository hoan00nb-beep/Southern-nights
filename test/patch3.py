p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---- smooth round parts
r("mesh(){const b=gl.createBuffer()","""/* lathe with soft shading, for bodies. a0..a1 = the slice of the circle */
soft(pf,n=10,k=[1,1,1],s=1,a0=0,a1=2*PI){const N=pf.map((p,j)=>{const a=pf[max(0,j-1)],b=pf[min(pf.length-1,j+1)],d=[b[0]-a[0],b[1]-a[1]],l=hypot(...d)||1,q=pf[0][1]>pf[pf.length-1][1]?-1:1;return[d[1]/l*q,-d[0]/l*q]});
const V=(i,j)=>{const A=a0+(a1-a0)*i/n,[r,y]=pf[j],[u,v]=N[j],P=xf(bm,[sin(A)*r,y,cos(A)*r]),o=xf(bm,[0,0,0]);this.v.push(...P,...norm(sub(xf(bm,[sin(A)*u,v,cos(A)*u]),o)),i/n*2*s,j/(pf.length-1)*s,...k)};
for(let j=0;j<pf.length-1;j++)for(let i=0;i<n;i++){V(i,j);V(i+1,j);V(i+1,j+1);V(i,j);V(i+1,j+1);V(i,j+1)}}
mesh(){const b=gl.createBuffer()""")
r("skirt:mk(g=>g.lathe(","""tube:mk(g=>g.soft([[.001,.09],[.3,.07],[.46,0],[.5,-.12],[.47,-.5],[.41,-.95],[.3,-1.03],[.001,-1.05]],9,ONE,2)),
chest:mk(g=>g.soft([[.001,-.05],[.15,-.04],[.158,.06],[.165,.2],[.19,.34],[.2,.42],[.185,.49],[.13,.545],[.075,.58],[.001,.59]],14,ONE,3)),
neck:mk(g=>g.soft([[.07,0],[.056,.05],[.05,.12],[.054,.2]],10)),
band:mk(g=>{g.soft([[.074,-.012],[.082,.0],[.074,.052],[.066,.05]],12,[.92,.89,.82]);for(const q of[-1,1])g.quad([q*.004,.04,.076],[q*.05,.035,.066],[q*.052,-.03,.082],[q*.012,-.012,.09],[.92,.89,.82])}),
tailP:mk(g=>g.soft([[.162,.07],[.175,-.05],[.19,-.25],[.205,-.47],[.215,-.72]],9,ONE,2,-.12,PI+.12)),
tailN:mk(g=>g.soft([[.162,.07],[.175,-.05],[.19,-.25],[.205,-.47],[.215,-.72]],9,ONE,2,PI-.12,2*PI+.12)),
skirt:mk(g=>g.lathe(""")
r("pipe:mk(g=>{","""parson:mk(g=>{const B=[[.001,.012],[.15,.012],[.25,.018],[.31,.03],[.318,.022],[.25,.004],[.001,0]];g.soft(B,18,ONE,2);g.soft([[.136,.005],[.134,.07],[.139,.14],[.134,.152],[.001,.146]],14,ONE,2);g.soft([[.139,.012],[.138,.044]],14,[2.1,1.95,1.7])}),
pipe:mk(g=>{""")
r("hat:mk(g=>{","hat:mk(g=>{",1)
s=s.replace("const ONE=[1,1,1],ID=I();","const ID=I();",1).replace("let bm=I();const at=","const ONE=[1,1,1];\nlet bm=I();const at=",1)
# ---- one clean row of human teeth
r("[1,-1,...(g.gape>.35?[2,-2]:[])]","[1,-1]")
r("for(let i=-10;i<=10;i++){const s=row>0?1:-1,in2=abs(row)>1,X=i/10.6*.63","for(let i=-7;i<=7;i++){const s=row>0?1:-1,in2=0,X=i/7.5*.6")
r("w=.0056*(in2?.8:1),l=(mh*.19+.0015)*(g.mo??1)*(1+g.gape*1.3)+(i%3?0:.004*g.gape)","w=.0083-abs(i)*.0003,l=(mh*.19+.0015)*(g.mo??1)*(1+g.gape*.35)+(abs(i)===3?.0035*g.gape:0)")
r("tip=w*(1-.75*g.gape),sh=.8+.2*((i*7+30)%5)/5","tip=w*(abs(i)===3?.55:.84),sh=.86+.14*((i*7+30)%5)/5")
# ---- the face: same white, human bones
r("const TX={};\nfunction tex(","const TX={};\nfunction tex(");r("gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,m)}","gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,m);return c}")
r("tex(name,512,256,(x,w,h)=>{fill(x,o.skin,w,h);","o.cv=tex(name,512,256,(x,w,h)=>{fill(x,o.skin,w,h);")
r("nose:.32,gaunt:.75,taper:.5,chin:.8,skin:'#e6e2da',hairc:'#120e10',longh:1,mouth:1,sock:25,sd:.97,old:0,","nose:.95,gaunt:.6,taper:.62,chin:.55,skin:'#e4dfd5',hairc:'#241c18',brow:.35,mouth:1,sock:18,sd:.86,old:0,")
r("rfHead=face({rx:.108,ry:.2,","rfHead=face({rx:.108,ry:.176,")
r("x.fillRect(a,0,b,o.longh?226:158)","x.fillRect(a,0,b,o.longh?226:o.mouth?146:158)")
r("o.longh?230:165;","o.longh?230:o.mouth?148:165;")
r("ln(pt.map(p=>[clamp(p[0],-.7,.7),clamp(p[1],-.69,.69)]),'rgba(50,30,34,.35)',1)}}","ln(pt.map(p=>[clamp(p[0],-.7,.7),clamp(p[1],-.69,.69)]),'rgba(50,30,34,.18)',1)}\nfor(const s of[-1,1]){ln([[s*.2,.2],[s*.36,.27],[s*.53,.19]],'rgba(40,20,22,.75)',2.2);ln([[s*.24,.1],[s*.37,.07],[s*.5,.11]],'rgba(60,30,34,.45)',1.6);soft(s*.09,-.14,5,'rgba(50,20,20,.55)',.7);soft(s*.3,-.28,16,'rgba(70,45,50,.28)',1.6);soft(s*.6,.02,20,'rgba(255,252,240,.4)',.6)}soft(0,-.66,16,'rgba(80,50,55,.25)',.4)}")
r("h:1.42,w:1.16,hs:1.14,","h:1.42,w:1.02,hs:1.14,nk:.05,round:1,ribbon:1,")
r("hat:'pipe',collar:1,hatc:[.13,.105,.115],long:1,","hat:'parson',hatc:[.2,.165,.14],");r("es:.0105,eem:.8,","es:.0145,eem:.55,iris:[.5,.56,.58],")
# ---- joints that ease from pose to pose, and a real gait
cut("const bodyM=p=>","const headPos=","""const GA=.42,gait=(p,v,dt)=>{const o=floor(p.ph/PI);p.ph+=v*dt*PI/(2*.83*p.h*sin(GA));return floor(p.ph/PI)!==o};
/* the judge's hands while he talks: slow, one after another [shoulder, elbow, out] */
const GEST=[[.5,1.55,.28],[.95,2.05,-.12],[.42,2.15,-.6],[1.2,.75,.12],[.7,1.75,-.42],[.3,.9,.2],[1.05,1.35,.38]],TILT=[-.3,.12,.34,-.1,.26,-.22,0];
function animate(p,dt){const sit=p.pose==='sit'?1:0,n=!p.J,J=p.J||(p.J={k:sit,w:0,R:[0,0,0],L:[0,0,0],sR:1,sL:1,tl:0,gi:0,gt:0,ti:0,tt:0,tk:0}),f=q=>n?1:1-exp(-dt*q),me=p===rider,tk=me&&!p.still&&!(p.gape>0)&&(dl?dl.who===p.name:0);
J.k+=(sit-J.k)*f(p.sr||4.5);J.w+=((p.walk||0)-J.w)*f(6);J.tk+=((tk?1:0)-J.tk)*f(1.6);
if(tk){J.gt-=dt;if(J.gt<=0){J.gi=(J.gi+1+floor(random()*(GEST.length-1)))%GEST.length;J.gt=R(1.5,2.8)}}
if(me){J.tt-=dt;if(J.tt<=0){J.ti=(J.ti+1+floor(random()*(TILT.length-1)))%TILT.length;J.tt=R(2.4,4.5)}const g=p.still||p.gape>0?0:tk?1:p.walk?.25:.45;J.tv=(J.tv||0)+((TILT[J.ti]*g-J.tl)*1.6-(J.tv||0)*2.6)*dt;J.tl+=J.tv*dt}
for(const s of['R','L']){let t=p['a'+s],free=0;if(!t){t=sit?[.75,1.05,.08]:[.06,.18,.09];free=sit?0:1}let q=me?5:9;if(tk&&(s==='L'||(!p.hold&&!sit))){const g=GEST[(J.gi+(s==='R'?3:0))%GEST.length],m=s==='L'?1:.55;t=t.map((v,i)=>lerp(v,g[i],m));free=0;q=2}else if(me&&J.tk>.05)q=2.2;J[s]=J[s].map((v,i)=>v+(t[i]-v)*f(q));J['s'+s]+=(free-J['s'+s])*f(5)}}
const bodyM=p=>{if(!p.J)animate(p,0);const s=p.h,J=p.J,w=J.w,sn=sin(p.ph),me=p===rider,br=sin(tm*1.15+p.h*9)*.006,r=mul(T(p.x,p.y,p.z),RY(p.yaw),RX(p.tip||0),Sc(s)),hip=lerp(.86,.5,J.k)-.83*(1-cos(GA*w*sn)),t=mul(r,T(sn*.012*w,hip,0),RY(-sn*.09*w),RX(p.lean+br+.035*w),RZ(-sn*.022*w)),tl=J.tl*(1-(p.gape||0));return{r,hip,t,hd:mul(t,T(0,.6+(p.nk||0),-.01),RY(p.hy+sn*.07*w),RX(p.hp-br-.03*w),RZ(p.hr+tl),Sc(p.hs),T(0,p.f.ry*.94,.02))}};
""")
cut("function person(p){","if(p===rider&&(p.gape!==p._g","""function person(p){if(p.hide)return;const{r,hip,t,hd}=bodyM(p),w=p.w,J=p.J,k0=J.k,sit=k0>.5,sk=p.sk||(p.sk=hex(p.f.skin));
for(const s of[-1,1]){const q=p.ph+(s>0?PI:0),wa=sin(q)*GA*J.w,a=lerp(wa,1.42,k0),k=lerp(-J.w*(.06+.85*((1+cos(q))/2)**2.4),-1.42,k0),A=mul(r,T(s*.085*w,hip,0),RX(-a)),K=mul(A,T(0,-.41,0),RX(-k));
draw(MS.tube,'cloth',mul(A,Sc(.145*w,.41,.155)),p.pants);draw(MS.tube,'cloth',mul(K,Sc(.115*w,.41,.125)),p.pants);const ft=mul(K,T(0,-.4,0),RX((a+k)*.7*(1-k0)));draw(MS.ball,'white',mul(ft,T(0,-.015,.055),Sc(.052,.045,.125)),[.1,.07,.06]);draw(MS.cube,'white',mul(ft,T(0,-.06,.045),Sc(.09,.02,.23)),[.06,.045,.04]);
if(p.skirt)draw(s>0?MS.tailP:MS.tailN,'cloth',mul(r,T(0,hip,0),RX(-lerp(wa*.62+.02*J.w,1.22,k0)),RZ(s*(.02+.02*J.w)),Sc(w,lerp(1,.62,k0),.72)),p.coat);
const[u0,e0,o]=s>0?J.L:J.R,sw=(s>0?J.sL:J.sR)*J.w,u=u0-sin(q)*.36*sw,e=e0+(.14-.1*sin(q))*sw,B=mul(t,T(s*(p.round?.192:.215)*w,p.round?.475:.5,0),RZ(s*o),RX(-u)),E=mul(B,T(0,-.3,0),RX(-e)),H=mul(E,T(0,-.28,0),RX(-.08),RZ(-s*.06));
draw(MS.tube,'cloth',mul(B,Sc(.112,.31,.12)),p.coat);draw(MS.tube,'cloth',mul(E,Sc(.09,.28,.095)),p.coat);
if(p.fingers)draw(MS.tube,'cloth',mul(E,T(0,-.245,0),Sc(.082,.045,.086)),[.78,.75,.68]);draw(MS.tube,'white',mul(H,Sc(.042,.085,.07)),sk);if(p.wrap&&s>0)draw(MS.limb,'cloth',mul(H,T(0,.03,0),Sc(.078,.12,.1)),[.95,.92,.85]);
if(p.fingers){const gr=s<0&&p.hold?1:0;for(let i=0;i<4;i++){const c=gr?.95:.16+i*.05+(calm?0:sin(tm*1.15+i*.75+s)*.16)*(.35+J.tk),F1=mul(H,T(0,-.085,-.027+i*.018),RZ(s*c*.6),RX(.12-i*.075)),L=[.052,.058,.055,.044][i];draw(MS.tube,'white',mul(F1,Sc(.0145,L,.0145)),sk);draw(MS.tube,'white',mul(F1,T(0,-L,0),RZ(s*c*.9),Sc(.0125,L*.95,.0125)),sk)}draw(MS.tube,'white',mul(H,T(0,-.035,.03),RX(-.75),Sc(.016,.062,.016)),sk)}
if(s<0){p.hand=xf(H,[0,-.2,0]);p.grip=xf(H,[.035,-.11,0]);if(p.hold==='lantern'){const L=mul(T(...xf(H,[0,-.1,0])),RY(p.yaw),RZ(calm?0:sin(tm*2.2)*.05+sin(p.ph)*.12*J.w),RX(calm?0:cos(p.ph)*.1*J.w),Sc(1.15));draw(MS.lan,'white',L);draw(MS.flame,'white',L,[1,.86,.5],1)}if(p.hold==='snip')for(const q of[-.12,.12])draw(MS.limb,'white',mul(H,T(0,-.06,0),RZ(q*(calm?1:1+sin(tm*9))),Sc(.012,.2,.02)),[.8,.8,.78]);if(p.hold==='gun')draw(MS.gun,'white',mul(H,T(0,-.06,0),RX(PI/2),Sc(1.3)))}}
if(p.round){draw(MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);for(const q of[-1,1])draw(MS.cube,'cloth',mul(t,T(q*.034,.2,.104),RZ(q*.12),RX(-.07),Sc(.035,.31,.02)),p.coat.map(v=>v*1.7));draw(MS.cube,'cloth',mul(t,T(0,.1,.096),RX(-.05),Sc(.055,.4,.02)),p.shirt)}
else{draw(MS.torso,'cloth',mul(t,Sc(w,1,1.1)),p.coat);draw(MS.cube,'cloth',mul(t,T(0,.06,.105),RX(-.02),Sc(.1*w,.46,.02)),p.shirt)}
if(p.ribbon){draw(MS.band,'white',mul(t,T(0,.548,-.004)));draw(MS.cube,'cloth',mul(t,T(0,.542,.083),Sc(.026,.026,.02)),[.09,.075,.08]);for(const q of[-1,1])draw(MS.tube,'cloth',mul(t,T(q*.008,.555,.088),RZ(q*(.13+(calm?0:sin(tm*1.4+q)*.02))),RX(-.06),Sc(.017,.2,.008)),[.09,.075,.08])}
if(!(p.gape>.3)){if(p.round)draw(MS.neck,'white',mul(t,T(0,.545,-.012),Sc(1,1.02,1)),sk);else draw(MS.tube,'white',mul(t,T(0,.69,-.02),Sc(.1,.16,.1)),sk)}
""")
r("for(const e of p.f.eyes){const E=","for(const q of[-1,1])draw(MS.ball,'white',mul(hd,T(q*p.f.rx*1.0,.012,-.008),RZ(-q*.12),Sc(.011,.031,.019)),sk.map(v=>v*.92));\nfor(const e of p.f.eyes){const E=")
r("[.92,.87,.72],p.eem||.25);","p.eb?[.92-.3*p.eb,.87*(1-p.eb*.93),.72*(1-p.eb*.93)]:[.92,.87,.72],p.eem||.25);if(p.round)draw(MS.ball,'white',mul(hd,T(e[0],e[1]+es*.62,e[2]-es*.12),Sc(es*1.3,es*.72,es*1.12)),sk.map(v=>v*.62));")
r("draw(MS.ball,'white',mul(T(...E.map((v,i)=>v+g[i]*es*k*.72)),Sc(es*k*.45)),[.02,.01,.01],1)}","if(p.iris)draw(MS.ball,'white',mul(T(...E.map((v,i)=>v+g[i]*es*k*.5)),Sc(es*k*.58)),p.iris.map(v=>v*(1-(p.eb||0)*.8)),.35);draw(MS.ball,'white',mul(T(...E.map((v,i)=>v+g[i]*es*k*.78)),Sc(es*k*(p.iris?.33:.45))),[.02,.01,.01],1)}")
# ---- smooth walking along rounded corners
cut("async function walkP(","const track=","""function curve(P){const o=[P[0]];for(let i=1;i<P.length-1;i++){const a=P[i-1],b=P[i],c=P[i+1],la=hypot(b[0]-a[0],b[1]-a[1]),lc=hypot(c[0]-b[0],c[1]-b[1]),da=min(.65,la*.45)/(la||1),dc=min(.65,lc*.45)/(lc||1),p=[lerp(b[0],a[0],da),lerp(b[1],a[1],da)],q=[lerp(b[0],c[0],dc),lerp(b[1],c[1],dc)];for(let k=0;k<=10;k++){const t=k/10;o.push([0,1].map(j=>(1-t)**2*p[j]+2*t*(1-t)*b[j]+t*t*q[j]))}}o.push(P[P.length-1]);return o}
async function walkP(p,pts,sp=1.4,follow){const P=curve([[p.x,p.z],...pts]),D=[0];for(let i=1;i<P.length;i++)D.push(D[i-1]+hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const L=D[D.length-1],rp=min(.45,L/sp*.45),TT=L/sp+rp;let i=1;
await tween(TT,u=>{const t=u*TT,v=min(1,t/rp,(TT-t)/rp),d=sp*(t<rp?t*t/2/rp:t>TT-rp?TT-rp-(TT-t)**2/2/rp:t-rp/2);while(i<D.length-1&&D[i]<d)i++;const a=P[i-1],b=P[i],q=clamp((d-D[i-1])/((D[i]-D[i-1])||1));p.x=lerp(a[0],b[0],q);p.z=lerp(a[1],b[1],q);p.walk=clamp(v);p.yaw+=angd(p.yaw,atan2(b[0]-a[0],b[1]-a[1]))*(1-exp(-dtNow*7));if(gait(p,sp*clamp(v),dtNow))A.step(p===rider?.3:.12);if(follow)follow()},t=>t);p.walk=0}
""")
r("rider.walk=1;const o=floor(rider.ph/PI);rider.ph+=sp*dt*2.4;if(floor(rider.ph/PI)!==o)A.step(","rider.walk=1;if(gait(rider,sp,dt))A.step(")
r("for(const p of[...Object.values(PE),osc,you])if(p)","for(const p of[rider,...(scn==='sal'?Object.values(PE):[osc,you])])p.hide?p.J=null:animate(p,dt);\nfor(const p of[...Object.values(PE),osc,you])if(p)")
# sitting down at the bar and hard cuts
r("const y0=rider.yaw;Object.assign(rider,{x:0,z:-3.42,pose:'sit',yaw:PI,y:-.02,aR:[.85,1,.1],aL:[.85,1,.1]});","{const x0=rider.x,z0=rider.z,y0=rider.yaw,dy=angd(y0,PI);Object.assign(rider,{pose:'sit',aR:[.85,1,.1],aL:[.85,1,.1]});await tween(.9,t=>{rider.x=lerp(x0,0,t);rider.z=lerp(z0,-3.42,t);rider.yaw=y0+dy*t;rider.y=-.02*t;track(rider,.1)()})}")
s=s.replace("Object.assign(rider,{x:2.1,y:-.1,","Object.assign(rider,{J:null,x:2.1,y:-.1,")
r("Object.assign(rider,{x:0,z:6.3,yaw:PI,walk:0,","Object.assign(rider,{J:null,x:0,z:6.3,yaw:PI,walk:0,")
r("Object.assign(rider,{x:.4,y:0,z:38,","bleed(0);Object.assign(rider,{J:null,eb:0,still:0,sr:0,x:.4,y:0,z:38,")
r("Object.assign(rider,{x:cam.x-sin(y)*1.0","Object.assign(rider,{J:null,x:cam.x-sin(y)*1.0")
r("Object.assign(rider,{hide:0,x:-.72,z:2.3,","Object.assign(rider,{J:null,hide:0,x:-.72,z:2.3,")
r("Object.assign(m,{x,z,yaw,pose,y:0,","Object.assign(m,{J:null,x,z,yaw,pose,y:0,")
r("Object.assign(you,{x:0,z:-2.28,","Object.assign(you,{J:null,x:0,z:-2.28,");r("Object.assign(osc,{x:.42,z:-1.6,","Object.assign(osc,{J:null,x:.42,z:-1.6,")
r("Object.assign(PE.cor,{x:-7.05,","Object.assign(PE.cor,{J:null,x:-7.05,")
# ---- no more stairs to nowhere
r("/* piano nobody is playing, stairs to nothing */","/* piano nobody is playing */")
r("for(let i=0;i<9;i++)w.box(-7.4,0,3.4-i*.32,1.2,.22+i*.22,.32,[.32,.19,.13]);col(-8,-6.8,.6,3.6);\n","")
# ---- the drink
r("if(c===0){A.n(.7,.2,1800,900,'bandpass');await say(rider.name,'Much obliged.');cam.sy=-.1;Object.assign(rider,{aR:[1.6,.2,.3],aL:[1.6,.2,.3]});swallow('pour',{hold:.5,open:.28,gulp:.3,fast:1,lean0:0,lean:.6,fov:48})}","if(c===0){await say(rider.name,'Much obliged.');lastCall()}")
r("async function talkRider(){","""/* blood runs from his eyes, painted onto his own skin. k: 0 clean, 1 all the way down */
const BL=[-1,1].flatMap(s=>[0,1,2].map(i=>({s,x:.27+i*.09,w:[3.5,6,3][i],l:[.62,1,.5][i],d:[.2,0,.35][i]})));
function bleed(k){const f=rfHead;if(!k&&!f.bl)return;f.bl=k;const c=f.wk||(f.wk=Object.assign(document.createElement('canvas'),{width:512,height:256})),x=c.getContext('2d');x.drawImage(f.cv,0,0);if(k)for(const b of BL){const q=clamp((k-b.d)/(1-b.d))*b.l;if(q<=0)continue;const X=256+b.s*(b.x*88),y0=112;x.strokeStyle='#5c0705';x.lineCap='round';x.lineWidth=b.w;x.beginPath();x.moveTo(X,y0);for(let i=1;i<=12;i++)x.lineTo(X+sin(i*.9+b.x*20)*2.2+b.s*i*.5*q,y0+i/12*q*112);x.stroke();x.fillStyle='#7a0b07';x.beginPath();x.arc(X+sin(12*.9+b.x*20)*2.2+b.s*6*q,y0+q*112,b.w*.75,0,7);x.fill();x.strokeStyle='rgba(190,40,26,.55)';x.lineWidth=1;x.beginPath();x.moveTo(X-1,y0);x.lineTo(X-1+b.s*5*q,y0+q*96);x.stroke()}
gl.bindTexture(gl.TEXTURE_2D,TX[f.t]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c)}
/* two-bone reach: joint angles that put his right hand on a point */
function reach(p,q){const t=bodyM(p).t,h=p.h,S0=xf(t,[-.192*p.w,.475,0]),d=sub(q,S0),ax=i=>[t[i*4]/h,t[i*4+1]/h,t[i*4+2]/h],l=[0,1,2].map(i=>{const a=ax(i);return(a[0]*d[0]+a[1]*d[1]+a[2]*d[2])/h}),th=clamp(atan2(l[0],-l[1]),-1.1,1.1),r=hypot(l[0],l[1])*(l[1]<0?1:-1),D=clamp(hypot(r,l[2]),.12,.665),a=.3,b=.375,e=PI-acos(clamp((a*a+b*b-D*D)/(2*a*b),-1,1));return[atan2(l[2],r)-atan2(b*sin(e),a+b*cos(e)),e,-th]}
let GL=null;const glassM=mk(g=>{g.soft([[.026,0],[.026,.012],[.028,.014],[.034,.075],[.031,.075],[.025,.02],[.001,.018]],10,[.78,.86,.84])}),drinkM=mk(g=>g.soft([[.001,1],[.031,1],[.025,0]],10,[.75,.36,.08]));
/* he stands, the glass sets itself down, fills, he drinks, and then he looks at you */
async function lastCall(){const p=rider,at=[p.x+.12,1.14,-4.5];cam.sy=0;p.still=1;p.sr=1.15;p.smile=.1;
Object.assign(p,{pose:'stand',aR:[.12,.2,.08],aL:[.12,.2,.08]});A.t(70,2.2,.12,'sawtooth',52);const z0=p.z;tween(2.6,t=>{p.z=lerp(z0,-3.62,t);p.y=-.02*(1-t);p.hp=lerp(.12,.42,t)});await tween(2.9,()=>{track(p,.09)();cam.fov=lerp(cam.fov,50,.03)});await wait(.5);
await camTo(1.1,{...aim(cam,[at[0],at[1]+.1,at[2]]),fov:34});await wait(.35);
GL={p:[p.x+.5,1.5,-5.2],f:0,s:0};const g0=[...GL.p];await tween(1.15,t=>{GL.p=g0.map((v,i)=>lerp(v,at[i],i===1?t*t:t));if(i2(t))0},ease);A.n(.05,.5,2400,500);A.t(1450,.16,.12,'sine',1300);await wait(.55);
A.n(1.7,.16,1500,2600,'bandpass');GL.s=1;await tween(1.6,t=>GL.f=t,t=>t);GL.s=0;await wait(.6);
p.hp=.42;await camTo(.8,{fov:46,...aim(cam,[p.x,1.62,-4.05])});for(let k=0;k<1;k++){const q=[at[0]+.0,at[1]+.05,at[2]+.02],a0=[...p.aR];p.lean=0;await tween(1.3,t=>{p.lean=.17*t;const a=reach(p,q);p.aR=a0.map((v,i)=>lerp(v,a[i],t))});await wait(.35)}
A.t(1300,.08,.08,'sine');GL.h=1;const a1=[...p.aR];await tween(1.25,t=>{p.lean=.17*(1-t);p.aR=a1.map((v,i)=>lerp(v,[1.32,1.98,-.34][i],t));p.hp=lerp(.42,.1,t);track(p,.1)()});
await tween(.45,t=>{p.hp=lerp(.1,-.42,t);GL.f=1-t;GL.tip=t;track(p,.14)()});A.n(.12,.3,500,160);A.t(120,.2,.3,'sine',60);await wait(.55);
await tween(.9,t=>{p.hp=lerp(-.42,.3,t);GL.tip=1-t;p.aR=[1.32,1.98,-.34].map((v,i)=>lerp(v,[.35,.7,.1][i],t));track(p,.14)()});GL=null;A.t(1500,.2,.12,'sine',1250);A.n(.05,.35,3000,900);
const h=headPos(p);await camTo(1.3,{...aim(cam,h),fov:33});A.drone(0,.3);await wait(1.5);
/* the tilt */
A.drone(.35,3);A.t(1180,3,.03,'sine',1240);await tween(3,t=>{p.hr=.5*t;p.smile=lerp(.1,.5,t);track(p,.2)()});await wait(.5);
/* the jaw, slowly, too far */
let ck=.0;await tween(4.4,t=>{p.mo=clamp(t*4);p.gape=1.45*t;p.smile=lerp(.5,1.05,t);p.hs=1.14*(1+.2*t);p.eb=clamp(t*1.6-.5);if(floor(t*24)!==ck){ck=floor(t*24);bleed(clamp(t*1.5-.35));if(ck%3===0)A.n(.03,.35,R(900,2600),300,'bandpass')}cam.fov=lerp(33,42,t);track(p,.2)()},t=>t);
A.wail();const f0=cam.fov;await tween(2.7,t=>{shake=calm?0:.008+.02*t;p.gape=1.45+(calm?0:sin(tm*34)*.05);p.hr=.5+(calm?0:sin(tm*27)*.03);bleed(1);p.eb=1;cam.fov=lerp(f0,24,t*t);if(!calm)dark=.85+.3*((floor(tm*9)%3)/2);track(p,.25)()},t=>t);
shake=0;$('#fade').style.opacity=1;A.drone(0,.05);await wait(1.7);over('pour')}
async function talkRider(){""")
s=s.replace("if(i2(t))0","")
r("crack(){","wail(){this.scream();for(const[f,g]of[[410,980],[437,890],[655,1320],[205,610]]){this.t(f,2.7,.14,'sawtooth',g);this.t(g,1.6,.09,'square',f*1.7,1.1)}this.n(2.7,.4,500,4200,'bandpass')},\ncrack(){")
r("pour:['Swallowed','He was never thirsty.']","pour:['Gone','He was never thirsty.']")
r("const k in PE){const p=PE[k];person(p);","const k in PE){const p=PE[k];person(p);",1)
r("[1,.8,.3],.5)}person(rider)}","[1,.8,.3],.5)}person(rider);if(GL){const g=GL.h?mul(T(...rider.grip),RX(-(GL.tip||0)*1.5),T(0,-.03,0)):T(...GL.p),m=mul(g,Sc(1.35));draw(glassM,'white',m,ONE,.25);if(GL.f>.02)draw(drinkM,'white',mul(m,T(0,.019,0),Sc(1,.045*GL.f,1)),ONE,.45);if(GL.s)draw(MS.cube,'white',mul(m,T(0,.02,0),Sc(.006,.5,.006)),[.8,.42,.12],.6)}}")
r("function start(){run++;","function start(){GL=null;run++;")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
