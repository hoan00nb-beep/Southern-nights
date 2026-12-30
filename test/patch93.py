p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ============ sitting ON things. Seat tops, measured off the furniture: scene, x, z, height
r("const bodyM=p=>{if(!p.J)animate(p,0);","""const SEATS=[['sal',-7.05,-5.1,.488],['room',2.1,-1.72,.69],['sal',0,-3.42,.7],['sal',-4.6,.75,.488],['sal',5.9,-1.75,.488],['sal',-5.55,3.4,.488],['sal',2.6,.52,.488],['cel',-1.75,.55,.47],['cab',2.05,-1.15,.54],['cab',1.22,-.98,.44],['bsh',0,-2.28,.58]],
/* how high his hips ride, and how far his thighs slope down so his feet still find the floor */
seatOf=p=>{if(p.flo)return 0;for(const q of SEATS)if(q[0]===scn&&abs(q[1]-p.x)<.5&&abs(q[2]-p.z)<.5)return(q[3]-p.y)/p.h+.072;return 0},thighOf=(p,h)=>h?PI/2-Math.asin(clamp((h-.466+(p.y||0)/p.h)/.41,-.3,.92)):1.42;
const bodyM=p=>{if(!p.J)animate(p,0);""")
r("hip=lerp(.86,.5,J.k)-w*","sh_=J.k>.01?p.sh_=seatOf(p):0,hip=lerp(.86,sh_||.5,J.k)-w*")
r("const{r,hip,t,hd}=bodyM(p),w=p.w,J=p.J,k0=J.k,","const{r,hip,t,hd}=bodyM(p),w=p.w,J=p.J,k0=J.k,TH=thighOf(p,k0>.01?p.sh_:0),")
r("a=ik?I_[0]:lerp(wa,1.42,k0)+lift*1.5","a=ik?I_[0]:lerp(wa,TH,k0)+lift*1.5")
r("**2.4),-1.42,k0),A=","**2.4),-TH,k0),A=")
# ============ holding things IN the hand
# palm turns itself so whatever it's carrying hangs or lies right
r("H=mul(E,T(0,-.28,0),RY(s*wt),","WT=s<0&&(p.hold==='lantern'||p.hold==='cane')?-ease(clamp(E[9]/.42))*PI/2:wt,H=mul(E,T(0,-.28,0),RY(s*WT),")
r("p.grip=xf(H,[.035,-.11,0]);","p.HM=H;p.grip=xf(H,[p.f===rfHead?.034:.027,-.07,0]);")
i=s.index("if(p.hold==='lantern'){const L=mul(T(...xf(H,[0,-.1,0])),");j=s.index("if(p.hold==='cane'){",i)
s=s[:i]+"""if(p.hold==='lantern'){/* his fingers go round the handle and the lamp swings under it */const L=mul(T(...p.grip),RY(atan2(H[8],H[10])),RZ(calm?0:sin(tm*2.2)*.05+sin(p.ph)*.12*J.w),RX(calm?0:cos(p.ph)*.1*J.w),Sc(1.15),T(0,-.155,0));dr(MS.lan,'white',L);dr(MS.bail,'white',L);dr(MS.flame,'white',L,[1,.86,.5],1);p.lp=xf(L,[0,-.15,0])}if(p.hold==='snip'){const o=.1+(calm?0:.1*(1+sin(tm*9)));for(const q of[-1,1])dr(MS.snip,'white',mul(H,T(.022,-.078,0),RX(q*o),Sc(1,1,q)))}if(p.hold==='razor')dr(MS.razor,'white',mul(H,T(.027,-.069,0),RX(p.rt??.5),RZ(.12)));"""+s[j:]
r("const M=mul(T(...p.grip),RY(p.yaw),RX(p.ca||0));","const M=mul(T(...xf(H,[.062,-.052,0])),RY(p.yaw),RX(p.ca||0),T(0,-.085,0));")
r("lan:mk(g=>{","""bail:mk(g=>{const k=[.3,.26,.24];for(const z of[-1,1]){at(mul(T(0,-.05,z*.063),RX(z*-.17)),()=>g.box(0,0,0,.007,.2,.007,k));g.box(0,-.06,z*.063,.016,.026,.012,k)}at(mul(T(0,.155,-.042),RX(PI/2)),()=>g.lathe([[.001,0],[.011,.002],[.013,.042],[.011,.082],[.001,.084]],7,[.36,.22,.13]))}),
/* a barber's razor, open. Scales in the hand, blade out past the thumb */
razor:mk(g=>{const w=[.2,.1,.06],e=[.92,.95,1];for(const x of[-.0055,.0055]){g.box(x,-.0105,-.05,.004,.021,.085,w);g.box(x,-.0095,.012,.004,.018,.05,w)}for(const z of[-.08,-.02,.032])at(mul(T(0,0,z),RZ(PI/2)),()=>g.lathe([[.0035,-.0085],[.0035,.0085]],5,[.85,.7,.35]));g.box(0,-.004,.05,.004,.008,.045,[.7,.73,.78]);g.box(0,.0035,.125,.0065,.006,.125,[.62,.66,.72]);g.box(0,-.012,.125,.0035,.017,.125,e);g.box(0,-.0225,.124,.0016,.006,.12,[1,1,1])}),
snip:mk(g=>{const k=[.72,.74,.78];g.box(.0015,-.08,.006,.003,.12,.011,[.86,.88,.92]);g.box(.0015,-.012,.004,.004,.03,.009,k);for(let i=0;i<8;i++){const a=i/8*2*PI;at(mul(T(0,.022+cos(a)*.017,-.016+sin(a)*.014),RX(a)),()=>g.box(0,-.003,0,.005,.006,.013,k))}}),
lan:mk(g=>{""")
r("else if(p.hold==='snip')t[6]=.8;","else if(p.hold==='razor')t[6]=.95;else if(p.hold==='snip')t[6]=.8;")
r("md(G,'barrelh',-1.75,0,.55,.5,{s:[.72,.62,.72],","md(G,'barrel',-1.75,0,.55,.5,{s:[.7,.5,.7],")
r("tb(2.6,1.7);ch(","ch(-7.05,-5.1,PI/2);tb(2.6,1.7);ch(")
open(p,'w').write(s)
