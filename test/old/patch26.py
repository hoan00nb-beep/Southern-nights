p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("const GOLD=[.95,.74,.32],CC=","const CC=");r("const ONE=[1,1,1];","const ONE=[1,1,1],GOLD=[.95,.74,.32];")
# ---------- a heavy body, and how far its front sticks out at a given height
r("lan:mk(g=>{g.lathe([[.06,-.26]","""stout:mk(g=>g.soft([[.001,-.1],[.17,-.085],[.222,-.01],[.243,.1],[.24,.19],[.222,.3],[.205,.41],[.165,.505],[.1,.57],[.001,.6]],14,ONE,3)),
lan:mk(g=>{g.lathe([[.06,-.26]""")
r("const ACC={\n","""const FP=[[-.1,.05],[0,.2],[.1,.222],[.19,.22],[.3,.203],[.41,.186],[.505,.15],[.57,.11],[.7,.1]],FZ=(p,y)=>{if(!p.fat)return 0;for(let i=1;i<FP.length;i++)if(y<=FP[i][0]){const a=FP[i-1],b=FP[i];return max(0,lerp(a[1],b[1],clamp((y-a[0])/(b[0]-a[0])))-.112)}return 0};
const ACC={
""")
r("kerch:(p,t,hd,k)=>draw(MS.kerch,'cloth',t,k)","kerch:(p,t,hd,k)=>draw(MS.kerch,'cloth',p.fat?mul(t,Sc(1.12,1,1.38)):t,k)")
r("shawl:(p,t,hd,k)=>draw(MS.shawl,'cloth',mul(t,Sc(p.w,1,.74)),k)","shawl:(p,t,hd,k)=>draw(MS.shawl,'cloth',mul(t,Sc(p.w*(p.fat?1.04:1),1,p.fat?.88:.74)),k)")
r("mul(t,T(0,.525,.148),Sc(.026,.032,.012))","mul(t,T(0,.505,.152+FZ(p,.5)*.6),Sc(.026,.032,.012))");r("mul(t,T(0,.525,.157),Sc(.017,.022,.009))","mul(t,T(0,.505,.161+FZ(p,.5)*.6),Sc(.017,.022,.009))")
r("{CC(t,k,0,.0,.118,.24,.34,.02);for(const q of[-1,1]){CC(t,k,q*.1,.32,.112,.036,.23,.018,q*-.05);CC(t,k,q*.08,0,-.128,.036,.55,.014,q*-.06);draw(MS.ball,'white',mul(t,T(q*.095,.31,.134),Sc(.012)),GOLD)}CC(t,k.map(v=>v*.7),0,.17,.131,.1,.085,.006)}",
"{CC(t,k,0,-.03,.12+FZ(p,.12),.26,.22,.02);CC(t,k,0,.17,.12+FZ(p,.2),.25,.18,.02,0,-.1);for(const q of[-1,1]){CC(t,k,q*.1,.32,.116+FZ(p,.32),.036,.24,.018,q*-.05,p.fat?-.3:0);CC(t,k,q*.08,0,-.128-FZ(p,.2),.036,.55,.014,q*-.06,p.fat?.16:0);draw(MS.ball,'white',mul(t,T(q*.095,.32,.135+FZ(p,.31)),Sc(.013)),GOLD)}CC(t,k.map(v=>v*.7),0,.2,.133+FZ(p,.22),.1,.085,.006,0,-.1)}")
r("T(lerp(.0,.125,u),.175-.05*sin(u*PI),.128)","T(lerp(.0,.125,u),.175-.05*sin(u*PI),.128+FZ(p,.15))");r("mul(t,T(.125,.165,.128),Sc(.021,.021,.008))","mul(t,T(.125,.165,.128+FZ(p,.16)*.8),Sc(.021,.021,.008))")
r("mul(t,T(0,.545,.122),Sc(1.25))","mul(t,T(0,.545,.122+FZ(p,.53)),Sc(1.25))")
r("CC(t,k,.15,.2,.112,.115,.33,.022,0,-.06,'cloth');CC(t,k,.15,.22,-.13,.115,.3,.02);CC(t,k,.15,.5,-.01,.115,.03,.25);for(const y of[.225,.255])CC(t,[.62,.13,.1],.15,y,.126,.117,.012,.004)","const z=FZ(p,.34)*.7;CC(t,k,.15,.2,.116+z,.115,.33,.022,0,p.fat?-.24:-.06,'cloth');CC(t,k,.15,.22,-.13-z,.115,.3,.02);CC(t,k,.15,.5,-.01,.115,.03,.25);for(const y of[.225,.255])CC(t,[.62,.13,.1],.15,y,.13+z,.117,.012,.004)")
r("CC(t,k,-.09,.3,.122,.052,.035,.01,0,0,'white');for(let i=0;i<5;i++)CC(t,k,-.11+i*.01,.335,.122,.005,.025,.008,0,0,'white');CC(t,[.62,.62,.58],-.09,.24,.119,.085,.07,.008)","const z=FZ(p,.3)*.86;CC(t,k,-.09,.3,.122+z,.052,.035,.01,0,0,'white');for(let i=0;i<5;i++)CC(t,k,-.11+i*.01,.335,.122+z,.005,.025,.008,0,0,'white');CC(t,[.62,.62,.58],-.09,.24,.119+z,.085,.07,.008)")
r("const m=mul(t,T(.17*p.w,-.03,.09),RZ(","const m=mul(t,T(.17*p.w,-.03,.1+FZ(p,0)*.6),RZ(")
# torso, limbs
r("else{draw(MS.torso,'cloth',mul(t,Sc(w,1,1.1)),p.coat);draw(MS.cube,'cloth',mul(t,T(0,.06,.105),RX(-.02),Sc(.1*w,.46,.02)),p.shirt)}","else if(p.fat){draw(MS.stout,'cloth',mul(t,Sc(w,1,.9)),p.coat);for(let i=0;i<5;i++){const y=.02+i*.1;draw(MS.cube,'cloth',mul(t,T(0,y,.105+FZ(p,y+.05)),RX(i>2?-.3:i?-.05:.2),Sc(.1*w,.115,.02)),p.shirt)}}\nelse{draw(MS.torso,'cloth',mul(t,Sc(w,1,1.1)),p.coat);draw(MS.cube,'cloth',mul(t,T(0,.06,.105),RX(-.02),Sc(.1*w,.46,.02)),p.shirt)}")
r("draw(MS.tube,'cloth',mul(B,Sc(.112,.31,.12)),p.slv||p.coat);draw(MS.tube,'cloth',mul(E,Sc(.09,.28,.095)),p.glove||p.slv||p.coat);","const lm=p.limb||1;draw(MS.tube,'cloth',mul(B,Sc(.112*lm,.31,.12*lm)),p.slv||p.coat);draw(MS.tube,'cloth',mul(E,Sc(.09*lm,.28,.095*lm)),p.glove||p.slv||p.coat);")
r("mul(B,T(0,-.13,0),Sc(.124,.05,.132))","mul(B,T(0,-.13,0),Sc(.124*lm,.05,.132*lm))");r("mul(E,T(0,-.225,0),Sc(.1,.06,.105))","mul(E,T(0,-.225,0),Sc(.1*lm,.06,.105*lm))")
r("T(.09,.36,.13),RZ(.78)","T(.09,.36,.13+FZ(p,.36)),RZ(.78)")
# ---------- builds. h is height, w is width, hs keeps everybody's head about the same size
def ad(a,b): r(a,b)
ad("w:.88,stare:1,glove:","w:.86,h:1.05,hs:1.08,limb:.9,stare:1,glove:")
ad("hat:'bowl',hatc:[.24,.2,.17],","hat:'bowl',hatc:[.24,.2,.17],h:1.12,w:.86,hs:1.03,limb:.86,")
ad("hat:'slouch',hatc:[.2,.15,.11],acc:","hat:'slouch',hatc:[.2,.15,.11],h:.94,w:.9,hs:1.17,limb:.9,acc:")
ad("mourn:[.06,.05,.05],","mourn:[.06,.05,.05],h:1.07,w:.9,hs:1.06,limb:.9,")
ad("['brooch',[.5,.08,.09]]],w:.88","['brooch',[.5,.08,.09]]],h:.9,hs:1.21,fat:1,limb:1.12,w:1")
ad("['kerch',[.8,.74,.6]]],w:1.15","['kerch',[.8,.74,.6]]],h:.93,hs:1.19,fat:1,limb:1.24,w:1.14")
ad("['kerch',[.45,.1,.09]]],star:1","['kerch',[.45,.1,.09]]],h:1.08,w:1.04,hs:1.06,star:1")
ad("acc:[['stand',[.55,.53,.48]]],","acc:[['stand',[.55,.53,.48]]],h:1.1,w:.82,hs:1.05,limb:.84,")
ad("['comb',[.08,.06,.06]]],stare:1,wrap:1","['comb',[.08,.06,.06]]],h:.92,hs:1.2,fat:1,limb:1.16,w:1.06,stare:1,wrap:1")
r("Object.assign(n,{J:null,x:0,z:-13.1,y:0,h:1,","Object.assign(n,{J:null,x:0,z:-13.1,y:0,h:1.1,");r("n.h=lerp(1,.12,t)","n.h=lerp(1.1,.12,t)");r("n.h=1;n.tip=0;","n.h=1.1;n.tip=0;")
open(p,'w').write(s)
t=open('/home/claude/test/t29.py').read()
t=t.replace("'cuff','gring','pants'","'cuff','gring','pants','fat','limb'").replace("hold:null,h:1,","hold:null,").replace("fov:44","fov:46").replace("rec.pants=k.pants}","rec.pants=k.pants;rec.yaw=.35;cam.y=1.0}")
open('/home/claude/test/t29.py','w').write(t)
