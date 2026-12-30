p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- the closet: doors reach the floor, the clothes are always in there
r("const M=mul(T(2.4,1.09,1.25+e*.49),RY(e*S.wd*1.85));draw(MS.cube,'wood',mul(M,T(-.02,0,-e*.245)","const M=mul(T(2.4,.1,1.25+e*.49),RY(e*S.wd*1.85));draw(MS.cube,'wood',mul(M,T(-.02,0,-e*.245)")
r("draw(MS.ball,'white',mul(M,T(-.055,0,-e*.43),Sc(.022)),[.7,.55,.28],.1)}","draw(MS.ball,'white',mul(M,T(-.055,.96,-e*.43),Sc(.022)),[.7,.55,.28],.1)}")
r("if(S.wd>.02&&S.rc<1){const t=S.rc,M=","if(!(S.rc>=1)){const t=S.rc||0,M=")
r("(S.wd>0?[[1.2,1.9,.9,3.1,1.05*fl,.78*fl,.45*fl]]:[])","(S.wd>0?[[1.2,1.9,.9,3.1,...[1.05,.78,.45].map(v=>v*fl*min(1,S.wd*1.4))]]:[])")
# --- Nobody: at the end of the bar, not nose to the wall
r("for(const[x,z]of[[-7.9,-2],[7.9,-3],[7.9,3.5]])at(T(x,2.1,z),()=>w.box(0,0,0,.08,1,.8,[.2,.12,.08]));});","at(T(-3.4,1.14,-4.72),()=>G('white').lathe([[.03,0],[.036,.085],[.032,.085],[.028,.07],[.001,.07]],8,[.62,.5,.3]))});")
r("home:[-7.45,-1.6,-PI/2,'stand']","home:[...NHM]")
r("const MP=MK.map(","const MP=MK.map(",1)
i=s.index("const KN=[");s=s[:i]+"const NHM=[-4.12,-4.4,PI/2,'stand'];\n"+s[i:]
r("n.home=[-7.2,-1.6,PI/2,'stand']","n.home=[...NHM]",5)
r("[[-3.1,-.7],[-6.3,-.95],[-7.2,-1.6]]","[[-3.1,-.7],[-4.1,-2.9],[NHM[0],NHM[1]]]",4)
r("await walkP(n,[[-6.3,-.95],[-3.1,-.7],[-2.75,3.7]],2.5","await walkP(n,[[-4.1,-2.9],[-3.1,-.7],[-2.75,3.7]],2.5")
r("n.stare=0;n.look=null;n.yaw=-PI/2;","n.stare=0;n.look=null;n.yaw=PI/2;")
r("{x:-7.4,z:-1.6,r:1.9,l:()=>'Look where he was standing'","{x:NHM[0],z:NHM[1],r:1.9,l:()=>'Look where he was standing'")
r("else if(n.walk>0)n.scr=0}if(S.hz===1","else if(n.walk>0)n.scr=0;/* a hand on the bar */if(mode==='play'&&!n.hide&&n!==S.mark&&!(n.walk>0)&&n.HM&&hypot(n.x-NHM[0],n.z-NHM[1])<.06&&abs(n.yaw-NHM[2])<.2){n.aL=rch(n,[-3.52,1.2,-4.52],1);n.rst=1}else if(n.rst){n.aL=null;n.rst=0}}if(S.hz===1")
r("if(on){if(mode==='play')ckpt();mode='cut';","if(on){if(mode==='play')ckpt();if(MP[4].rst){MP[4].aL=null;MP[4].rst=0}mode='cut';")
open(p,'w').write(s)
s=open(p).read()
r("draw(MS.cube,'wood',mul(T(1.22,.22,-.98),RY(.2)","draw(MS.cube,'wood',mul(T(1.22,0,-.98),RY(.2)")
open(p,'w').write(s)
