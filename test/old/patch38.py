import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ---- the judge's name
s=s.replace("The Circuit Rider","The judge")
# ---- bigger words
r("bottom:9vh;text-align:center;font-size:20px;font-style:italic;text-shadow:0 2px 0 #000,0 0 8px #000;","bottom:max(5vh,30px);max-width:760px;margin:auto;text-align:center;font-size:clamp(27px,3.6vh,36px);line-height:1.18;text-wrap:balance;text-shadow:0 2px 0 #000,0 0 6px #000,0 0 14px #000,0 0 22px #000;")
r("#act{position:absolute;left:50%;bottom:max(17vh,96px);transform:translateX(-50%);font-size:19px;","#act{position:absolute;left:50%;bottom:max(24vh,172px);transform:translateX(-50%);font-size:23px;min-height:54px;")
r("#dlg p{margin:0;min-height:3.9em;font-size:20px}","#dlg p{margin:0;min-height:3.6em;font-size:23px;line-height:1.3}")
r("#dlg h2{margin:0 0 2px;font-size:17px;","#dlg h2{margin:0 0 2px;font-size:20px;")
r("@media(max-height:440px){","@media(max-height:440px){#cap{font-size:25px;bottom:14px}#act{bottom:88px;font-size:20px;min-height:46px}")
# ---- teeth belong to the judge
i=s.index("if(o.mouth&&(g.mo??1)>.12)for(const row of[1,-1])");j=s.index("m=m||{b:gl.createBuffer()",i)
old=s[i:j]
s=s[:i]+"const lipP=(X,k)=>{const yc=-.5+g.smile*.72*X*X,mh=.115*sqrt(1-(X/.66)**2),ny=yc+k*mh*.98;return skull(o,g,X,ny,sqrt(max(0,1-X*X-ny*ny)))};\n"+old.replace("if(o.mouth&&(g.mo??1)>.12)","if(o.teeth==='row'&&(g.mo??1)>.12)")+"""/* the little man: what's left of a set of teeth */
if(o.teeth==='snag'&&(g.mo??1)>.12)for(const[X,k,l,w,tl,c]of[[-.34,1,.6,.0085,.35,.8],[-.03,1,.95,.0105,-.12,1],[.21,1,.4,.008,.3,.6],[.38,-1,.55,.0085,-.3,.75],[-.16,-1,.38,.009,.2,.55]]){const p=lipP(X,k),q=.02*l*(g.mo??1),b=v.length/11;for(const[x,y]of[[-w,.004],[w,.004],[w*.7+tl*.008,-q],[-w*.75+tl*.008,-q*.86]])v.push(p[0]+x,p[1]+k*y,p[2]-.005,0,0,1,.01,.01,.72*c,.56*c,.27*c);ix.push(b,b+1,b+2,b,b+2,b+3)}
/* the visage: no teeth at all. Strings, where the lips never finished coming apart */
if(o.teeth==='string'&&(g.mo??1)>.12)for(let i=-6;i<=6;i++){const X=i*.082,a=lipP(X,1),c=lipP(X+((i*7)%3-1)*.05,-1),w=.0022+((i*5+30)%3)*.0011,b=v.length/11,M=[(a[0]+c[0])/2+((i*3)%4)*.0015,(a[1]+c[1])/2,(a[2]+c[2])/2+.002];for(const[q,z]of[[a,w*1.9],[M,w*.7],[c,w*1.9]])for(const e of[-1,1])v.push(q[0]+e*z,q[1],q[2]-.002,0,0,1,.01,.01,.5,.09,.07);ix.push(b,b+1,b+3,b,b+3,b+2,b+2,b+3,b+5,b+2,b+5,b+4)}
"""+s[j:]
r("brow:1.15,mouth:1,faint:.62","brow:1.15,mouth:1,teeth:'row',faint:.62")
r("drk:F('#a08c6e','#3d372f',{mouth:1,","drk:F('#a08c6e','#3d372f',{mouth:1,teeth:'snag',")
r("hairc:'',bald:1,mouth:1,sock:25","hairc:'',bald:1,mouth:1,teeth:'string',sock:25")
# a smirk that only uses one side
r("if(!o.mouth){const c=o.frown||0;soft(0,-.52,26,.2,.4);scr([[-.24,-.45-c*.06],[0,-.46],[.24,-.45-c*.06]],5,.62,.011,1.5);","if(!o.mouth){const c=o.frown||0;soft(0,-.52,26,.2,.4);if(o.smirk){scr([[-.2,-.475],[.02,-.475],[.2,-.425],[.31,-.345]],7,.7,.009,1.6);scr([[.3,-.27],[.39,-.36],[.37,-.46]],4,.5,.012,1.4)}else scr([[-.24,-.45-c*.06],[0,-.46],[.24,-.45-c*.06]],5,.62,.011,1.5);")
# ---- hands
i=s.index("/* the judge's hands while he talks");j=s.index("const bodyM=p=>",i)
s=s[:i]+r'''/* ---------- hands. One mesh for every stage between open and shut. The little finger goes first and the rest follow ---------- */
const HM={};
function handM(sd,big,c,pt){const k=sd+'|'+big+'|'+c+'|'+pt;return HM[k]||(HM[k]=mk(g=>{const C=c/10,P=pt/4,R0=big?.0074:.0089,LL=big?.118:.087;
at(Sc(.0165,1,big?.034:.0365),()=>g.soft([[.001,.006],[.62,.002],[.95,-.022],[1.08,-.062],[.9,-.088],[.001,-.094]],8));
[.8,.97,1.03,.94].forEach((m,i)=>{let q=clamp(C*1.32-.105*i);if(i===3)q*=1-P;q=max(.05,q);const L=LL*m,r=R0*(i?1:.88);
at(mul(T(0,-.084,-.0275+i*.0185),RX((1.5-i)*.085*(1-q)),RZ(-sd*q*1.42)),()=>{g.soft([[.001,.005],[r,0],[r*.95,-L*.44],[.001,-L*.47]],6);at(mul(T(0,-L*.44,0),RZ(-sd*q*1.72)),()=>{g.soft([[r*.6,.003],[r*.95,0],[r*.86,-L*.31],[.001,-L*.335]],6);at(mul(T(0,-L*.31,0),RZ(-sd*q*1.05)),()=>g.soft([[r*.5,.002],[r*.85,0],[r*.66,-L*.23],[.001,-L*.265]],6))})})});
const t=clamp(C*1.25-.12);at(mul(T(-sd*.004,-.026,.026),RZ(-sd*(.2+t*.95)),RX(-(.78-t*.62))),()=>{g.soft([[.001,.006],[R0*1.15,0],[R0*1.08,-LL*.42],[.001,-LL*.46]],6);at(mul(T(0,-LL*.42,0),RZ(-sd*t*.8),RX(t*.55)),()=>g.soft([[R0*.6,.002],[R0*1.02,0],[R0*.72,-LL*.32],[.001,-LL*.36]],6))})}))}
/* an arm is [shoulder, elbow, out, forearm swung out(+) or across(-), wrist bend, palm up(+) or down(-), fist 0-1, first finger out 0-1] */
const REST=[0,0,0,0,.06,0,.34,0],arm8=a=>a.length>7?a:REST.map((v,i)=>a[i]??v);
const PO={hang:[.05,.24,.1,-.05,.08,0,.36,0],lap:[.75,1.05,.08,-.12,.1,-.9,.3,0],
offer:[.52,1.3,.2,.22,-.15,1.25,.1,0],chop:[.72,1.45,.05,-.1,0,.1,.04,0],point:[1.0,.8,.02,-.12,0,-.4,1,1],fist:[.42,1.85,.12,-.1,.05,.1,1,0],chest:[.5,2.0,.1,-.95,.35,0,.16,0],flick:[.75,1.35,.42,.45,-.45,-.5,.05,0],pinch:[.62,1.75,.05,-.25,.2,.2,.72,.4],wide:[.4,1.05,.62,.38,-.25,1.0,.02,0],low:[.22,.95,.1,-.05,.05,.3,.45,0],shrug:[.2,1.75,.42,.6,-.35,1.3,.08,0],count:[.6,2.05,.08,0,.05,.7,.85,1],
hip:[-.42,1.7,.7,-.95,.5,-.3,.75,0],clasp:[.42,1.1,-.02,-.72,.35,0,.6,0],crossA:[.5,1.62,.12,-1.15,.2,-.2,.55,0],crossB:[.62,1.72,.12,-1.1,.25,-.2,.35,0],chin:[.62,2.3,.02,-.42,.35,.5,.86,.35],nape:[1.25,2.3,.62,-.4,.3,0,.4,0],brim:[1.45,1.85,.2,-.45,.35,0,.75,.2],tie:[.72,2.15,.02,-.72,.4,0,.8,.1],belt:[-.08,1.3,.42,-.72,.3,-.3,.9,0],vest:[.1,1.95,.42,-.85,.35,0,.85,0],
sip:[1.0,1.7,.06,-.35,.1,.1,.72,0],hold:[.75,1.05,.02,-.2,.1,.1,.72,0],drum:t=>[.75,1.05,.08,-.1,.1,-1.35,.3+.22*sin(t*7),.4+.4*sin(t*9)],swirl:t=>[.92+.05*sin(t*3.2),1.1+.05*cos(t*3.2),.06+.05*cos(t*3.2),-.2,.15*sin(t*3.2),.1,.74,0],knead:t=>[.42,1.1,-.02,-.72+.05*sin(t*2.6),.35+.25*sin(t*2.6),0,.62+.24*sin(t*2.6),0],knead2:t=>[.45,1.14,-.02,-.72-.05*sin(t*2.6),.35-.2*sin(t*2.6),0,.62-.24*sin(t*2.6),0],work:t=>[.3,1.0,.1,-.1,.05,.2,.55+.45*sin(t*1.7),0]};
/* how each of them carries themselves. s/t: standing and sitting. i: what they do with nobody talking. g: what they talk with. sp: how quick they are */
const HAB={'Dolores Vane':{t:['lap','lap'],i:[['chin','lap'],['drum','lap'],['lap','flick']],g:['offer','pinch','flick','chest','count'],sp:1,am:1},
'Tully Crane':{t:['lap','lap'],i:[['tie','lap'],['vest','vest'],['drum','lap'],['lap','brim']],g:['chest','wide','offer','shrug','count'],sp:1.25,am:1.25},
'Man in the corner':{t:['crossA','crossB'],s:['crossA','crossB'],i:[['nape','crossB'],['chin','crossB']],g:['pinch','low','point'],sp:.9,am:.7},
'Abel Finch':{s:['hang','belt'],t:['lap','lap'],i:[['brim','belt'],['nape','hang'],['hang','hang']],g:['shrug','offer','low','chest'],sp:1,am:.9},
'Mrs. Pell':{s:['clasp','clasp'],t:['clasp','clasp'],i:[['knead','knead2'],['tie','clasp']],g:['point','count','pinch','clasp'],sp:.95,am:.7},
Cobb:{s:['work','hip'],t:['lap','work'],i:[['fist','hip'],['nape','hang'],['work','work']],g:['fist','chop','point','flick'],sp:1.15,am:1.35},
'Deputy Hale':{s:['belt','belt'],t:['lap','lap'],i:[['belt','brim'],['crossA','crossB'],['hip','belt']],g:['point','chop','low','flick'],sp:.95,am:.95},
Nobody:{s:['hang','hang'],t:['lap','lap'],i:[['nape','hang'],['hang','hang']],g:['low','offer','pinch'],sp:.55,am:.45},
'Oscar Laboux':{s:['knead','knead2'],t:['lap','lap'],i:[['tie','hang'],['nape','hang'],['knead','knead2']],g:['offer','shrug','chest','wide','pinch'],sp:1.3,am:1.2},
Receptionist:{s:['clasp','clasp'],i:[['tie','clasp'],['clasp','hip']],g:['offer','pinch','low'],sp:.9,am:.6},
'Doctor Abrams':{s:['clasp','clasp'],i:[['vest','clasp'],['tie','hang'],['knead','knead2']],g:['offer','chest','wide','pinch','count'],sp:1,am:1},
'Mr. Sly':{t:['swirl','lap'],i:[['sip','lap'],['swirl','drum'],['swirl','chin']],g:['flick','offer','point','low'],sp:.7,am:.8},
'Little man':{t:['lap','lap'],s:['hang','hang'],i:[['drum','lap'],['fist','lap']],g:['count','wide','point','fist'],sp:1.5,am:1.4},'Man in the cabin':{t:['lap','lap'],i:[],g:['low','offer'],sp:.6,am:.6}},HAB0={s:['hang','hang'],t:['lap','lap'],i:[['hang','hang']],g:['low','offer'],sp:1,am:.8};
/* the judge talks with his hands, one after the other, and they open and shut while he does it */
const GEST=[[.5,1.55,.28,.1,-.1,1.2],[.95,2.05,-.12,-.2,.3,.2],[.42,2.15,-.1,-.7,.3,0],[1.15,.85,.12,0,-.2,.6],[.7,1.75,-.05,-.5,.2,-.6],[.3,.9,.2,0,0,.3],[1.0,1.35,.38,.25,-.3,1.0]],TILT=[-.3,.12,.34,-.1,.26,-.22,0];
let SPK={p:null,t:0},BT=0;/* who's talking at a card table, and the beat of whoever's talking */
const speaks=p=>dl?dl.who===p.name&&!dl.done:SPK.p===p&&tm<SPK.t;
/* everything moves on a spring: the shoulder leads, the elbow follows it, then the wrist, then the fingers, and each runs a little past and settles */
const spr=(a,v,to,w,z,dt)=>{for(let k=ceil(dt/.02),h=dt/k;k--;){v+=(w*w*(to-a)-2*z*w*v)*h;a+=v*h}return[a,v]};
function animate(p,dt){const sit=p.pose==='sit'?1:0,n=!p.J,q0=R(0,20),J=p.J||(p.J={k:sit,w:0,R:[...REST],L:[...REST],RV:REST.map(()=>0),LV:REST.map(()=>0),sR:1,sL:1,tl:0,gi:0,gt:0,ti:0,tt:0,tk:0,t0:q0,it:R(1,6),ip:-1,on:1,sx:0,sv:0,s1:0,st:R(2,6),ly:0,lv:0,l1:0,lt:R(1,5),sh:0,hv:0,m:0,nd:0,nv:0,tw:0,bt:0}),f=q=>n?1:1-exp(-dt*q),me=p===rider,H=HAB[p.name]||HAB0,sp=speaks(p),lim=p.lean>.3||p.gape>0||p.still||(p.tip||0)!==0;
const tk=!p.still&&!(p.gape>0)&&(dl?dl.who===p.name:SPK.p===p&&tm<SPK.t+.6);
J.k+=(sit-J.k)*f(p.sr||4.5);J.w+=((p.walk||0)-J.w)*f(6);J.tk+=((tk?1:0)-J.tk)*f(me?1.6:4);J.m+=((sp&&!p.f.mouth?.25+.75*abs(sin(tm*10.5)*sin(tm*6.1+2)):0)-J.m)*f(22);
if(tk){J.gt-=dt*(me?1:H.sp);if(J.gt<=0){if(me){J.gi=(J.gi+1+floor(random()*(GEST.length-1)))%GEST.length;J.gt=R(1.5,2.8);J.on=J.on?0:1}else{J.gi=(J.gi+1+floor(random()*(H.g.length-1||1)))%H.g.length;J.gt=R(.7,1.7);J.on=random()<.42?2:random()<.6?1:0}}}else{J.gt=0;
if(!me&&!lim&&H.i.length){J.it-=dt;if(J.it<=0){J.ip=J.ip<0?floor(random()*H.i.length):-1;J.it=J.ip<0?R(3,8)/H.sp:R(1.8,4)/H.sp}}else J.ip=-1}
if(me){J.tt-=dt;if(J.tt<=0){J.ti=(J.ti+1+floor(random()*(TILT.length-1)))%TILT.length;J.tt=R(2.4,4.5)}const g=p.still||p.gape>0?0:tk?1:p.walk?.25:.45;J.tv=(J.tv||0)+((TILT[J.ti]*g-J.tl)*1.6-(J.tv||0)*2.6)*dt;J.tl+=J.tv*dt}
/* weight goes from one foot to the other. Heads come round to look at you */
J.st-=dt;if(J.st<0){J.s1=sit||lim||me?0:R(-.03,.03);J.st=R(2.5,7)}[J.sx,J.sv]=spr(J.sx,J.sv,J.k<.3?J.s1*(1-J.w):0,2.6,.75,dt);
if(!me){const a=angd(p.yaw,atan2(cam.x-p.x,cam.z-p.z)),d=hypot(cam.x-p.x,cam.z-p.z),see=mode==='play'&&!lim&&!p.walk&&d<4.2&&abs(a)<1.7&&!p.hy;J.lt-=dt;if(J.lt<0){J.l1=J.l1?0:R(-.45,.45);J.lt=J.l1?R(.8,2):R(3,8)}[J.ly,J.lv]=spr(J.ly,J.lv,see&&(J.lt>1.2||d<2.2)?clamp(a,-.85,.85)*.9:lim||mode==='cut'||p.hy||mode==='cards'?0:J.l1,4.2*sqrt(H.sp),.78,dt)}
const am=me?.5:H.am;if(sp&&BT!==J.bt){J.bt=BT;J.nv+=.5*am;if(random()<.4)J.nv*=-.6}[J.nd,J.nv]=spr(J.nd,J.nv,0,11,.42,dt);
const T1=tm+J.t0,base=(sit?H.t:H.s)||(sit?HAB0.t:HAB0.s),ac=J.ip>=0?H.i[J.ip]:null,get=k=>typeof PO[k]==='function'?PO[k](T1):PO[k];let sh=0;
for(const s of['R','L']){const li=s==='R'?0:1,X=p['a'+s],V=J[s+'V'];let t,free=0,w=8.5*sqrt(me?.8:H.sp),z=me?.95:.62;
if(X){t=[...arm8(X)];w=15;z=1;if(p.f===FC.raw&&!sit){t[6]=.3+.12*sin(tm*9+li*2);t[5]=-.5}}else if(p.walk>.05&&!sit){t=[...PO.hang];free=1}else{t=[...get(sit||!free?(ac||base)[li]:'hang')];if(!sit&&base[li]==='hang'&&!ac)free=1;if(me&&!sit){t=[...PO.hang];free=1}}
if(!X||me){if(tk&&!(s==='R'&&(p.hold||p.hold==='gun'))){if(me){if(s==='L'||!sit){const g=arm8(GEST[(J.gi+(s==='R'?3:0))%GEST.length]),m=s==='L'?1:.55;g[6]=J.on?1:.02;t=t.map((v,i)=>lerp(v,g[i],i>5?1:m));free=0;w=3.1;z=1}}else if(J.on===2||J.on===li){const g=[...get(H.g[J.gi])],u=p.fat?.25:0;g[0]+=u;g[2]+=u*.5+.04*sin(T1*2.3);t=t.map((v,i)=>lerp(v,g[i],min(1,.45+am*.5)));t[0]+=J.nd*.5;t[1]+=J.nd*1.6;t[6]=clamp(t[6]-abs(J.nd)*.8);free=0;w=9*sqrt(H.sp);if(H.g[J.gi]==='shrug'||H.g[J.gi]==='wide')sh=1}}else if(me&&J.tk>.05){w=3.2;z=1}}
if(me&&!tk&&!(p.hold&&s==='R')&&!p.gape)t[6]=.5+.5*sin(tm*.62+li*1.9);
if(p.fat&&!X){t[2]+=.1;t[0]+=.08}
if(s==='R'){if(p.hold==='lantern')t[6]=.95;else if(p.hold==='snip')t[6]=.8;else if(p.hold==='gun'){t[6]=1;t[7]=.6}else if(me&&GL)t[6]=GL.h?.66:.3}const cx=p['c'+s];if(cx!=null)t[6]=cx;
const a=J[s];for(let i=0;i<8;i++){const wi=w*(i<1||i===2?1:i===1||i===3?1.12:i<6?1.25:me?.95:1.5);if(n){a[i]=t[i];V[i]=0}else[a[i],V[i]]=spr(a[i],V[i],t[i],wi,i>5?1:z,dt)}J['s'+s]+=(free-J['s'+s])*f(5)}
[J.sh,J.hv]=spr(J.sh,J.hv,sh*(J.on===2?1:.5),9,.6,dt);J.tw+=(clamp((J.L[0]-J.R[0])*.13+(J.R[3]-J.L[3])*.04,-.16,.16)*(1-J.w)-J.tw)*f(4)}
'''+s[j:]
# ---- the body: sway, twist, nods
r("t=mul(r,T(sn*.012*w,hip,0),RY(-sn*.09*w),RX(p.lean+br+.035*w),RZ(-sn*.022*w)),tl=J.tl*(1-(p.gape||0));","t=mul(r,T(sn*.018*w+J.sx,hip,0),RY(-sn*.13*w-J.tw),RX(p.lean+br+.035*w+J.nd*.12),RZ(-sn*.03*w-J.sx*1.3)),tl=J.tl*(1-(p.gape||0));")
r("RY(p.hy+sn*.07*w),RX(p.hp-br-.03*w),RZ(p.hr+tl)","RY(p.hy+J.ly+J.tw*.7+sn*.1*w),RX(p.hp-br-.03*w+J.nd*.55),RZ(p.hr+tl+J.sx*1.1-J.ly*.1)")
r("A=mul(r,T(s*.085*w,hip,0),RX(-a))","A=mul(r,T(s*.085*w+J.sx,hip,0),RZ(-J.sx/.83*(1-k0)),RX(-a))")
r("const[u0,e0,o]=s>0?J.L:J.R,sw=(s>0?J.sL:J.sR)*J.w,u=u0-sin(q)*.36*sw,e=e0+(.14-.1*sin(q))*sw,B=mul(t,T(s*(p.round?.192:.215)*w,p.round?.475:.5,0),RZ(s*o),RX(-u)),E=mul(B,T(0,-.3,0),RX(-e)),H=mul(E,T(0,-.28,0),RX(-.08),RZ(-s*.06));",
"const[u0,e0,o,tw,wf,wt,fc,pt]=s>0?J.L:J.R,sw=(s>0?J.sL:J.sR)*J.w,u=u0-sin(q)*.42*sw,e=max(.02,e0+(.2-.2*sin(q-.55))*sw),B=mul(t,T(s*(p.round?.192:.215)*w,(p.round?.475:.5)+J.sh*.035,0),RZ(s*o),RX(-u)),E=mul(B,T(0,-.3,0),RY(s*tw),RX(-e)),H=mul(E,T(0,-.28,0),RY(s*wt),RX(-.08),RZ(-s*(.05+wf-sin(q-1)*.18*sw)));")
r("if(p.garter||(p.mourn&&s>0))","draw(MS.ball,'cloth',mul(B,T(0,-.3,-.002),Sc(.05*lm,.05*lm,.053*lm)),p.slv||p.coat);if(p.garter||(p.mourn&&s>0))")
r("draw(MS.tube,'white',mul(H,Sc(.042,.085,.07)),p.glove||sk);","{const C0=round(clamp(fc)*10),hb=p.f===rfHead||p.f===FC.raw?1:0;draw(handM(s,hb,C0,round(clamp(pt)*4)),'white',p.fat?mul(H,Sc(1.12,.94,1.12)):p.hsz?mul(H,Sc(p.hsz)):H,p.glove||sk);if(p.gring&&s<0){const q1=max(.05,clamp(C0/10*1.32-.105));draw(MS.ball,'white',mul(H,T(0,-.084,-.009),RZ(-s*q1*1.42),T(0,-.016,0),Sc(.0125,.0065,.012)),[.13,.5,.26],.12)}}")
i=s.index("if(p.fingers){const gr=s<0&&p.hold?1:0;");j=s.index("if(s<0){p.hand=xf(H,",i);s=s[:i]+s[j:]
# a mouth that moves when they talk
r("const look=p.look||(p.stare?","if(!p.f.mouth&&!p.f.o0){const y=-.475;p.f.o0=skull(p.f,{gape:0,smile:1},0,y,sqrt(1-y*y))}if(!p.f.mouth&&J.m>.06&&!(p.wrapK>0)){const e=p.f.o0;draw(MS.ball,'white',mul(hd,T(e[0]+(p.f.smirk?.012:0),e[1]-.003-.006*J.m,e[2]-.002),Sc(.021-.006*J.m,.0025+.0115*J.m,.006)),[.07,.018,.016])}\nconst look=p.look||(p.stare?")
# the table talks too
r("const talk=(t,f)=>{$('#talk').textContent=t;","const talk=(t,f)=>{$('#talk').textContent=t;if(f){let b=null,bd=9;for(const p of Object.values(PE)){const d=hypot(p.x-cam.x,p.z-cam.z);if(!p.hide&&d<bd){bd=d;b=p}}SPK={p:b,t:tm+.5+t.length/22}}")
r("if(n>dl.b+2&&dl.who){dl.b=n;","if(n>dl.b+2&&dl.who){dl.b=n;if(n%3===0)BT++;")
r("const SPK","const SPK") if 0 else None
# hats can sit crooked
r("draw(MS[p.hat],'cloth',mul(hd,T(0,p.f.ry*.52,-.01),RX(-.06),Sc(1.02,.9,1.05)),p.hatc)","draw(MS[p.hat],'cloth',mul(hd,T(0,p.f.ry*.52,-.01),RZ(p.htilt||0),RX(-.06),Sc(1.02,.9,1.05)),p.hatc)")
# ---- Mr. Sly gets his own look
r("gaunt:.45,brow:.5,mouth:1,sock:19,sd:.75,old:1,U:44,V:58})]","gaunt:.45,brow:.8,skin:'#c79a76',hairc:'#4a3a2e',stub:1,smirk:1,sock:19,sd:.75,old:2,U:44,V:58})]")
r("coat:[.17,.13,.12],acc:[['hicol',[.2,.15,.14]]],shirt:[.3,.2,.16],ribbon:0,hat:'hat',hatc:[.2,.15,.13],","coat:PLUM,acc:[['kerch',[.86,.8,.66]],['chain',GOLD],['cigar',[.3,.17,.09]]],shirt:[.72,.5,.16],ribbon:0,hat:'hat',hatc:[.86,.76,.55],htilt:.2,")
r("aR:[.95,.6,.02],aL:[.8,.9,.2],look:[0,.8,-10],stare:0,ges:0,","aR:null,aL:null,look:[0,.8,-10],stare:0,ges:0,")
r("ribbon:1,hat:null,es:.0195","ribbon:1,hat:null,htilt:0,es:.0195")
r("const REVEAL=0;","const REVEAL=0,PLUM=[.3,.085,.17];")
r("const ACC={","const ACC={\ncigar:(p,t,hd,k)=>{const m=mul(hd,T(.034,-.078,.128),RY(.42),RX(PI/2-.12));draw(MS.tube,'white',mul(m,T(0,.065,0),Sc(.0165,.068,.0165)),k);draw(MS.ball,'white',mul(m,T(0,.074,0),Sc(.0085)),[1,.42+(calm?0:.18*sin(tm*1.9)),.12],1);if(!calm)for(let i=0;i<4;i++){const u=(tm*.32+i/4)%1,e=xf(m,[0,.08,0]);draw(MS.ball,'white',mul(T(e[0]+.03*sin(tm*1.3+u*5),e[1]+.03+u*.34,e[2]+.02*cos(tm+u*4)),Sc(.006+.016*u*(1-u)*2.4)),[.42,.38,.38])}},")
open(p,'w').write(s)
