p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- the rougarou: a wolf with some fox in him. Lean, long, quick
i=s.index("/* the head is built in slices from the back of the skull to the nose");j=s.index("wP=(S,z)=>",i)
s=s[:i]+"""/* the head is built in slices from the back of the skull to the nose: [z, half width, top, bottom] */
const WS=[[-.2,.004,.04,.01],[-.185,.055,.095,-.055],[-.14,.093,.142,-.088],[-.08,.116,.166,-.102],[-.01,.121,.164,-.102],[.045,.111,.146,-.096],[.082,.092,.118,-.09],[.108,.074,.086,-.084],[.135,.061,.063,-.08],[.18,.051,.047,-.077],[.23,.044,.036,-.075],[.275,.039,.028,-.073],[.308,.034,.019,-.07],[.328,.026,.004,-.062],[.338,.005,-.026,-.034]],
WJ=[[-.05,.02,-.02,-.03],[-.03,.068,.004,-.044],[.05,.06,.007,-.05],[.12,.045,.005,-.046],[.2,.036,.003,-.04],[.25,.032,.003,-.037],[.285,.026,.001,-.032],[.304,.005,-.012,-.018]],
"""+s[j:]
r("B(0,-.002,.322,.039,.026,.024,K);B(0,-.024,.329,.02,.02,.014,K);","B(0,-.004,.322,.027,.021,.022,K);B(0,-.022,.329,.014,.016,.012,K);")
r("B(q*.027,-.006,.328,.017,.018,.017,K);B(q*.02,-.004,.343,.009,.007,.006,[.012,.006,.008]);","B(q*.018,-.007,.328,.013,.014,.015,K);B(q*.013,-.005,.342,.0065,.0055,.005,[.012,.006,.008]);")
r("wTooth(g,q*(.007+i*.0125),-.072+i*.001,.319-i*.006,.0062,.015+.003*i,1)","wTooth(g,q*(.005+i*.0082),-.064+i*.001,.319-i*.006,.0044,.013+.003*i,1)")
r("wTooth(g,q*(.006+i*.011),-.002,.284-i*.006,.0055,.012,0)","wTooth(g,q*(.0045+i*.0075),-.002,.284-i*.006,.004,.011,0)")
r("wTooth(g,q*(m[0]-.012),m[2]+.008,z,rr,l,1,q*.06)","wTooth(g,q*(m[0]-.009),m[2]+.008,z,rr*.8,l,1,q*.06)")
r("wTooth(g,q*(m[0]-.013),m[1]-.006,z,rr,l,0,-q*.05)","wTooth(g,q*(m[0]-.009),m[1]-.006,z,rr*.8,l,0,-q*.05)")
r("const e=hypot(abs(x)-.088,(y-.068)*1.2,(z-.1)*1.1)","const e=hypot(abs(x)-.07,(y-.066)*1.2,(z-.1)*1.1)")
r("/* broad ears, laid back, and one of them's been in a fight */","/* tall ears, and one of them's been in a fight */")
r("const R0=[[0,.05],[.04,.053],[.08,.045],[.112,.028],[.128,.009]]","const R0=[[0,.047],[.05,.05],[.105,.039],[.155,.021],[.192,.003]]")
r('B(0,.072-i*.006,.144+i*.024,.048-i*.004,.0055,.0065,.5)','B(0,.057-i*.007,.144+i*.024,.04-i*.004,.0055,.0065,.5)')
# head parts
i=s.index("function wolfHead(h,q){");j=s.index("draw(RH,'fur',h,K);",i)
s=s[:i]+"""function wolfHead(h0,q){const h=mul(h0,Sc(1,1,1.08)),K=FUR.map(v=>v*1.12),jaw=q.jaw||0;for(const e of[-1,1]){/* the ruff sweeps back off his cheeks */for(let i=0;i<3;i++)draw(MS.ball,'fur',mul(h,T(e*(.1-.012*i),-.03-.045*i,-.05-.012*i),RZ(e*(.3+.25*i)),RX(.5),Sc(.026,.07-.008*i,.05)),K.map((v,k)=>v*[1.05,1.25,1.4][k]));draw(e>0?EAR1:EAR2,'fur',mul(h,T(e*.07,.128,-.06),RZ(-e*(.2+.2*jaw)),RX(-.18-.35*jaw),RY(e*.45),Sc(1.02)),K.map(v=>v*1.1))}
"""+s[j:]
r("draw(RW,'fur',h,K);","draw(RW,'fur',mul(h,Sc(.8,.98,1)),K);")
r("draw(MS.ball,'white',mul(h,T(0,-.078,.05),Sc(.078,.04,.06)),[.09,.02,.02]);draw(MS.ball,'white',mul(h,T(0,-.086,.18),Sc(.056,.012,.13)),[.36,.1,.09]);","draw(MS.ball,'white',mul(h,T(0,-.064,.05),Sc(.058,.03,.06)),[.09,.02,.02]);draw(MS.ball,'white',mul(h,T(0,-.072,.18),Sc(.036,.01,.13)),[.36,.1,.09]);")
r("const j=mul(h,T(0,-.088,.012),RX(.1+jaw*.72))","const j=mul(h,T(0,-.074,.012),RX(.08+jaw*.72))")
r("mul(j,T(0,.004,.13),Sc(.05,.014,.14)),[.42,.11,.1]","mul(j,T(0,.002,.13),Sc(.034,.011,.14)),[.42,.11,.1]")
r("RX(-.12*jaw),Sc(.03,.01,.1)),[.62,.2,.18]","RX(-.12*jaw),Sc(.022,.009,.105)),[.62,.2,.18]")
r("mul(h,T(e*.079,.068,.108),RZ(e*.3),Sc(.028,.021,.017))","mul(h,T(e*.0625,.064,.105),RZ(e*.42),Sc(.025,.016,.016))")
r("mul(h,T(e*.0815,.067,.115),RZ(e*.38),Sc(.0205,.0125,.0145))","mul(h,T(e*.065,.063,.1115),RZ(e*.5),Sc(.0185,.0095,.0135))")
r("mul(h,T(e*.082,.067,.1265),Sc(.0032,.0098,.005))","mul(h,T(e*.066,.063,.1225),Sc(.0029,.008,.005))")
# claws on longer, thinner fingers
r("function claw(H,sp=1,cu=.5){draw(MS.tube,'fur',mul(H,T(0,.02,0),Sc(.1,.13,.085)),FUR);","function claw(H,sp=1,cu=.5){draw(MS.tube,'fur',mul(H,T(0,.02,0),Sc(.084,.13,.066)),SOCK);")
r("const FUR=[.74,.29,.15],SKN=[.4,.22,.17];","const FUR=[.74,.29,.15],SKN=[.33,.18,.14],SOCK=[.24,.12,.09];")
r("Sc(.15,.6,.15)),FUR);claw(H,1.35,.3)","Sc(.105,.6,.105)),SOCK);claw(H,1.35,.3)")
# the body
i=s.index("const WTOR=mk(");j=s.index("let WB=null;",i)
s=s[:i]+"""const WTOR=mk(g=>g.soft([[.001,-.07],[.09,-.06],[.097,.03],[.108,.14],[.156,.28],[.196,.4],[.192,.485],[.14,.555],[.075,.6],[.001,.61]],16,ONE,1)),
WTH=mk(g=>g.soft([[.001,.03],[.07,.02],[.088,-.06],[.08,-.17],[.055,-.3],[.042,-.38],[.001,-.39]],10,ONE,1)),WSH=mk(g=>g.soft([[.001,.01],[.042,0],[.05,-.07],[.036,-.2],[.026,-.33],[.026,-.37],[.001,-.375]],9,ONE,1));
/* he's up on his toes, the way a wolf is: thigh forward, shin back, and a long foot under it */
function wolfLegs(p,r,hip,w,J,k0,dr){dr(MS.ball,'cloth',mul(r,T(0,hip-.02,-.005),Sc(.125*w,.085,.1)),p.pants);for(const s of[-1,1]){const q=p.ph+(s>0?PI:0),F=J.w>.004?stepAt(q,J.w):[0,0,0],m=.32+.5*k0+F[1]*1.6,A0=.38,B0=.37,M0=.25,fz=F[0]*1.05+.03+(s>0?.05:-.04)*(1-J.w),hz=fz-M0*sin(m),hy=.045+F[1]*1.3+M0*cos(m),dz=hz,dy=hip-.03-hy,l=clamp(hypot(dz,dy),.2,A0+B0-.004),kn=Math.acos(clamp((l*l-A0*A0-B0*B0)/(2*A0*B0),-1,1)),a=atan2(dz,dy)+atan2(B0*sin(kn),A0+B0*cos(kn));
const A=mul(r,T(s*.082*w,hip-.03,0),RZ(s*.05),RX(-a)),K=mul(A,T(0,-A0,0),RX(kn)),M=mul(K,T(0,-B0,0),RX(a-kn-m));
dr(WTH,'cloth',mul(A,Sc(1,1,1.18)),p.pants);dr(MS.ball,'cloth',mul(A,T(0,-A0,.006),Sc(.047,.05,.052)),p.pants);dr(WSH,'fur',K,SOCK.map((v,i)=>lerp(v,FUR[i],.45)));dr(MS.tube,'cloth',mul(K,T(0,.01,0),Sc(.108,.2,.112)),p.pants);for(let i=0;i<7;i++){const c=i/7*2*PI;dr(MS.cube,'cloth',mul(K,T(sin(c)*.05,-.18,cos(c)*.052),RY(c),RX(.16),RZ((i%3-1)*.3),Sc(.045,-.06-.03*(i%2),.008)),p.pants)}
dr(MS.ball,'fur',mul(M,T(0,0,-.012),Sc(.031,.04,.036)),SOCK);dr(MS.tube,'fur',mul(M,Sc(.05,M0,.054)),SOCK);const P=mul(M,T(0,-M0,0),RX(m-F[2]*.6));dr(MS.ball,'fur',mul(P,T(0,-.004,.035),Sc(.045,.034,.075)),SOCK);for(let i=0;i<3;i++){dr(MS.ball,'fur',mul(P,T((i-1)*.028,-.014,.09-(i!==1)*.012),Sc(.018,.022,.034)),SOCK);draw(CLW,'white',mul(P,T((i-1)*.029,-.008,.115-(i!==1)*.012),RX(-1.15),Sc(.8,.42,.8)))}}
/* and a tail */const sw=calm?0:.25*sin(tm*1.7)+.12*sin(tm*4.1),up=.25*J.w+.35*(p.q&&p.q.jaw>.4?1:0);let M=mul(r,T(0,hip+.03,-.075),RX(.62+up));for(let i=0;i<9;i++){const u=i/8,R=[.028,.038,.053,.067,.076,.075,.064,.045,.02][i];dr(MS.ball,'fur',mul(M,T(0,-.045,0),Sc(R,.07,R)),i>6?[.86,.78,.66]:i>4?FUR.map(v=>v*.62):FUR);M=mul(M,T(0,-.076,0),RX(-.05-.06*(1-u)-.1*k0+.03*sin(tm*2.3+i)),RZ(sw*.14))}}
"""+s[j:]
r("h:1.25,w:1.12,hs:1.02,limb:1.42,wolf:1,","h:1.16,w:1,hs:1,nk:.06,limb:1.04,wolf:1,")
r("for(const s of[-1,1]){const q=p.ph+(s>0?PI:0),lift=s<0?","if(p.wolf)wolfLegs(p,r,hip,w,J,k0,dr);\nfor(const s of[-1,1]){if(!p.wolf){const q=p.ph+(s>0?PI:0),lift=s<0?")
r("lerp(1,.62,k0),.72)),p.coat);","lerp(1,.62,k0),.72)),p.coat)}const q=p.ph+(s>0?PI:0);")
r("p.wolf?Sc(.18*w,.42,.2):","")
r("p.wolf?Sc(.112,.29,.112):","p.wolf?Sc(.08,.3,.084):")
r("mul(B,T(0,-.05,0),Sc(.085,.092,.088)),p.coat)","mul(B,T(0,-.035,0),Sc(.07,.07,.075)),p.coat)")
r("mul(E,T(sin(a)*.058,-.03,cos(a)*.058),RY(a),RX(.25)","mul(E,T(sin(a)*.043,-.03,cos(a)*.043),RY(a),RX(.25)")
r("dr(WTOR,'cloth',mul(t,Sc(w,1,.7)),p.coat);for(const q of[-1,1])dr(MS.cube,'cloth',mul(t,T(q*.05,.16,.112),RZ(q*.13),RX(.16),Sc(.05,.36,.02)),p.coat.map(v=>v*.82));dr(MS.cube,'cloth',mul(t,T(0,.0,.098),RX(.14),Sc(.085,.5,.024)),p.shirt);for(let i=0;i<4;i++)dr(MS.ball,'white',mul(t,T(0,.07+i*.1,.121+.013*i),Sc(.009)),[.16,.14,.13]);","dr(WTOR,'cloth',mul(t,Sc(w,1,.78)),p.coat);for(const q of[-1,1])dr(MS.cube,'cloth',mul(t,T(q*.046,.1,.082),RZ(q*.12),RX(.16),Sc(.04,.36,.02)),p.coat.map(v=>v*.82));dr(MS.cube,'cloth',mul(t,T(0,-.05,.07),RX(.15),Sc(.07,.5,.024)),p.shirt);for(let i=0;i<4;i++)dr(MS.ball,'white',mul(t,T(0,.03+i*.1,.095+.0145*i),Sc(.008)),[.16,.14,.13]);")
r("[[0,.6,-.07,.17,.12,.13],[-.1,.585,-.01,.1,.085,.11],[.1,.585,-.01,.1,.085,.11],[0,.56,.06,.1,.09,.07]])dr(MS.ball,'fur',mul(t,T(x,y,z),Sc(a,b,c)),FUR);","[[0,.575,-.05,.125,.075,.095],[0,.64,-.035,.096,.1,.094],[0,.71,-.02,.08,.09,.086]])dr(MS.ball,'fur',mul(t,T(x,y,z),Sc(a,b,c)),FUR);")
r("const h=p.wh=mul(hd,T(0,.045,.075),Sc(1.06));if(p.q.off){dr(MS.ball,'white',mul(t,T(0,.63,.02),Sc(.085,.035,.085))","const h=p.wh=mul(hd,T(0,.03,.055),Sc(1.04));if(p.q.off){dr(MS.ball,'white',mul(t,T(0,.77,-.01),Sc(.068,.03,.07))")
open(p,'w').write(s)
