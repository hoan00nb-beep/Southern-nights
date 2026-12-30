d=open('/home/claude/test/mor.js').read()
def r(a,b,n=1):
    global d
    assert d.count(a)==n,(d.count(a),a[:120]);d=d.replace(a,b)
i=d.index("const JSP=[[");j=d.index("],LX=",i)
d=d[:i]+"const JSP=[[-3.35,1.05,-7.7,0],[-1.25,1.05,-7.7,0],[1.25,1.05,-7.7,0],[3.35,1.05,-7.7,0],[-4.36,1.05,-6.0,PI/2],[-4.36,1.05,-4.5,PI/2],[4.36,1.05,-6.0,-PI/2],[4.36,1.05,-4.5,-PI/2]"+d[j:]
r("JSP.some(q=>hypot(q[0]-X,q[2]-Z)<.2)","JSP.some(q=>hypot(q[0]-X,q[2]-Z)<.27)")
r("JK=[[.3,.22,.17],[.27,.31,.27],[.38,.26,.15],[.32,.12,.1]]","JK=[[.17,.32,.17],[.44,.23,.08],[.24,.12,.32],[.2,.17,.14]]")
# smoother sheets
r("nx=8,nz=16","nx=10,nz=24")
r("g(0,-.78,.13,.25),g(0,-.5,.22,.2),g(0,-.15,.2,.17+.05*s),g(.1,.35,.12,.13),g(-.1,.35,.12,.13),g(.09,.82,.07,.24),g(-.09,.82,.07,.24),.02","g(0,-.76,.15,.23),g(0,-.45,.27,.19),g(0,-.05,.25,.19+.06*s),g(.07,.4,.2,.14),g(-.07,.4,.2,.14),g(0,.82,.14,.24),.02")
r("const q=.8+.2*(((i*7+j*13+n)%5)/4);","const q=.86+.14*sin(j*1.3+n)*sin(i*.9+j*.4);")
# his look
r("draw(MS.ball,'white',mul(hd,T(.004,-.085,.134+.013*b),Sc(.05,.036,.02)),[.24,.05,.04],.02);","for(const[x,y,a,c]of[[0,-.09,.045,.026],[.022,-.112,.022,.03],[-.028,-.07,.024,.016]])draw(MS.ball,'white',mul(hd,T(x,y,.134+.013*b-abs(x)*.25),Sc(a,c,.012)),[.17,.055,.035]);")
r("draw(MS.ball,'white',mul(hd,T(-.06,.12,.095),RZ(.5),Sc(.03,.02,.022)),[.26,.06,.045])","draw(MS.ball,'white',mul(hd,T(-.066,.118,.096),RZ(.5),Sc(.026,.014,.02)),[.2,.07,.045]);/* the round mirror. It catches your light before you catch him */draw(MS.ball,'white',mul(hd,T(.012,.074,.158),RX(-.25),Sc(.047,.047,.007)),[.2,.17,.13]);const g=morK();draw(MS.ball,'white',mul(hd,T(.012,.075,.164),RX(-.25),Sc(.039,.039,.004)),[lerp(.02,1,g),lerp(.02,.86,g),lerp(.02,.58,g)],.92)")
i=d.index("const s=[.23,.035,.03];L(s");j=d.index("/* what he works with */",i)
d=d[:i]+"""const S_=(x,y,z,a,b,q=0)=>draw(MS.ball,'white',mul(t,T(x,y,z),RZ(q),Sc(a,b,.006)),[.15,.045,.03]);for(const[x,y,a,b,q]of[[.06,-.09,.1,.07,.3],[-.02,-.17,.06,.1,.1],[-.1,-.05,.03,.05,.2]])S_(x,y,f(.02)+.026,a,b,q);S_(-.08,.17,f(.2)+.02,.06,.09,-.3);S_(-.03,.22,f(.2)+.018,.04,.03,.2);for(const[x,y,a,b,q]of[[-.05,-.42,.11,.13,.2],[.05,-.58,.08,.16,-.1],[-.15,-.6,.03,.1,0],[.17,-.4,.03,.12,.1]])S_(x,y,f(0)+.006+(-.18-y)*.05,a,b,q);
"""+d[j:]
r("sk:[.27,.07,.055],","sk:[.5,.45,.38],glove:[.15,.1,.08],garter:[.2,.08,.06],")
r("/* gloves up to the elbow */\n","")
r("const UT=mkP","const SAWM=mk(g=>{at(mul(T(0,0,-.05),RX(PI/2)),()=>g.lathe([[.001,-.06],[.019,-.055],[.016,0],[.02,.05],[.001,.055]],7,[.26,.15,.09]));g.box(0,-.012,.17,.012,.02,.36,[.5,.5,.5]);g.box(0,-.06,.19,.004,.05,.33,[.62,.62,.6]);for(let i=0;i<16;i++)g.box(0,-.07,.04+i*.02,.005,.012,.009,[.7,.7,.68]);g.box(0,-.062,.3,.006,.03,.1,[.2,.06,.04])});\nconst UT=mkP")
r("u.lean=.2+.05*r;","u.lean=.3+.055*r;")
r("u.aR=[e,.5+.05*r,.2,0,0,0,.35]","u.aR=[e+.06,.55+.05*r,.24,0,0,0,.95]")
r("if(!UT.hide)person(UT);if(!MO.got)draw(ELXM,'white',T(...JSP[MO.j]),ONE,.22*k);","if(!UT.hide){person(UT);if(UT.HM&&!MO.grab)draw(SAWM,'white',mul(UT.HM,T(.036,-.075,0),RX(.75),Sc(1.25)))}JSP.forEach((q,i)=>{if(MO.got&&i===MO.j)return;elxD(mul(T(q[0],q[1]+.155,q[2]),RY(q[3]+.12*sin(i*5))),MO.cl[i],MO.lb[i],0)});")
# the jars
r("j:floor(random()*JSP.length),","...(()=>{const n=JSP.length,l=[...Array(n).keys()];for(let i=n-1;i>0;i--){const k=floor(random()*(i+1));[l[i],l[k]]=[l[k],l[i]]}return{lb:l,j:l.indexOf(0),cl:l.map(v=>v?floor(random()*3):S.ec||0)}})(),rd:0,")
r("""if(MO.lit>0){if(!MO.got&&at(j[0],j[2],1.75,.6))near={l:()=>'Take the elixir',f:takeJar}}""","""if(MO.lit>0){let b=.72;JSP.forEach((q,i)=>{if(MO.got)return;const dx=q[0]-pl.x,dz=q[2]-pl.z,e=hypot(dx,dz);if(e>1.7)return;const c=(dx*f[0]+dz*f[1])/(e||1)+.12*(1-e/1.7);if(c>b){b=c;near={l:()=>'Read the label',f:()=>readJar(i)}}})}""")
r("d<r&&(dx*f[0]+dz*f[1])/(d||1)>c},j=JSP[MO.j];","d<r&&(dx*f[0]+dz*f[1])/(d||1)>c};")
i=d.index("async function takeJar()");j=d.index("async function morUp()",i)
d=d[:i]+"""const JLT=['Property of Dr. Abrams','Formaldehyde','Arsenic','Teeth, assorted','Zinc chloride','Fingers','R. T. Mabry','Delia Farr'];
/* the match keeps burning while you read */
async function readJar(i){const n=MO.lb[i],me=run;cut(1);S.sj=[MO.cl[i],n];S.show='jar';A.s('glass',.14,1.5);if(n){cap('"'+JLT[n]+'."',0,2.2);await wait(1.05);if(run!==me)return;S.show=0;cut(0);cap('"'+JLT[n]+'."',0,2.2);return}
MO.hold=1;MO.got=1;await wait(.8);A.s('glass',.5,1.15);await say('','"Property of Dr. Abrams. One spoonful. No more than that."');S.show=0;MO.hold=0;MO.lit=min(MO.lit,1.2);cut(0)}
"""+d[j:]
r("MO.lit=MO.L0=4.2;","MO.lit=MO.L0=5;")
r("6.8,1.75*k,1.12*k,.5*k],[0,2.25,6.5,2.1,.34,.29,.22]","7.6,2.2*k,1.42*k,.64*k],[0,2.2,6.4,2.7,.55,.47,.36]")
# at the end the cloth comes down
r("ACC.mask=(p,t,hd,k)=>{const b=MO.bz||0;","ACC.mask=(p,t,hd,k)=>{const b=MO.bz||0,dn=MO.grab||0;if(dn>1){draw(MS.ball,'linen',mul(hd,T(0,-.19,.03),Sc(.1,.045,.1)),k);return}")
r("A.scream();breath(.7,0,1);","MO.grab=2;A.s('rip',.7,.8);await wait(.35);A.scream();breath(.7,0,1);")
r("await wait(.75);MO.grab=2","await wait(.9);MO.grab=2")
open('/home/claude/test/mor.js','w').write(d)
p=open('/home/claude/test/patch97.py').read()
p=p.replace("open(p,'w').write(s)","""# ---- the jar: any of three colors, new every game. The label's what counts
i=s.index("const ELXM=mk(");j=s.index("\\n",i)
s=s[:i]+'''/* green, orange or purple, and it changes every game */const ELC=[[.3,.62,.3],[.86,.4,.09],[.4,.17,.56]],JARM=mk(g=>{g.lathe([[.001,-.15],[.085,-.15],[.095,-.13],[.095,.04]],12,[1,1,1]);g.lathe([[.095,.04],[.001,.042]],12,[1.35,1.35,1.35]);g.lathe([[.096,.04],[.094,.075],[.07,.1]],12,[.8,.8,.8])}),JARC=mk(g=>{g.lathe([[.078,.095],[.078,.135],[.001,.138]],12,[.42,.38,.33])}),JLB=[...Array(8)].map((_,n)=>mk(g=>{const N=6,A=.78,U=n%2*.5,V=(n>>1)*.25;for(let i=0;i<N;i++){const a=(i/N-.5)*2*A,b=((i+1)/N-.5)*2*A,P=(q,y)=>[sin(q)*.0975,y,cos(q)*.0975],u0=U+i/N*.5,u1=U+(i+1)/N*.5;g.quadUV(P(a,-.115),P(b,-.115),P(b,.015),P(a,.015),ONE,u0,V+.25,u1,V)}}));
const elxD=(M,c,n,em=0,mud=1)=>{const k=ELC[c||0];draw(JARM,'white',M,[.5,.26,.1].map((v,i)=>lerp(v,k[i],mud)),em);draw(JARC,'white',M,ONE,em);if(n!=null)draw(JLB[n],'jlab',M,ONE,em*.8)};'''+s[j:]
r("draw(ELXM,'white',T(1.12,1.06,-.02),t,.1+.35*q.f)","elxD(T(1.12,1.06,-.02),S.ec,null,.1+.35*q.f,q.f)")
r("draw(ELXM,'white',mul(T(g[0],g[1]+.02,g[2]),RY(p.yaw)),t,.5)","elxD(mul(T(g[0],g[1]+.02,g[2]),RY(p.yaw)),S.ec,null,.5,q.f)")
r("draw(ELXM,'white',T(-.45,.3,1.66),t,.4)","elxD(T(-.45,.3,1.66),S.ec,null,.4,q.f)")
r("S.show==='elx'?ELXM:","")
r("draw(S.show==='btn'?BUTM","if(S.show==='elx'||S.show==='jar'){const q=S.show==='jar'?S.sj:[S.ec,0];elxD(mul(M,Sc(.86)),q[0],q[1],.45);return}if(S.show==='lbl'){draw(LBQ,'jlab',M,ONE,.42);return}draw(S.show==='btn'?BUTM")
r("M=S.show==='elx'||S.show==='lbl'?","M=S.show==='elx'||S.show==='lbl'||S.show==='jar'?")
r("function showDraw(){","const LBQ=mk(g=>{for(const z of[.001,-.001])z>0?g.quadUV([-.15,-.095,z],[.15,-.095,z],[.15,.095,z],[-.15,.095,z],ONE,0,.25,.5,0):g.quad([.15,-.095,z],[-.15,-.095,z],[-.15,.095,z],[.15,.095,z],[.7,.64,.5],.01,.01)});\\nfunction showDraw(){")
r("draw(LBLM,'white',mul(T(g.x,g.y,g.z)","draw(LBQ,'jlab',mul(T(g.x,g.y,g.z)")
r("'\\"Abrams. One spoonful. No more than that.\\"'","'\\"Property of Dr. Abrams. One spoonful. No more than that.\\"'")
r("money:20,sleight:1,","money:20,ec:floor(random()*3),sleight:1,")
r("const snap=()=>({money:S.money,","const snap=()=>({money:S.money,ec:S.ec,")
# a quad that shows one piece of a picture
i=s.index("const JARL_=0") if "const JARL_=0" in s else -1
open(p,'w').write(s)""")
open('/home/claude/test/patch97.py','w').write(p)
