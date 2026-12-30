p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# the doctor takes the jar by its side, with his palm on it, and holds it out where the lamp can get at it
r("else if(q.j===1&&p.grip){const g=gp(p,.05);elxD(mul(T(g[0],g[1]+.02,g[2]),RY(p.yaw)),S.ec,null,.5,q.f)}","else if(q.j===1&&p.grip){const g=gp(p,.1),o=q.g0||[0,0,0],k=q.gk||0;elxD(mul(T(g[0]+o[0]*k,g[1]+o[1]*k,g[2]+o[2]*k),RY(p.yaw)),S.ec,null,.5,q.f)}")
i=s.index("q.j=1;A.s('glass',.3,1.25);{const a0=[...p.aR];await hold(.9,");j=s.index("/* puts it up */",i)
s=s[:i]+"""{const G=[0,0,0,.42,0],LK=(t,f)=>{const b=[...rch(p,t,-1,.2),0,0,f,0];b[4]=-.05;b[5]=-.45*f/.24;return b},a0=[...p.aR,0,0,0,0,0].slice(0,8),jr=[1.12,1.06,-.02];p.snp=22;
await hold(.55,t=>{const b=LK([1.215,1.07,.03],.05+.19*t);p.aR=a0.map((v,i)=>lerp(v,b[i],ease(t)));p.hp=lerp(.42,.36,t)});await hold(.18,()=>p.aR=LK([1.215,1.07,.03],.24));
{const g=p.HM?gp(p,.1):jr;q.g0=[jr[0]-g[0],jr[1]-g[1],jr[2]-g[2]];q.gk=1}q.j=1;A.s('glass',.3,1.25);const UP=t=>[lerp(1.215,1.6,t),lerp(1.07,1.5,t),lerp(.03,.2,t)-.05*sin(t*PI)];
await hold(1.25,t=>{const e=ease(t);p.aR=LK(UP(e),.24);q.gk=1-ease(clamp(t*2.2));p.hp=lerp(.36,-.02,e);p.hy=-.42*e;p.hr=-.05*e;p.lean=lerp(.12,.02,e)});
/* and turns it, to see what's in it */
await hold(1.7,t=>{const a=UP(1),w=sin(t*PI*2);p.aR=LK([a[0]+.012*w,a[1]+.012*sin(t*PI*3),a[2]],.24);p.hr=-.05-.09*sin(t*PI);p.hy=-.42});
const a1=[...p.aR];await hold(.7,t=>{const e=ease(t);p.aR=a1.map((v,i)=>lerp(v,[.62,1.0,.12,0,0,0,.3,0][i],e));p.hy=-.42*(1-e);p.hr=-.05*(1-e);p.hp=lerp(-.02,.1,e);p.lean=.02*(1-e)});p.snp=0}
"""+s[j:]
r("const b=reach(p,[-.45,.42,1.6]);p.lean=.35+.4*t;p.aR=a1.map((v,i)=>lerp(v,b[i],t))","const b=reach(p,[-.45,.42,1.6]);p.lean=.35+.4*t;p.aR=a1.map((v,i)=>lerp(v,b[i]??v,t))")
open(p,'w').write(s)
