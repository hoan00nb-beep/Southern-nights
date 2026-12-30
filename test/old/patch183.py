# TONIGHT item 25: the cut wolf head falls with some weight now (arc, hit, one bounce, a roll, a rock, then it sits still and the eyes go out as before)
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("await tween(.7,t=>{S.rhd.x=lerp(H[0],11.35,t);S.rhd.z=lerp(H[2],15.55,t);S.rhd.y=lerp(H[1],.17,t)+1.0*sin(t*PI)*(1-t*.5);S.rhd.b=-t*7;p.aR=[lerp(1.5,.9,t),lerp(.12,.2,t),-.45,0,0,0,.95]},t=>t);A.n(.2,.6,240,50);",
    "/* up off the neck, over, and down. It lands like something with a skull in it */await tween(.62,t=>{S.rhd.x=lerp(H[0],11.16,t);S.rhd.z=lerp(H[2],15.42,t);S.rhd.y=lerp(H[1],.19,t*t)+.62*sin(min(1,t*1.25)*PI)*(1-t*.3);S.rhd.b=-9.2*t;S.rhd.c=.5*sin(t*PI);p.aR=[lerp(1.5,.9,t),lerp(.12,.2,t),-.45,0,0,0,.95]},t=>t);A.n(.16,.9,260,50);A.t(64,.22,.7,'sine',36);A.s('dirt2',.9);rumble(140,.6,.4);\n"
    "await tween(.3,t=>{S.rhd.x=lerp(11.16,11.35,t);S.rhd.z=lerp(15.42,15.55,t);S.rhd.y=.17+.2*sin(t*PI);S.rhd.b=-9.2-1.5*t;S.rhd.c=.25*(1-t)},t=>t);A.n(.1,.5,220,50);A.t(58,.14,.4,'sine',36);")
rep("shot(12.5,.34,16.45,[11.5,.24,15.65],44);await tween(.7,t=>{S.rhd.z=lerp(15.55,15.75,t);S.rhd.x=lerp(11.35,11.6,t);S.rhd.b=lerp(-7,-2.5*PI+.5*PI,t);S.rhd.a=lerp(PI/2,1.0,t);S.rhd.jaw=.8-.45*t});await wait(1);",
    "shot(12.5,.34,16.45,[11.5,.24,15.65],44);/* it rolls the last foot and a half, slower and slower, rocks once and sits */{let sc=0;await tween(1.15,t=>{const e=1-(1-t)*(1-t);S.rhd.z=lerp(15.55,15.75,e);S.rhd.x=lerp(11.35,11.6,e);S.rhd.b=lerp(-10.7,-4*PI,e);S.rhd.a=lerp(PI/2,1.0,e);S.rhd.jaw=.8-.3*e;if((sc+=dtNow)>.16&&t<.8){sc=0;A.n(.05,.2*(1-t),300,90)}},t=>t);await tween(.75,t=>{const k=(1-t)*(1-t);S.rhd.b=-4*PI-.2*sin(t*PI*3)*k;S.rhd.c=.1*sin(t*PI*2)*k;S.rhd.jaw=.5-.15*t},t=>t);S.rhd.b=-4*PI;S.rhd.c=0}await wait(.7);")
open(p,'w').write(s);print('p183 ok',len(s))
