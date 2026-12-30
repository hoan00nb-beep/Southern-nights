p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
i=s.index("/* the coat rack by the door */");j=s.index("/* windows, door */",i)
s=s[:i]+"""/* pegs in the corner behind you. His white coat's in front. Something darker is under it */
w.box(-3.35,1.72,3.33,1,.1,.05,[.5,.36,.24]);for(const x of[-3.7,-3.35,-3])w.box(x,1.74,3.27,.03,.03,.1,[.5,.36,.24]);
C.box(-3.42,.5,3.27,.4,1.18,.1,[.11,.09,.085],2);C.box(-3.66,.72,3.25,.1,.9,.1,[.11,.09,.085],2);at(mul(T(-3.43,1.5,3.24),RX(PI/2-.12)),()=>C.lathe([[.2,0],[.19,.02],[.12,.01],[.11,.09],[.001,.1]],12,[.12,.1,.09]));
C.box(-3.36,.72,3.15,.5,1,.12,[.96,.95,.9],2);C.box(-3.36,1.5,3.16,.4,.24,.11,[.96,.95,.9],2);for(const q of[-1,1])C.box(-3.36+q*.27,.86,3.15,.11,.78,.11,[.9,.89,.84],2);at(T(-2.95,0,3.2),()=>w.lathe([[.012,0],[.012,1.72]],5,[.36,.24,.16]));col(-4,-2.85,3,3.4);
"""+s[j:]
i=s.index(",{x:-3.3,z:2.7,r:1.7,l:()=>'Look at the coat'");j=s.index("')}",i);s=s[:i]+s[j+3:]
r("[.12,.62,.28],.4)}","[.13,.5,.26],.12)}")
open(p,'w').write(s)
