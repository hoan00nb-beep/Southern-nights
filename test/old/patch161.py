# v1.14 (Noah, 29 Dec, the rest of the playtest list): drinking that looks like drinking, the stray gold knob on the undertaker's door,
# and the judge no longer throws you at a wall before the grave.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 10. the undertaker's door: its knob was part of the wall, so it hung in the doorway when the door swung open
rep("G('white').box(.36,1.25,.14,.06,.06,.06,[1.6,1.3,.7])}","o.nk||G('white').box(.36,1.25,.14,.06,.06,.06,[1.6,1.3,.7])}")
rep("bld(13.5,9,-PI/2,7,3.3,[.3,.25,.26],{win:[-2.1,2.1],dead:1});","bld(13.5,9,-PI/2,7,3.3,[.3,.25,.26],{win:[-2.1,2.1],dead:1,nk:1});")
rep("if(S.ud>0){draw(MS.cube,'white',mul(T(13.385,.3,9),Sc(.012,2.06,.96)),[0,0,0],1);","if(!(S.ud>0))draw(MS.cube,'white',mul(T(13.36,1.25,8.64),Sc(.06,.06,.06)),[1.6,1.3,.7]);if(S.ud>0){draw(MS.cube,'white',mul(T(13.385,.3,9),Sc(.012,2.06,.96)),[0,0,0],1);")
rep("draw(MS.cube,'white',mul(m,T(-.05,.95,-.85),Sc(.06,.06,.06)),[.8,.62,.32])}drift()}","draw(MS.cube,'white',mul(m,T(-.05,.95,-.85),Sc(.06,.06,.06)),[1.6,1.3,.7])}drift()}")
# 12. the judge and the grave: he lifts you and it goes dark. No throw, no wall
a=s.index("const x0=cam.x,z0=cam.z,d=hypot(cam.x-p.x,cam.z-p.z)||1,ux=(cam.x-p.x)/d");b=s.index("$('#fade').style.opacity=1;A.n(.4,.9,300,60);A.drone(0,.1);await wait(2.2);}",a)
assert 0<b-a<900,(a,b)
s=s[:a]+"/* he doesn't throw you. He just doesn't put you down, and the room goes */await tween(1.5,t=>{$('#fade').style.opacity=t;cam.roll=calm?0:.03*sin(tm*9)*(1-t);p.aL=[2.35,.12,-.12,0,.2,0,1]});cam.roll=0} "+s[b:]
rep("$('#fade').style.opacity=1;A.n(.4,.9,300,60);A.drone(0,.1);await wait(2.2);}","$('#fade').style.opacity=1;if(!thr)A.n(.4,.9,300,60);A.drone(0,.1);await wait(2.2);}")
rep("cam.y=y0+.95*e;cam.pitch=lerp(p0,-.42,e);cam.roll=calm?0:.05*sin(tm*17)*e;","cam.y=y0+.95*e;cam.pitch=lerp(p0,-.42,e);cam.roll=calm?0:.02*sin(tm*9)*e;")
# 9. drinking. The hand travels to the mouth along a line, elbow out and down, the head tips a little, and there is something in the hand
rep("function amb2Draw(li){","""/* the arm that brings a drink to the mouth: k 0..1 from where the hand was to just under the lips */
function sipArm(p,k,from){const b=bodyM(p),m=xf(b.hd,[-.02,-.095,.19]),a=from||xf(b.t,[-.2,.1,.26]),e=ease(clamp(k)),q=[lerp(a[0],m[0],e),lerp(a[1],m[1],e)+.04*sin(e*PI),lerp(a[2],m[2],e)],r=rch(p,q,-1,lerp(.2,.38,e));return[r[0],r[1],r[2],r[3],0,-.35*e,.8,0]}
async function sip(p,o={}){const from=p.hand?[...p.hand]:null,h0=p.hp||0,tr=o.track||(()=>{});p.sipB=o.bottle?1:2;p.sipT=0;
await tween(o.up||.95,t=>{p.aR=sipArm(p,t,from);tr()});await tween(.75,t=>{p.aR=sipArm(p,1,from);p.sipT=sin(min(1,t*1.5)*PI/2);p.hp=h0-.2*p.sipT;tr()});if(o.gulp!==0)A.gulp();await wait(.25);
await tween(.4,t=>{p.aR=sipArm(p,1,from);p.sipT=1-t;p.hp=h0-.2*(1-t);tr()});await tween(o.down||.8,t=>{p.aR=sipArm(p,1-t,from);tr()});p.sipB=0;p.hp=h0;p.aR=null}
function amb2Draw(li){
/* what is in the hand of somebody drinking */{const n=MP[4];if(n&&n.sipB&&n.grip&&!n.hide)draw(BOTM,'white',mul(T(n.grip[0],n.grip[1]-.03,n.grip[2]),RY(n.yaw),RX(-(.15+1.25*(n.sipT||0))),Sc(.8)),ONE,.2)}""")
a=s.index("const lip=()=>reach(n,xf(bodyM(n).hd,[-.03,-.2,.16]));");b=s.index("n.aR=null;await wait(1.2);",a)
assert 0<b-a<700,(a,b)
s=s[:a]+"await sip(n,{bottle:1,track:track(n,.12)});"+s[b:]
# the judge, dancing with his glass: the same reach, and his head only tips a little
rep("const lip=()=>reach(p,xf(bodyM(p).hd,[-.03,-.15,.17])).slice(0,3),D=S.jd;","const lip=()=>{const r=rch(p,xf(bodyM(p).hd,[-.02,-.13,.18]),-1,.4);return[r[0],r[1],r[2],r[3]]},D=S.jd;")
rep("p.aR=p.aR.map((v,i)=>i<3?lerp(v,b[i],D.g):v*(1-D.g));","p.aR=p.aR.map((v,i)=>i<4?lerp(v,b[i],D.g):i===6?lerp(v,.8,D.g):v*(1-D.g));p.y*=1-.7*D.g;")
rep("p.hp=lerp(p.hp,-.42,D.t||0);","p.hp=lerp(p.hp,-.24,D.t||0);")
open(p,'w').write(s);print('p161 ok',len(s))
