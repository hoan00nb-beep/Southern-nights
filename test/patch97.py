p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r('<div id="fade"></div>','<div id="hbt"></div><div id="fade"></div>')
r("#fade{position:absolute;","#hbt{position:absolute;inset:0;pointer-events:none;opacity:0;background:radial-gradient(ellipse at center,rgba(90,4,4,0) 42%,rgba(120,8,8,.62) 100%)}\n#fade{position:absolute;")
r("/* ============ the title: nobody's in a hurry",open('/home/claude/test/mor.js').read()+"\n/* ============ the title: nobody's in a hurry")
# a hole in the floor behind his counter, where the crate was
i=s.index("/* a crate on the floor back there, packed with straw */");j=s.index("/* his apron, by the door, and a saucer */",i)
s=s[:i]+"""/* a hole in the floor back there, and a ladder going down it */
W.box(2.35,.003,-1.75,.78,.004,.78,[.012,.01,.012]);for(const e of[-1,1]){w.box(2.35+e*.42,0,-1.75,.07,.035,.92,[.3,.2,.13]);w.box(2.35,0,-1.75+e*.42,.9,.035,.07,[.3,.2,.13])}at(mul(T(2.35,-.05,-2.02),RX(-.12)),()=>{for(const e of[-1,1])w.box(e*.22,0,0,.055,.85,.05,[.52,.37,.24]);for(const y of[.2,.52])w.box(0,y,0,.42,.045,.04,[.5,.35,.22])});at(mul(T(2.8,.02,-1.75),RZ(-1.35)),()=>{w.box(0,0,0,.05,.8,.8,[.42,.3,.2],1);W.box(-.035,.62,0,.02,.03,.16,[.35,.33,.32])});col(1.95,2.95,-2.2,-1.33);
"""+s[j:]
i=s.index("{x:2.35,z:-1.6,y:.3,r:1.6,l:()=>'Look in the crate'");j=s.index("{x:1.85,z:-3.1,y:1.6",i)
s=s[:i]+"{x:2.35,z:-1.75,y:.3,r:1.5,l:()=>S.el===1?'Climb down':'Look down the ladder',f:()=>S.el===1?go('mor',0,5.35,PI,'I can\\'t see my own hands. I\\'ve got twelve matches.'):note(S.el>1?'I\\'m not going back down there.':'It goes down a long way. There\\'s no light.')},"+s[j:]
i=s.index("if(scn==='und'&&S.el===1)draw(ELXM");j=s.index(";if(scn==='cel'){if(catCel())",i)
s=s[:i]+"if(scn==='mor')morDraw()"+s[j:]
i=s.index("async function takeElx()");j=s.index("/* you know, and he can tell */",i);s=s[:i]+s[j:]
r("und:[[.62,.56,.52],[.42,.36,.34],[.055,.045,.045],.03],","und:[[.62,.56,.52],[.42,.36,.34],[.055,.045,.045],.03],mor:[[.018,.016,.02].map(v=>v+.13*morK()),[.008,.008,.01].map(v=>v+.07*morK()),[0,0,0],.05],")
r("if(scn==='lob')li.push([0,2.7,.6,6,","if(scn==='mor')morLi(li);if(scn==='lob')li.push([0,2.7,.6,6,")
r("else if(!town&&!S.seat&&!S.nt&&S.fill>.02)","else if(!town&&scn!=='mor'&&!S.seat&&!S.nt&&S.fill>.02)")
r("S.quiet=0;Object.assign(cam,{x,z,y:1.62+FL(x,z)","S.quiet=to==='mor'?1:0;if(to==='mor')morSet();Object.assign(cam,{x,z,y:1.62+FL(x,z)")
r("to==='out'?.15:.025;","to==='out'?.15:to==='mor'?.006:.025;")
r("to==='out'?.05:to==='town'?0:.06)","to==='out'?.05:to==='town'||to==='mor'?0:.06)")
r("cab:'under',pit:'under',","cab:'under',mor:'under',pit:'under',")
r("...(scn==='cel'?[MP[3]]:[])])])","...(scn==='cel'?[MP[3]]:[]),...(scn==='mor'?[UT]:[])])])")
r("function findUse(){near=null;","function findUse(){if(scn==='mor')return morUse();near=null;")
r("if(scn==='cel')pen(dt);","if(scn==='mor'){morAnim(dt);if(MO.hold&&MO.lit>0)MO.lit=max(MO.lit,1);if(mode==='play')morTick(dt)}if(MO.po!==(MO.po=scn==='mor'&&mode==='play'?MO.pul.toFixed(2):0))$('#hbt').style.opacity=MO.po;if(scn==='cel')pen(dt);")
r("S.yg?.52:S.chase?","S.yg?.52:scn==='mor'?1.95:S.chase?")
r("step(v=.12){if(v>.3)rumble(70,v*.7,0);const k=scn==='town'||scn==='out'?","step(v=.12){if(v>.3)rumble(70,v*.7,0);const k=scn==='town'||scn==='out'||scn==='mor'?")
r("if(scn==='sal'&&o.z<-4.7&&o.x>-3.6","if(scn==='mor')Object.assign(o,{x:0,z:5.35,yaw:PI});if(scn==='sal'&&o.z<-4.7&&o.x>-3.6")
r("name:['Nobody','He laughed the whole time.'],","name:['Nobody','He laughed the whole time.'],mort:['Dead','He already had you measured.'],")
r("['The doctor\\'s back window','There\\'s a light on around back.'","['Under the undertaker\\'s','The elixir\\'s down there in the dark. So is he.',{...DONE,doc:1,cutr:1,cel:1,door:4,el:1,cat:1},()=>go('und',1.35,-1.75,PI/2)],\n['The doctor\\'s back window','There\\'s a light on around back.'")
r("li.length=6;gl.uniform4fv(U.lp","li.length=6;gl.uniform4fv(U.lp")
# ---- the jar: any of three colors, new every game. The label's what counts
i=s.index("const ELXM=mk(");j=s.index("\n",i)
s=s[:i]+'''/* green, orange, purple or red, and it changes every game */const ELC=[[.3,.62,.3],[.86,.4,.09],[.4,.17,.56],[.66,.07,.06]],JARM=mk(g=>{g.lathe([[.001,-.15],[.085,-.15],[.095,-.13],[.095,.04]],12,[1,1,1]);g.lathe([[.095,.04],[.001,.042]],12,[1.35,1.35,1.35]);g.lathe([[.096,.04],[.094,.075],[.07,.1]],12,[.8,.8,.8])}),JARC=mk(g=>{g.lathe([[.078,.095],[.078,.135],[.001,.138]],12,[.42,.38,.33])}),JLB=[...Array(8)].map((_,n)=>mk(g=>{const N=6,A=.78,U=n%2*.5,V=(n>>1)*.25;for(let i=0;i<N;i++){const a=(i/N-.5)*2*A,b=((i+1)/N-.5)*2*A,P=(q,y)=>[sin(q)*.0975,y,cos(q)*.0975],u0=U+i/N*.5,u1=U+(i+1)/N*.5;g.quadUV(P(a,-.115),P(b,-.115),P(b,.015),P(a,.015),ONE,u0,V+.25,u1,V)}}));
const elxD=(M,c,n,em=0,mud=1)=>{const k=ELC[c||0];draw(JARM,'white',M,[.5,.26,.1].map((v,i)=>lerp(v,k[i],mud)),em);draw(JARC,'white',M,ONE,em);if(n!=null)draw(JLB[n],'jlab',M,ONE,em*.8)};'''+s[j:]
r("draw(ELXM,'white',T(1.12,1.06,-.02),t,.1+.35*q.f)","elxD(T(1.12,1.06,-.02),S.ec,null,.1+.35*q.f,q.f)")
r("draw(ELXM,'white',mul(T(g[0],g[1]+.02,g[2]),RY(p.yaw)),t,.5)","elxD(mul(T(g[0],g[1]+.02,g[2]),RY(p.yaw)),S.ec,null,.5,q.f)")
r("draw(ELXM,'white',T(-.45,.3,1.66),t,.4)","elxD(T(-.45,.3,1.66),S.ec,null,.4,q.f)")
r("S.show==='elx'?ELXM:","")
r("draw(S.show==='btn'?BUTM","if(S.show==='elx'||S.show==='jar'){const q=S.show==='jar'?S.sj:[S.ec,0];elxD(mul(M,Sc(.86)),q[0],q[1],.45);return}if(S.show==='lbl'){draw(LBQ,'jlab',M,ONE,.42);return}draw(S.show==='btn'?BUTM")
r("M=S.show==='elx'||S.show==='lbl'?","M=S.show==='elx'||S.show==='lbl'||S.show==='jar'?")
r("function showDraw(){","const LBQ=mk(g=>{for(const z of[.001,-.001])z>0?g.quadUV([-.15,-.095,z],[.15,-.095,z],[.15,.095,z],[-.15,.095,z],ONE,0,.25,.5,0):g.quad([.15,-.095,z],[-.15,-.095,z],[-.15,.095,z],[.15,.095,z],[.7,.64,.5],.01,.01)});\nfunction showDraw(){")
r("draw(LBLM,'white',mul(T(g.x,g.y,g.z)","draw(LBQ,'jlab',mul(T(g.x,g.y,g.z)")
r("'\"Abrams. One spoonful. No more than that.\"'","'\"Property of Dr. Abrams. One spoonful. No more than that.\"'")
r("money:20,sleight:1,","money:20,ec:floor(random()*4),sleight:1,")
r("const snap=()=>({money:S.money,","const snap=()=>({money:S.money,ec:S.ec,")
# a quad that shows one piece of a picture
i=s.index("const JARL_=0") if "const JARL_=0" in s else -1
open(p,'w').write(s)
