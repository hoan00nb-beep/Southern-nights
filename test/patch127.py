p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- your own legs, when he drags you: trousers, a knee, a calf, boots
i=s.index("function dragDraw(){");j=s.index("\nfunction pitDraw",i)
s=s[:i]+"""const LTH=mk(g=>g.soft([[.001,.04],[.09,.01],[.098,-.14],[.09,-.38],[.074,-.64],[.063,-.84],[.066,-.95],[.057,-1.04],[.001,-1.06]],16,ONE,1.4)),
LCF=mk(g=>{g.soft([[.001,.09],[.05,.075],[.064,.01],[.06,-.1],[.068,-.27],[.066,-.4],[.054,-.6],[.047,-.78],[.05,-.86],[.055,-.9],[.05,-.915],[.001,-.91]],16,ONE,1.4);/* the back of a calf isn't flat */for(let i=0;i<g.v.length;i+=11){const y=g.v[i+1],q=exp(-(((y+.32)/.2)**2));if(g.v[i+2]<0)g.v[i+2]*=1+.38*q}/* where the cloth bunches */for(const[y,w,a]of[[-.02,.066,.2],[-.055,.064,-.25],[-.8,.052,.2],[-.845,.053,-.15]])at(mul(T(0,y,0),RZ(a),RX(a*.7)),()=>g.soft([[w-.004,-.012],[w+.004,0],[w-.004,.012]],14,[.86,.86,.86],1))}),
LBT=mk(g=>{g.soft([[.05,.17],[.054,.165],[.051,.1],[.046,.03],[.05,-.03]],14,ONE,1);g.soft([[.055,.155],[.056,.165],[.055,.175]],14,[.7,.7,.7],1)});
/* hip to knee to ankle, and the boot sits square on the end of it */
function manLeg(hp,kn,an,tw,P,B){const M=(a,b)=>{const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=hypot(...d);return[mul(T(...a),RY(atan2(d[0],d[2])),RX(-PI/2-asin2(d[1]/l))),l]},[A,la]=M(hp,kn),[K,lk]=M(kn,an);draw(LTH,'twill',mul(A,Sc(1,la,1.06)),P);draw(MS.ball,'twill',mul(K,T(0,.0,.012),Sc(.062,.066,.062)),P);draw(LCF,'twill',mul(K,Sc(1,lk,1)),P);const F=mul(K,T(0,-lk-.03,.004),RY(tw),RX(.22));draw(LBT,'leath',F,B);draw(MS.shoe,'leath',mul(F,T(0,-.03,.012),Sc(1.16,1.12,1.12)),B)}
function dragDraw(){const h=rider.handL||[rider.x-.5,.7,rider.z],P=[.36,.3,.27],B=[.27,.17,.12],f=[h[0]+.03,h[1]-.02,h[2]],k=[lerp(cam.x+.6,f[0],.5),.55,lerp(cam.z,f[2],.55)];manLeg([cam.x+.55,.17,cam.z-.08],k,f,.1,P,B);
const u=sin(tm*5)*.02,z=cam.z+.26;manLeg([cam.x+.55,.15,cam.z+.13],[cam.x+1.0,.3+u,z],[cam.x+1.4,.1,z+.07],-.45,P,B)}"""+s[j:]
r("conf:1,fin:1},()=>go('room',-2,2.2,PI-.5).then(()=>report())]","conf:1,fin:1,fc:1},()=>go('room',-2,2.2,PI-.5).then(()=>report())]")
open(p,'w').write(s)
s=open(p).read()
r("P=[.36,.3,.27],B=[.27,.17,.12],f=","P=[.31,.27,.29],B=[.3,.18,.12],f=")
r("k=[lerp(cam.x+.6,f[0],.5),.55,lerp(cam.z,f[2],.55)]","k=[lerp(cam.x+.6,f[0],.47),.62,lerp(cam.z,f[2],.5)+.05]")
r("manLeg([cam.x+.55,.15,cam.z+.13],[cam.x+1.0,.3+u,z],[cam.x+1.4,.1,z+.07],-.45,P,B)}","manLeg([cam.x+.55,.15,cam.z+.13],[cam.x+1.03,.17+u,z+.05],[cam.x+1.7,.11,z+.12],-.4,P,B)}")
# --- Oscar's bandage: strips, going round and round, not a white block
r("if(p.wrap&&s>0)dr(MS.limb,'cloth',mul(H,T(0,.03,0),Sc(.078,.12,.1)),[.95,.92,.85]);","if(p.wrap&&s>0)draw(WRAP,'linen',H);")
r("const LTH=mk(","""const WRAP=mk(g=>{const K=[[.86,.74,.5],[.7,.58,.37],[.8,.67,.44]];for(let i=0;i<9;i++){const y=.075-i*.0215,q=i<3?[.049,.05]:i<4?[.046,.05]:[.045,.055],e=.0015*(i%3);at(mul(T(0,y,0),RZ((i%2?1:-1)*(.14+.05*(i%3))),RX((i%3-1)*.1),Sc(q[0]+e,1,q[1]+e)),()=>g.soft([[.93,-.0145],[1.03,-.012],[1.05,0],[1.02,.0125],[.93,.0145]],16,K[i%3],1))}
/* it came through */for(const[y,z,a,c]of[[-.028,.004,.02,[.42,.07,.05]],[-.045,.018,.012,[.5,.1,.07]],[-.02,-.012,.01,[.5,.12,.08]]])for(const e of[-1,1])at(mul(T(e*.0485,y,z),Sc(.0035,a,a*.9)),()=>g.lathe(sph(8,5),8,c));
/* and the end of it hangs loose */for(const[x,z,l,a]of[[.03,.045,.12,.25],[.012,.052,.085,-.2]])at(mul(T(x,.055,z),RZ(a),RX(-.22)),()=>{for(let i=0;i<4;i++){const y0=-l*i/4,y1=-l*(i+1)/4,w=.011,o=v=>.007*sin(v*60);g.quad([-w,y1,o(y1)],[w,y1,o(y1)],[w,y0,o(y0)],[-w,y0,o(y0)],K[i%2?0:2]);}})});
const LTH=mk(""")
open(p,'w').write(s)
