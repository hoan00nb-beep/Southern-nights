p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---- hands that go where the thing is, and legs that bend when somebody gets down
r("const headPos=p=>","""/* keep a hand on something. s is -1 for the right hand and 1 for the left */
const onto=(p,s)=>{const c=[0,0,0];return(t,q={})=>{const g=s<0?p.grip:p.handL;if(g&&q.k!==0)for(let i=0;i<3;i++)c[i]=clamp(c[i]+(t[i]-g[i])*.22,-.16,.16);const a=rch(p,t.map((v,i)=>v+c[i]),s,q.o??.35),b=[a[0],a[1],a[2],a[3]+(q.tw||0),q.wf||0,q.wt||0,q.f??.5,q.pt||0],P=s<0?'aR':'aL';p[P]=q.m==null||q.m>=1?b:b.map((v,i)=>lerp(q.a0?.[i]??0,v,ease(clamp(q.m))));return p[P]}},
/* u: 0 standing, 1 down on his haunches */sqt=(p,u,f=.07)=>{if(u<=.002){p.fl=null;return}const h=lerp(.86,.5,u),I=legTo(f*u,h-.055);p.fl={h,a:[I[0]+.06*u,I[0]-.06*u],k:[I[1]+.05*u,I[1]-.05*u],f:[I[0]-I[1],I[0]-I[1]],s:.03+.1*u}};
const headPos=p=>""")
# ---- the doctor at his table
r("/* the flask he pours from */if(q.p>0&&p.grip){const g=gp(p,.022),m=mul(T(g[0],g[1],g[2]),RY(p.yaw),RZ(1.9*q.p),T(0,-.13,0));draw(FLSK,'white',m,ONE,.2);if(q.p>.75){const o=xf(m,[0,.2,0]);for(let i=0;i<14;i++){const u=(i/14+tm*2.3)%1;draw(MS.cube,'white',mul(T(lerp(o[0],1.12,u),lerp(o[1],1.1,u*u),lerp(o[2],-.02,u)),Sc(.012,.028,.012)),[.62,.3,.6],.4)}}}",
"""/* the flask he pours from. It goes by its own weight, and his hand goes with it */{const F=q.fk||FK0,m=mul(T(F[0],F[1],F[2]),RZ(F[3]),T(0,-.03,0));draw(FLSK,'white',m,ONE,.2);if(q.fw>.02){const o=xf(m,[-.012,.208,0]);for(let i=0;i<16;i++){const u=(i/16+tm*2.1)%1,k=.0095*(.55+.45*q.fw);draw(MS.cube,'white',mul(T(lerp(o[0],1.12,1-(1-u)*(1-u)),lerp(o[1],1.09,u*u),lerp(o[2],-.02,u)),Sc(k,.03,k)),[.62,.3,.6],.4)}}}
/* and the spoon */{const a=q.sp||SP0[0],b=q.sq||SP0[1],d=norm(sub(b,a)),x=norm(cross([0,.01,1],d)),z=cross(x,d),L=hypot(...sub(b,a)),M=[x[0],x[1],x[2],0,-d[0],-d[1],-d[2],0,-z[0],-z[1],-z[2],0,...a,1];draw(MS.tube,'white',mul(M,Sc(.011,L/1.03,.011)),[.72,.7,.66],.12);draw(MS.ball,'white',mul(M,T(0,-L,0),Sc(.017,.024,.008)),[.72,.7,.66],.12)}""")
r("const SHAT=[.86,.76,.55],","const FK0=[1.4,1.075,.08,0],SP0=[[1.3,.985,.2],[1.5,.982,.27]],SHAT=[.86,.76,.55],")
cut("/* he pours */\nconst up=()=>reach(p,[1.0,1.42,.1]);","/* holds it up to the light */","""/* he pours. One hand on the jar so it doesn't walk off on him */
const Rh=onto(p,-1),Lh=onto(p,1),ra=()=>[...(p.aR||[.3,.6,.1]),0,0,0,0,0].slice(0,8),la=()=>[...(p.aL||[.3,.6,.1]),0,0,0,0,0].slice(0,8);p.snp=20;const jarL=(m=1,a0)=>Lh([1.035,1.05,.03],{o:.3,f:.42,wt:.1,m,a0});
{const a0=ra(),b0=la();await hold(.75,t=>{Rh([1.4,1.09,.1],{o:.3,f:.1+.42*clamp(t*3-2),m:t*1.15,a0,k:t>.7?1:0});jarL(t*1.1,b0)})}A.s('glass',.18,1.3);
/* where the flask is. It only tips once its mouth is over the jar */
let fk=[...FK0];const FL=()=>{q.fk=fk;const th=fk[3];Rh([fk[0]+.012,fk[1],fk[2]+.02],{o:.3+.34*th,f:.52,wt:-.62*th,wf:.1*th});jarL()},pourAt=th=>{const u=[-sin(th),cos(th)];return[1.135-u[0]*.178,1.262-u[1]*.178,-.02,th]};
await hold(.15,()=>FL());await hold(.8,t=>{const e=ease(t),b=pourAt(1.25);fk=FK0.map((v,i)=>lerp(v,b[i],i===3?ease(clamp(t*1.6-.6)):e));fk[1]+=.05*sin(e*PI);FL();p.hp=lerp(.42,.36,t)});
for(let i=0;i<10;i++)A.n(.2,.12,R(900,1700),R(300,600),'bandpass',.25+i*.2);await hold(2.5,t=>{const th=t<.16?lerp(1.25,1.72,ease(t/.16)):lerp(1.72,2.18,(t-.16)/.84);fk=pourAt(th);fk[1]+=.004*sin(tm*5);q.fw=clamp((t-.1)*9)*clamp((1-t)*14);q.b=t;q.f=.45*t;FL();p.lean=.12+.05*sin(t*PI);p.hr=.05*sin(t*PI)});q.fw=0;
await hold(.8,t=>{const e=ease(t),b=pourAt(2.18);fk=b.map((v,i)=>lerp(v,FK0[i],i===3?ease(clamp(t*1.5)):e));fk[1]+=.05*sin(e*PI);FL();p.hp=lerp(.36,.42,t);p.hr=0});q.fk=null;A.s('glass',.35,1.1);
/* picks up the spoon and stirs it */
const spn=(g,tp)=>{q.sp=g;q.sq=tp},pin=(g,m,a0)=>Rh([g[0],g[1]-.012,g[2]+.012],{o:.5,f:.74,pt:.25,wt:-1.05,wf:.42,m,a0}),gA=[1.345,.985,.215];{const a0=ra();await hold(.5,t=>{pin(gA,t*1.15,a0);jarL()})}
const stA=(a,h=0)=>[[1.15+.026*cos(a),1.275+h,.025+.022*sin(a)],[1.12+.036*cos(a),1.02+h,-.02+.034*sin(a)]];await hold(.75,t=>{const e=ease(t),[g,b]=stA(0,.17*(1-ease(clamp(t*2-1))));const g0=SP0[0].map((v,i)=>lerp(v,g[i],ease(clamp(t*1.7)))),b0=SP0[1].map((v,i)=>lerp(v,b[i],ease(clamp(t*1.7))));spn(g0,b0);pin(g0.map((v,i)=>lerp(v,b0[i],.1)));jarL()});
for(let i=0;i<6;i++)A.s('glass',.12,R(1.5,1.8),i*.42);await hold(2.6,t=>{const a=t*PI*2*3.5,[g,b]=stA(a);spn(g,b);pin(g.map((v,i)=>lerp(v,b[i],.1)));jarL();q.f=.45+.55*t;q.b=1;p.hp=.42+.02*sin(tm*3)});
/* taps it on the rim, twice, and lays it down */
for(let k=0;k<2;k++){await hold(.17,t=>{const[g,b]=stA(0,.13),w=.02*sin(t*PI);spn([g[0]+w,g[1],g[2]],[b[0]+w*1.8,b[1],b[2]]);pin(q.sp.map((v,i)=>lerp(v,q.sq[i],.1)));jarL()});A.s('glass',.2,1.9)}
{const[g,b]=stA(0,.13);await hold(.7,t=>{const e=ease(t),L=(x,y)=>x.map((v,i)=>lerp(v,y[i],e)+(i===1?.05*sin(t*PI):0));spn(L(g,SP0[0]),L(b,SP0[1]));pin(q.sp.map((v,i)=>lerp(v,q.sq[i],.1)));jarL()})}q.sp=q.sq=null;q.b=0;{const a0=la(),r0=ra();await hold(.35,t=>{p.aL=a0.map((v,i)=>lerp(v,[.12,.35,.12,0,0,0,.35,0][i],ease(t)));p.aR=r0.map((v,i)=>lerp(v,[.8,.9,.1,0,0,0,.3,0][i],ease(t)))})}
""")
# the chest: he gets down to it, one hand on the lid
cut("A.s('settle',.5);await hold(.8,t=>{q.l=ease(t);p.lean=.35*t;p.hp=.35*t});","/* and goes to the rack */","""{const LE=()=>{const L=mul(T(-.45,.4,1.97),RX(1.75*q.l));return xf(L,[-.2,.03,-.5])},b0=la();p.snp=18;/* down */await hold(.7,t=>{const e=ease(t);sqt(p,.85*e);p.lean=.42*e;p.hp=.25*e;Lh(LE(),{o:.35,f:.45,wt:-.6,m:clamp(t*1.6-.4),a0:b0,k:t>.8?1:0})});A.s('settle',.5);await hold(.75,t=>{q.l=ease(t);Lh(LE(),{o:.35+.3*t,f:.5,wt:-.6})});
const a1=ra();await hold(.65,t=>{Rh([-.45,.38,1.64],{o:.25,f:.24,m:t*1.1,a0:a1,k:0});Lh(LE(),{o:.65,f:.5,wt:-.6});p.lean=.42+.16*ease(t);p.hp=.25+.1*t});q.j=2;A.s('glass',.25,.9);{const a2=ra();await hold(.45,t=>{p.aR=a2.map((v,i)=>lerp(v,[.7,1.1,.15,0,0,0,.2,0][i],ease(t)));Lh(LE(),{o:.65,f:.5,wt:-.6});p.lean=.58-.16*ease(t)})}
await hold(.55,t=>{q.l=1-t*t;Lh(LE(),{o:.65-.3*t,f:.5,wt:-.6})});A.s('wood2',.8);/* and up, with a hand on his knee */{const a2=ra(),b2=la();await hold(.8,t=>{const e=ease(t);sqt(p,.85*(1-e));p.lean=.42*(1-e);p.hp=.35*(1-e);p.aR=a2.map((v,i)=>lerp(v,[.12,.3,.1,0,0,0,.35,0][i],e));p.aL=b2.map((v,i)=>lerp(v,[.1,.3,.1,0,0,0,.35,0][i],e))})}p.fl=null;p.aR=p.aL=null;p.snp=0;await hold(.4)}
""")
r("if(run!==me)return;await fade(1,.5);p.hat=null;p.htilt=0;S.lb=null;","if(run!==me)return;await fade(1,.5);p.fl=null;p.hat=null;p.htilt=0;S.lb=null;")
# ---- before the shootout
r("if(e>4&&T==='cel')return'It\\'s too quiet down here.';if(e>4&&A1)return e===5?'Somebody with a badge ought to know about this.':'He said to leave it alone.'}","if(e>4&&T==='cel')return e===5?'I shouldn\\'t face Sly alone.':'It\\'s too quiet down here.';if(e>4&&A1)return e===5?'I shouldn\\'t face Sly alone.':'Guess I\\'m on my own.'}")
r("S.tr?'The deputy ought to know about this.':'Somebody with a badge ought to know about this.']:['The deputy told me to leave it alone and stay out of the cellar. Mr. Sly\\'s down there.','He said to leave it alone.']","'I shouldn\\'t face Sly alone.']:['The deputy won\\'t come with me. He told me to stay out of the cellar. Mr. Sly\\'s down there.','Guess I\\'m on my own.']")
r("if(S.ev===5&&S.tr>0){await tellHale(p,q);await back(.4);cut(0);return}","if(S.ev===5&&S.tr>0){await tellHale(p,q);await back(.4);cut(0);if(S.ev===6){cap('Guess I\\'m on my own.',0,5);gW=goalNow();gN=32}return}")
# ---- things going through other things
# the rougarou sets the stone from beside it, not from inside the fence
r("Object.assign(ROU,{x:23.17,z:14.95});ROU.yaw=-PI/2;","Object.assign(ROU,{x:22.42,z:15.58});ROU.yaw=atan2(22.86-22.42,14.9-15.58);")
r("clA(WB,1,[q.x-.075,q.y+.79,q.z+.17],[-.35,-.5,-.8],.95,.35)","clA(WB,1,[q.x-.05,q.y+.86,q.z-.06],[.62,-.55,-.5],.5,.35)")
r("clA(WB,-1,[q.x-.075,q.y+.79,q.z-.17],[-.35,-.5,.8],.95,.35)","clA(WB,-1,[q.x+.06,q.y+.8,q.z+.2],[.5,-.6,-.6],.5,.35)")
# he steps out from in front of the chair as he gets up
r("p.pose='stand';p.y=lerp(-.1,.04,t);p.lean=.12*t;track(p,.2)()});await wait(.5);const a=[p.x,p.z]","p.pose='stand';p.y=lerp(-.1,.04,t);p.lean=.12*t+.3*sin(t*PI);const e=ease(clamp(t*1.5-.3));p.x=gx+.3*e*sin(p.yaw);p.z=gz+.3*e*cos(p.yaw);track(p,.2)()});await wait(.5);const a=[p.x,p.z]")
r("A.s('settle',.9,.8);p.look=null;tween(1.6,t=>p.hr=.22*(1-t));","A.s('settle',.9,.8);p.look=null;const gx=p.x,gz=p.z;tween(1.6,t=>p.hr=.22*(1-t));")
# the deputy's other hand lies on the floor
r("D.snp=11;const belly=()=>HWND(D);D.aL=[.1,.25,.25];","D.snp=11;const belly=()=>HWND(D);D.aL=[.42,.62,.4,0,0,0,.3,0];")
r("lean:-.06,hold:null,look:null,stare:0,walk:0,gape:0,mo:0,smile:0,bld:[1.25,.14,.105]});","lean:-.06,hold:null,look:null,stare:0,walk:0,gape:0,mo:0,smile:0,aL:[.42,.62,.4,0,0,0,.3,0],bld:[1.25,.14,.105]});")
# the doctor's hands start on the table
r("lens:0,smile:.2,ges:0});\nconst base={x:.12,","lens:0,smile:.2,ges:0});p.aR=[...rch(p,[1.37,1.02,.27],-1,.3),0,-1.2,.15,0];p.aL=[...rch(p,[1.02,1.02,.27],1,.3),0,-1.2,.15,0];\nconst base={x:.12,")
# the lady at the desk
s=s.replace("x:-1.6,z:-3.35,yaw:0","x:-1.6,z:-3.44,yaw:0")
# Nobody, sitting with the bandaged man
r("aR:[1.18,.62,.02,0,0,0,.8,0],aL:[.75,.9,-.1],stare:0});S.nc=1;","aR:[1.18,.62,.02,0,0,0,.8,0],aL:[.92,1.15,.02],stare:0});S.nc=1;")
r("draw(MS.shawl,'cloth',mul(t,Sc(p.w*(p.fat?1.04:1),1,p.fat?.88:.74)),k)","draw(MS.shawl,'cloth',mul(t,Sc(p.w*(p.fat?1.04:1.1),1,p.fat?.88:.84)),k)")
# hauled off you, he still wants you: one hand out, one at the arm across his chest
r("m.aR=[2.2,.5+.3*sin(tm*21),.5,0,0,0,.2];m.aL=[2.2,.5+.3*sin(tm*17),.5,0,0,0,.2];","m.aR=[1.55+.12*sin(tm*21),.25+.2*sin(tm*17),.18,0,0,0,.15];m.aL=[1.35+.12*sin(tm*17),.4+.2*sin(tm*19),.2,0,0,0,.2];")
r("m.aR=[2.1+.3*sin(tm*13),.4,.6,0,0,0,.1];m.aL=[2.1+.3*sin(tm*16),.4,.6,0,0,0,.1];","m.aR=[1.3+.3*sin(tm*13),.45+.2*sin(tm*9),.28,0,0,0,.15];m.aL=[.8+.12*sin(tm*16),1.75+.12*sin(tm*11),.06,-.5,0,0,.7];")
#@@MORE
open(p,'w').write(s);print('motion ok')
