# TONIGHT item 30: a few more words at the grave in the good ending (stand-ins). Emmett and Oscar each own up to what you didn't tell the Judge, and the last line is the name of the town.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep(r"""await O('That\'s the only thing that\'ll hold him. A grave with his own name on it.');await wait(.6);
await fade(1,2);""",
r"""/* he's on his feet by now: look up at him */await camTo(.6,{...aim(cam,[22.45,1.32,15.25])});await O('That\'s the only thing that\'ll hold him. A grave with his own name on it.');await wait(.8);
/* what you didn't tell him */
{const E=()=>{const h=headPos(n);shot(19.75,1.42,15.75,[h[0],h[1]-.04,h[2]],30)},B=()=>shot(19.75,1.35,15.75,[ROU.x+sin(ROU.yaw)*.5,1.6,ROU.z+cos(ROU.yaw)*.5],34),y0=n.yaw,y1=atan2(19.75-n.x,15.75-n.z);n.stare=1;n.look=null;E();await tween(.7,t=>{n.yaw=y0+angd(y0,y1)*t;n.lean=.1-.06*t;E()});await wait(.3);await say(n.name,'He asked you about me.');B();await wait(.4);await O('And me.');E();await wait(.4);await say(n.name,'You could have said.');B();await wait(.5);await O('Most would have.');await wait(.7);await tween(.5,t=>ROU.jaw=.12+.1*sin(t*PI));await O('Town\'s called Mercy. You\'re the first one to read the sign.');await wait(.8)}
await fade(1,2);""")
open(p,'w').write(s);print('p189 ok',len(s))
