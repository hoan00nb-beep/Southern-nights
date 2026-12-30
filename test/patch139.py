p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)

# ---------- the hand at your door: only his fingers come round the edge, and then he pushes ----------
rep("""function doorHand(k){const P=T(lerp(2.16,1.965,k),1.52,2.735),H=mul(P,RZ(-PI/2+.28),Sc(1.25));draw(MS.tube,'fur',mul(P,T(.09,.02,.02),RX(-PI/2+.25),RZ(.12),Sc(.105,.6,.105)),SOCK);claw(H,1.35,.3)}""",
"""function doorHand(k){/* the door's own frame: x runs along it from the hinge, -z is your side. His knuckles sit on its edge */
const D=mul(T(.97,0,3),RY(S.yd)),E=xf(D,[1.055,1.52,-.02]),SH=[1.8,1.46,3.75],a=atan2(SH[0]-E[0],SH[2]-E[2]),L=hypot(SH[0]-E[0],SH[2]-E[2])/1.25,
/* the palm and the arm go straight back out through the gap, to where his shoulder is */
Hp=mul(T(...E),RY(a-PI/2),RZ(-PI/2),Sc(1.25));draw(MS.tube,'fur',mul(Hp,T(0,.14,0),Sc(.084,.14,.066)),SOCK);draw(MS.tube,'fur',mul(Hp,T(0,.14+L,0),Sc(.082,L,.086)),SOCK);
/* the fingers swing round the edge and lie flat on your side of it */
const Hf=mul(D,T(1.055,1.52,-.066),RY((1-k)*1.75),RZ(-PI/2+.2),Sc(1.25)),cu=.3+.25*clamp((S.yd-.2)*3);
for(let i=0;i<4;i++){const F1=mul(Hf,T(-.045+i*.03,0,0),RZ((i-1.5)*.14*1.35),RX(-cu*.5));draw(MS.tube,'white',mul(F1,Sc(.026,.105,.026)),SKN);const F2=mul(F1,T(0,-.1,0),RX(-cu));draw(MS.tube,'white',mul(F2,Sc(.022,.09,.022)),SKN);draw(CLW,'white',mul(F2,T(0,-.085,0),RX(-cu*.4)))}}""")
# he pushes it: the door comes in under his fingers before he does
rep("""S.dh=.01;await tween(.12,t=>S.dh=max(.01,t));await wait(.95);A.n(.3,1,2600,100);A.t(70,.4,.9,'square',30);S.dh=0;ROU.hide=0;""",
"""S.dh=.01;await tween(.22,t=>S.dh=max(.01,ease(t)));await wait(.85);A.s('door2',.6,.8);await tween(.55,t=>S.yd=lerp(.2,.62,t*t));A.n(.3,1,2600,100);A.t(70,.4,.9,'square',30);S.dh=0;ROU.hide=0;""")
rep("S.yd=lerp(.2,1.75,t);ROU.z=lerp(4.3,3.75,t);ROU.jaw=t*.7","S.yd=lerp(.62,1.75,t);ROU.z=lerp(4.3,3.75,t);ROU.jaw=t*.7")
s=s.replace('#@@MORE','#@@MORE')
open(p,'w').write(s);print('p139 ok')
