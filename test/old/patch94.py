p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# round things: sit against the palm by their own thickness; whoever is carrying closes his hand
r("const SEATS=[","""const gp=(p,r)=>p.HM?xf(p.HM,[.012+r,-.072,0]):p.grip,carry=p=>p===real&&S.bt?.72:p===real&&p.tin?.8:p===MP[4]&&S.cup?.68:p===rider&&S.rzr===2?.95:p===kell&&S.lab?(S.lab.p>0||S.lab.j===1?.66:S.lab.h===1?.85:0):0;
const SEATS=[""")
r("const cx=p['c'+s];","if(s==='R'){const q=carry(p);if(q)t[6]=q}const cx=p['c'+s];")
r("function pourDraw(){const g=real.grip;if(!g)return;","function pourDraw(){if(!real.grip)return;const g=gp(real,.045);")
r("draw(ELXM,'white',mul(T(p.grip[0],p.grip[1]+.06,p.grip[2]),RY(p.yaw)),t,.5);","{const g=gp(p,.05);draw(ELXM,'white',mul(T(g[0],g[1]+.02,g[2]),RY(p.yaw)),t,.5)}")
r("if(q.p>0&&p.grip){const g=p.grip,m=mul(T(g[0],g[1],g[2]),RY(p.yaw),RZ(1.9*q.p));","if(q.p>0&&p.grip){const g=gp(p,.022),m=mul(T(g[0],g[1],g[2]),RY(p.yaw),RZ(1.9*q.p),T(0,-.13,0));")
r("mul(T(p.grip[0],p.grip[1]-.02,p.grip[2]),RY(p.yaw),RX(-.25)),SHAT)","mul(T(...p.grip),RY(p.yaw),RX(.15),T(0,-.02,.2)),SHAT)")
r("if(S.cup&&n.grip)draw(CUPM,'white',T(n.grip[0],n.grip[1]-.03,n.grip[2]))","if(S.cup&&n.grip){const g=gp(n,.036);draw(CUPM,'white',T(g[0],g[1]-.04,g[2]))}")
r("GL.h?mul(T(...rider.grip),RX((GL.tip||0)*1.25),T(0,-.03,0))","GL.h?mul(T(...gp(rider,.046)),RX((GL.tip||0)*1.25),T(0,-.03,0))")
# the razor, everywhere it shows up
i=s.index("if(S.rzr===1&&osc.grip){");j=s.index("/* the hole filling up */",i);s=s[:i]+s[j:]
i=s.index("if(S.rzg||S.rzr===2&&rider.grip){");j=s.index("if(S.stn){",i)
s=s[:i]+"if(S.rzr===2&&rider.HM)draw(MS.razor,'white',mul(rider.HM,T(.03,-.07,0),RX(rider.rt??1),RZ(.12),Sc(1.35)),ONE,.12);else if(S.rzg)draw(MS.razor,'white',mul(T(...S.rzg),RY(.7),RZ(PI/2)),ONE,.12);\n"+s[j:]
i=s.index("const m=mul(T(.55,1.035,-3.83),RY(.4));");j=s.index("}",i)
s=s[:i]+"draw(MS.razor,'white',mul(T(.55,1.04,-3.83),RY(2),RZ(PI/2)),ONE,.15)"+s[j:]
# Oscar: hanging by his leg and pointed at the ground, then up to his palm
i=s.index("S.rzr=1;A.n(.12,.3,5200,2600,'highpass');");j=s.index("S.blp=osc.handL?",i)
s=s[:i]+"""S.rzr=1;osc.hold='razor';osc.rt=1;osc.aR=[.12,.26,.3];A.n(.12,.3,5200,2600,'highpass');A.t(2600,.5,.05,'sine',2650);{const h=oh();await camTo(1.1,{...aim(cam,[h[0],h[1]-.62,h[2]]),fov:F(50)})}await wait(.4);await O('It was nice and quiet in there.');await wait(.4);{const h=oh();void camTo(1.2,{...aim(cam,[h[0],h[1]-.3,h[2]]),fov:F(42)})}await tween(1.1,t=>{osc.aR=OZR.map((v,i)=>lerp([.12,.26,.3][i]||0,v,t));osc.aL=OZL.map((v,i)=>lerp(0,v,t));osc.rt=lerp(1,.1,t);osc.hp=.25*t});await wait(.4);await O('I\\'m the rougarou.');await wait(.4);A.n(.14,1,7200,2200,'highpass');A.n(.2,.4,900,300);await tween(.16,t=>{osc.aR=OZR.map((v,i)=>i===2?v+.42*t:i===0?v+.06*t:v)});"""+s[j:]
r("await wait(.9);S.rzr=0;A.s('glass',.3,.7);","await wait(.9);S.rzr=0;osc.hold=null;A.s('glass',.3,.7);")
r("const gp=(p,r)=>","const OZR=[.62,1.5,-.1,-.75,0,-1.3,1,0],OZL=[.55,1.25,-.02,-.3,-.1,1.25,.05,0],gp=(p,r)=>")
# ============ the graveyard: both things you can do there start from the same spot, just inside the gate
r("{x:14.5,z:14.8,y:.5,r:1.9,l:()=>'Hide and watch the gate',on:()=>S.sct===1&&!S.tl&&!S.debt&&!S.cab&&S.nm!==1&&pl.x>12.4,f:stakeout},{x:15.4,z:17.55,y:.6,r:2.1,l:()=>'Lay out the pennies and wait',on:()=>S.rz&&!S.ros,f:watch}",
"{x:14.5,z:14.8,y:.5,r:2.1,get any(){return pl.x>13.2},l:()=>canPny()?canStk()?'Hide in the graveyard':'Lay out the pennies and wait':'Hide and watch the gate',on:()=>(canStk()||canPny())&&pl.x>12.2,f:async()=>{if(canPny()&&canStk()){const me=run;cut(1);const c=await say('','I\\'ve got two reasons to be out here.',['Lay out the pennies for Oscar','Watch for Nobody']);if(run!==me)return;return c?stakeout():watch()}return canPny()?watch():stakeout()}},{x:15.4,z:17.55,y:.6,r:2.1,l:()=>'Lay out the pennies and wait',on:canPny,f:watch}")
r("const yardOpen=","const canPny=()=>S.rz&&!S.ros,canStk=()=>S.sct===1&&!S.tl&&!S.debt&&!S.cab&&S.nm!==1;const yardOpen=")
r("const c=(dx*f[0]+dz*f[1])/(d||1);if(c>b)","const c=u.any&&d<u.r?max(.7,(dx*f[0]+dz*f[1])/(d||1)):(dx*f[0]+dz*f[1])/(d||1);if(c>b)")
open(p,'w').write(s)
