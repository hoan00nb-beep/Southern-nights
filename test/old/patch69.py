p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ================= the rougarou: Oscar's clothes on a bigger man, and a real wolf's head
i=s.index("const RH=mk(g=>{at(Sc(.92,1,1)");j=s.index("CLW=mk(g=>g.lathe(")
s=s[:i]+r"""/* the head is built in slices from the back of the skull to the nose: [z, half width, top, bottom] */
const WS=[[-.2,.004,.03,.0],[-.185,.07,.1,-.07],[-.14,.118,.158,-.115],[-.08,.146,.184,-.135],[-.01,.152,.182,-.136],[.045,.142,.168,-.126],[.082,.122,.142,-.112],[.108,.1,.102,-.1],[.135,.086,.076,-.094],[.18,.077,.06,-.09],[.23,.07,.05,-.087],[.275,.064,.042,-.084],[.308,.056,.03,-.08],[.328,.04,.01,-.07],[.338,.006,-.026,-.034]],
WJ=[[-.05,.02,-.02,-.03],[-.03,.088,.004,-.058],[.05,.084,.008,-.068],[.12,.068,.006,-.062],[.2,.058,.004,-.054],[.25,.052,.004,-.05],[.285,.04,.002,-.042],[.304,.006,-.014,-.02]],
wP=(S,z)=>{let i=1;while(i<S.length-1&&S[i][0]<z)i++;const a=S[i-1],b=S[i],t=clamp((z-a[0])/(b[0]-a[0]));return[1,2,3].map(k=>lerp(a[k],b[k],t))},
wN=(a,b)=>{const v=sin(a*127.1+b*311.7)*43758.5;return v-floor(v)},
wSkin=(S,N,M,ex,ey,col)=>mk(g=>{const z0=S[0][0],z1=S[S.length-1][0],P=(i,j)=>{const z=lerp(z0,z1,clamp(j,0,M)/M),[w,t,b]=wP(S,z),a=i/N*2*PI,c=cos(a),q=sin(a),e=(v,p)=>Math.sign(v)*abs(v)**p;return[w*e(c,ex),(t+b)/2+(t-b)/2*e(q,ey),z]},V=(i,j)=>{const p=P(i,j),n=norm(cross(sub(P(i+1,j),P(i-1,j)),sub(P(i,j+1),P(i,j-1)))),m=wP(S,p[2]),o=n[0]*p[0]+n[1]*(p[1]-(m[1]+m[2])/2)<0?-1:1;g.v.push(...p,...n.map(v=>v*o),i/N*3,j/M*2.4,...col(p,m,wN(i%N,j)))};
for(let j=0;j<M;j++)for(let i=0;i<N;i++){V(i,j);V(i+1,j);V(i+1,j+1);V(i,j);V(i+1,j+1);V(i,j+1)}}),
/* dark down the bridge and the brow, grey in the cheeks, wet black lips */
RH=wSkin(WS,22,34,.86,.9,(p,m,q)=>{const[x,y,z]=p,n=.82+.36*q;if(z>.075&&y<m[2]+.017)return[.15,.075,.075];if(z>.3&&y>-.05)return[.4*n,.34*n,.32*n];if(z>.115){const w=y>m[1]*.55?.62+.13*sin(z*165):y<-.045?.86:1.02;return[w*n*1.04,w*n*.94,w*n*.9]}const e=hypot(abs(x)-.088,(y-.068)*1.2,(z-.1)*1.1);if(e<.05)return[.3,.24,.22];if(y>.11&&abs(x)<.075)return[.72*n,.66*n,.6*n];if(y<-.02)return[1.12*n,1.5*n,1.75*n];return[1.02*n,.95*n,.9*n]}),
RN=mk(g=>{const B=(x,y,z,a,b,c,k)=>at(mul(T(x,y,z),Sc(a,b,c)),()=>g.lathe(sph(9,6),9,k)),K=[.075,.055,.06];B(0,-.002,.322,.039,.026,.024,K);B(0,-.024,.329,.02,.02,.014,K);for(const q of[-1,1]){B(q*.027,-.006,.328,.017,.018,.017,K);B(q*.02,-.004,.343,.009,.007,.006,[.012,.006,.008]);}}),
/* the heavy brow, the bags under the eyes, and the skin bunched up on his nose */
RW=mk(g=>{const B=(x,y,z,a,b,c,k,rz=0)=>at(mul(T(x,y,z),RZ(rz),Sc(a,b,c)),()=>g.soft(sph(9,6),9,[k,k,k],.6));for(const q of[-1,1]){B(q*.07,.111,.09,.052,.018,.031,.6,q*.42);B(q*.092,.042,.107,.026,.009,.013,.42,q*.2)}for(let i=0;i<3;i++)B(0,.072-i*.006,.144+i*.024,.048-i*.004,.0055,.0065,.5)}),
wTooth=(g,x,y,z,r,l,dn,b=0,k=[.86,.77,.54])=>{const d=dn?-1:1;at(mul(T(x,y,z),RZ(b)),()=>{g.lathe([[r,-d*.006],[r*.95,d*l*.35]],6,k.map(v=>v*.8));g.lathe([[r*.95,d*l*.35],[r*.55,d*l*.75],[r*.18,d*l]],6,k)})},
RT=mk(g=>{for(const q of[-1,1]){for(const[z,rr,l]of[[.13,.0125,.02],[.158,.0125,.024],[.186,.0115,.022],[.212,.0095,.018],[.236,.0085,.016],[.276,.0115,.058]]){const m=wP(WS,z);wTooth(g,q*(m[0]-.012),m[2]+.008,z,rr,l,1,q*.06)}for(let i=0;i<3;i++)wTooth(g,q*(.007+i*.0125),-.072+i*.001,.319-i*.006,.0062,.015+.003*i,1)}}),
RB=mk(g=>{for(const q of[-1,1]){for(const[z,rr,l]of[[.09,.012,.019],[.12,.012,.022],[.15,.011,.02],[.178,.009,.016],[.204,.008,.014],[.252,.0105,.045]]){const m=wP(WJ,z);wTooth(g,q*(m[0]-.013),m[1]-.006,z,rr,l,0,-q*.05)}for(let i=0;i<3;i++)wTooth(g,q*(.006+i*.011),-.002,.284-i*.006,.0055,.012,0)}}),
RJ=wSkin(WJ,18,18,.86,.95,(p,m,q)=>{const n=.8+.36*q;if(p[1]>m[1]-.014)return[.17,.07,.07];return p[2]>.2?[.85*n,1.1*n,1.2*n]:[1.1*n,1.5*n,1.75*n]}),
/* broad ears, laid back, and one of them's been in a fight */
wEar=nk=>mk(g=>{const R0=[[0,.05],[.04,.053],[.08,.045],[.112,.028],[.128,.009]];for(const[dz,k]of[[0,[.5,.3,.26]],[-.009,[.8,.72,.66]]])for(let j=0;j<4;j++)for(let i=0;i<4;i++){if(nk&&i===3&&(j===1||j===2))continue;const P=(i,j)=>{const[y,w]=R0[j],u=i/2-1;return[u*w,y,dz+.03*u*u-.012*y*8]};g.quad(P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1),k.map(v=>v*(i===1||i===2?dz?1:.7:1)))}}),EAR1=wEar(0),EAR2=wEar(1),
"""+s[j:]
i=s.index("function rougarou(q){");j=s.index("/* the hand that comes around the door */")
s=s[:i]+r"""function wolfHead(h,q){const K=FUR.map(v=>v*1.12),jaw=q.jaw||0;for(const e of[-1,1]){draw(MS.ball,'fur',mul(h,T(e*.128,-.055,-.035),RZ(e*.35),Sc(.045,.105,.085)),K.map((v,i)=>v*[1.1,1.3,1.45][i]));draw(MS.ball,'fur',mul(h,T(e*.095,-.13,-.02),RZ(e*.6),Sc(.05,.075,.07)),K.map(v=>v*1.1));draw(e>0?EAR1:EAR2,'fur',mul(h,T(e*.098,.135,-.055),RZ(-e*(.5+.12*jaw)),RX(-.5),RY(e*.35),Sc(1.02)),K.map(v=>v*1.15))}
draw(RH,'fur',h,K);draw(RN,'white',h,ONE,.03);draw(RW,'fur',h,K);draw(RT,'white',h,ONE,.08);draw(MS.ball,'white',mul(h,T(0,-.078,.05),Sc(.078,.04,.06)),[.09,.02,.02]);draw(MS.ball,'white',mul(h,T(0,-.086,.18),Sc(.056,.012,.13)),[.36,.1,.09]);
const j=mul(h,T(0,-.088,.012),RX(.1+jaw*.72));draw(RJ,'fur',j,K);draw(RB,'white',j,ONE,.08);draw(MS.ball,'white',mul(j,T(0,.004,.13),Sc(.05,.014,.14)),[.42,.11,.1]);draw(MS.ball,'white',mul(j,T(0,.012+.012*jaw,.16),RX(-.12*jaw),Sc(.03,.01,.1)),[.62,.2,.18]);
/* yellow eyes, set deep, and they burn */for(const e of[-1,1]){draw(MS.ball,'white',mul(h,T(e*.079,.068,.108),RZ(e*.3),Sc(.028,.021,.017)),[.02,.01,.01]);draw(MS.ball,'white',mul(h,T(e*.0815,.067,.115),RZ(e*.38),Sc(.0205,.0125,.0145)),[1.25,.92,.08],1);draw(MS.ball,'white',mul(h,T(e*.082,.067,.1265),Sc(.0032,.0098,.005)),[.05,.0,.0],1)}}
/* he's still wearing what he went out in */
const WTOR=mk(g=>g.soft([[.001,-.06],[.132,-.05],[.136,.05],[.15,.17],[.196,.32],[.226,.42],[.214,.5],[.15,.56],[.08,.6],[.001,.61]],16,ONE,3));let WB=null;
function rougarou(q){const p=WB||(WB=mkP({name:'the rougarou',f:FC.osc,coat:[.82,.82,.77],pants:[.22,.2,.2],shirt:[.72,.72,.68],acc:[['bowt',[.12,.11,.13]]],h:1.25,w:1.12,hs:1.02,limb:1.42,wolf:1,noeyes:1}));if(!p.J)animate(p,0);const J=p.J,d=p._x==null?0:hypot(q.x-p._x,q.z-p._z),y=q.y||0,ov=clamp((-y-.3)/.65),k=clamp(-y/.3)*(1-ov)*.8,L=q.lean??.35;p._x=q.x;p._z=q.z;if(d<.4)p.ph+=d*2.6;J.w=lerp(J.w,d>.001&&d<.4?.8:0,.18);
Object.assign(J,{k,tl:0,tw:0,sx:0,sh:0,ly:0,nd:0,sL:0,sR:0,R:[...arm8(q.R)],L:[...arm8(q.L)]});Object.assign(p,{x:q.x-sin(q.yaw)*1.5*ov,z:q.z-cos(q.yaw)*1.5*ov,y:.12*ov,tip:1.35*ov,yaw:q.yaw,lean:L*(1-ov*.8),hy:q.hy||0,hr:q.hr||0,hp:-L*.82+(q.hp||0),q});person(p);q.head=xf(p.wh,[0,-.04,.2])}
"""+s[j:]
# the body it hangs on
r("draw(MS.tube,'cloth',mul(E,Sc(.09*lm,.28,.095*lm)),p.glove||p.slv||p.coat)","draw(MS.tube,p.wolf?'fur':'cloth',mul(E,p.wolf?Sc(.112,.29,.112):Sc(.09*lm,.28,.095*lm)),p.wolf?FUR:p.glove||p.slv||p.coat);if(p.wolf){draw(MS.ball,'cloth',mul(B,T(0,-.05,0),Sc(.085,.092,.088)),p.coat);for(let i=0;i<7;i++){const a=i/7*2*PI;draw(MS.cube,'cloth',mul(E,T(sin(a)*.058,-.03,cos(a)*.058),RY(a),RX(.25),RZ((i%3-1)*.3),Sc(.045,-.075-.02*(i%2),.008)),p.coat)}}")
r("draw(handM(s,hb,C0,round(clamp(pt)*4)),'white',p.fat?","if(p.wolf)claw(mul(H,T(0,.02,0),RY(s<0?PI/2:-PI/2),Sc(s<0?.92:-.92,.92,.92)),1,p.q.cu??.35);else draw(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',p.rawh?mul(H,Sc(1.16,1.3,1.16)):p.fat?")
r("Sc(p.hsz)):H,p.glove||sk);","Sc(p.hsz)):H,p.rawh?RAWK:p.hglv||p.glove||sk);if(p.hglv)draw(MS.tube,'cloth',mul(H,T(0,.055,0),Sc(.098,.085,.092)),p.hglv.map(v=>v*1.25));")
r("/* he's still wearing what he went out in */","const RAWK=[.6,.2,.16];\n/* he's still wearing what he went out in */")
r("if(p.round){draw(MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);","if(p.wolf){draw(WTOR,'cloth',mul(t,Sc(w,1,.7)),p.coat);for(const q of[-1,1])draw(MS.cube,'cloth',mul(t,T(q*.05,.16,.112),RZ(q*.13),RX(.16),Sc(.05,.36,.02)),p.coat.map(v=>v*.82));draw(MS.cube,'cloth',mul(t,T(0,.0,.098),RX(.14),Sc(.085,.5,.024)),p.shirt);for(let i=0;i<4;i++)draw(MS.ball,'white',mul(t,T(0,.07+i*.1,.121+.013*i),Sc(.009)),[.16,.14,.13]);\nfor(const[x,y,z,a,b,c]of[[0,.6,-.07,.17,.12,.13],[-.1,.585,-.01,.1,.085,.11],[.1,.585,-.01,.1,.085,.11],[0,.56,.06,.1,.09,.07]])draw(MS.ball,'fur',mul(t,T(x,y,z),Sc(a,b,c)),FUR);for(const[n,k]of p.acc)ACC[n](p,t,hd,k);const h=p.wh=mul(hd,T(0,.045,.075),Sc(1.06));wolfHead(h,p.q);return}\nif(p.round){draw(MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);")
r("draw(MS.tube,'cloth',mul(A,Sc(.145*w,.41,.155)),p.pants);","draw(MS.tube,'cloth',mul(A,p.wolf?Sc(.18*w,.42,.2):Sc(.145*w,.41,.155)),p.pants);")
r("const FUR=[.46,.35,.3],SKN=[.42,.27,.24];","const FUR=[.74,.29,.15],SKN=[.4,.22,.17];")
# ================= the siren: bigger, higher, brighter
r("(m>1?q.b:lerp(-.42,.052,min(q.k,1)))+","(m>1?q.b:lerp(q.oy==null?-1:-.42,q.oy==null?.64:.052,min(q.k,1)))+")
r("M=mul(T(q.x,y,q.z),RY(q.yaw)),hd=mul(M,RX(q.hp),RZ(q.hr),Sc(1.12))","sz=m>1||q.oy!=null?1:2,M=mul(T(q.x,y,q.z),RY(q.yaw),Sc(sz)),hd=mul(M,RX(q.hp),RZ(q.hr),Sc(1.12))")
r("n=[sa*r+ca*w,.034-y+.012*sin(tm*1.6-j*1.1+i),ca*r-sa*w]","n=[sa*r+ca*w,(.034-y+.012*sin(tm*1.6-j*1.1+i))/sz,ca*r-sa*w]")
r("limbD(p,b,.03-.0036*j,j%2?HR","limbD(p,b,(.03-.0036*j)*sz,j%2?HR")
r("draw(f.m,f.t,hd,ONE,m===3?.16:.07);","draw(f.m,f.t,hd,ONE,m===3?.16:sz>1?.3:.07);")
r("if(f.m._k!==(f.m._k=[q.gape","if(sz>1)limbD(xf(hd,[0,-.1,-.03]),xf(M,[0,-.7,-.06]),.1,SK,'scale',.14),draw(MS.chest,'scale',mul(M,T(0,-.84,-.05),RX(.08),Sc(.86,1.05,.62)),SK,.12);if(f.m._k!==(f.m._k=[q.gape")
r("Sc(.0195,.0135,.0185)),[.84,.95,.5],.85)","sz>1?Sc(.027,.0185,.02):Sc(.0195,.0135,.0185)),sz>1?[1.1,1.25,.45]:[.84,.95,.5],sz>1?1:.85)")
r("q.up?dt/5.5:-dt/2.4","q.up?dt/3.8:-dt/2.4")
r("[q.x+sin(q.yaw)*.7,.55,q.z+cos(q.yaw)*.7,2.4,.55*min(1,q.k),.68*min(1,q.k),.5*min(1,q.k)]","[q.x+sin(q.yaw)*1.05,.95,q.z+cos(q.yaw)*1.05,3.8,1.15*min(1,q.k),1.4*min(1,q.k),1.05*min(1,q.k)]")
# ================= what a cut does, and what the bottle can't
r("await say(osc.name,'It\\'s quiet. It hasn\\'t been quiet in there since the summer.');","await say(osc.name,'It\\'s quiet. It hasn\\'t been quiet in there since the summer.');await say(osc.name,'Maw-maw said there\\'s one way it gets back in. If I ever open up my own hand.');await say(osc.name,'After that it doesn\\'t leave.');")
r("await wait(.5);await O('I\\'m the rougarou.');await wait(.4);","await wait(.5);await O('It was nice and quiet in there.');await wait(.4);await O('I\\'m the rougarou.');await wait(.4);")
r("h:1.02,w:1,hs:1.12,limb:1});if(k>1)","h:1.02,w:1,hs:1.12,limb:1,hglv:[.2,.13,.09]});if(k>1)")
r("Object.assign(n,a,{f:n.f0,seam:1,","Object.assign(n,a,{f:n.f0,hglv:null,rawh:0,seam:1,")
r("ownFace(1);Object.assign(n,{stare:1,hr:0,lean:.2,","ownFace(1);Object.assign(n,{hglv:null,rawh:1,stare:1,hr:0,lean:.2,")
r("await say(n.name,'It doesn\\'t come off.');n.aR=null;","await say(n.name,'It doesn\\'t come off.');await gloves(n);")
r("async function potion(cb){","""/* the bottle was only for his face */
async function gloves(n){await tween(.9,t=>{n.hp=.3*t;n.aR=[lerp(.6,.95,t),lerp(1,1.3,t),-.02,0,0,-1.2*t,.05];n.aL=[.95*t,1.3*t,-.02,0,0,-1.2*t,.05]});await wait(.5);for(let i=0;i<3;i++){A.crack();await wait(.18)}await wait(.5);await say(n.name,'It didn\\'t do anything for my hands.');
A.n(.25,.25,1200,400);await tween(.5,t=>{n.aR=[lerp(.95,.1,t),lerp(1.3,.6,t),.12*t,0,0,0,.6];n.aL=[lerp(.95,.1,t),lerp(1.3,.6,t),.12*t,0,0,0,.6]});await wait(.4);n.rawh=0;n.hglv=[.2,.13,.09];for(let i=0;i<4;i++)A.n(.12,.2,900,350,'bandpass',i*.16);await wait(.7);await tween(.6,t=>{n.aR=[.9*t,1.25*t,-.02,0,0,0,.2];n.aL=[.9*t,1.25*t,-.02,0,0,0,.6-.3*t]});await tween(.4,t=>n.hp=.3*(1-t));await wait(.3);n.aR=n.aL=null}
async function potion(cb){""")
# ================= the end: the face stays, the gloves come off
i=s.index("/* he liked that face, too */");j=s.index("await wait(.5);await say(n.name,'A funeral.');",i)
s=s[:i]+"""/* the face stays on. The gloves don't */
shot(8.55,1.42,14.28,[headPos(n)[0],1.3,n.z],36);await wait(.7);const g0=[.95,1.25,.02,0,0,0,.25],g1=[1.0,1.15,-.12,0,0,0,.6];await tween(.6,t=>{n.aR=g0.map((v,i)=>v*t);n.aL=g1.map((v,i)=>v*t)});await wait(.35);for(const e of[0,1]){A.n(.35,.35,1500,500,'bandpass');await tween(.42,t=>{const u=sin(t*PI);n.aR=g0.map((v,i)=>v+(i===1?.3*u*(e?1:-1):i===2?.16*u:0));n.aL=g1.map((v,i)=>v+(i===1?.3*u*(e?-1:1):i===2?.16*u:0));if(t>.5&&e)n.hglv=null,n.rawh=1})}
A.t(95,2.4,.3,'sawtooth',50);A.crack();{const f0=cam.fov,o=[.98,1.42,.16,0,0,-.5,0];let k=0;await tween(1.7,t=>{n.aR=g0.map((v,i)=>lerp(v,o[i],t));n.aL=g1.map((v,i)=>lerp(v,o[i],t));if(t<.98){n.aR[6]=.5+.5*sin(t*19);n.aL[6]=.5+.5*sin(t*19+2)}cam.fov=lerp(f0,F(31),t);if(floor(t*6)!==k){k=floor(t*6);A.crack()}n.hp=lerp(.05,.18,t)},t=>t)}
"""+s[j:]
r("n.aL=[1.6,.2,-.1];await tween(.42,t=>{n.x=lerp(x0,cam.x,e*t);n.z=lerp(z0,cam.z,e*t);n.gape=.15+.75*t;","n.aL=[1.6,.2,-.1,0,0,0,.1];n.aR[6]=.1;await tween(.42,t=>{n.x=lerp(x0,cam.x,e*t);n.z=lerp(z0,cam.z,e*t);")
r("S.peel=0;n.fm=null;Object.assign(n,{gape:.1,mo:1,smile:1.1,lean:.42,","Object.assign(n,{gape:0,mo:0,smile:0,lean:.42,")
r("n.smile=.2;n.mo=0;n.gape=0;","")
r("d:'Nobody has his own face now, and it won\\'t come off.'","d:'Nobody has his own face now, and it won\\'t come off. He wears gloves.'")
open(p,'w').write(s)
