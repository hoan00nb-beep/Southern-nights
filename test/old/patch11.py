p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("await say(n.name,'I remember. I remember who I am.');await camTo(.6,{fov:62})}cut(0);cap('Everybody in the room is looking at the hole.',0,5)}",
"""await say(n.name,'I remember.');A.drone(.25,2);await camTo(.5,{fov:58});await walkP(n,[[-6.3,-.95],[-3.1,-.7],[-2.75,3.7]],2.5,track(n,.14));n.yaw=atan2(cam.x-n.x,cam.z-n.z);await camTo(.35,{...aim(cam,headPos(n)),fov:46,sy:-.18});n.aR=[1.25,1.1,.05];await say(n.name,'What did you do? I gave that name away on purpose.');n.aR=null;const h=n.hy;await tween(.35,t=>n.hy=lerp(h,1.05,t));await wait(.7);await tween(.3,t=>n.hy=lerp(1.05,-.8,t));await wait(.45);await tween(.3,t=>n.hy=lerp(-.8,0,t));
await say(n.name,'I had your job once. He couldn\\'t find me as long as I was nobody. Now he can.');await say(n.name,'So you owe me. And you\\'re going to work it off.');S.debt=1;save();await camTo(.5,{fov:62,sy:0});walkP(n,[[-3.1,-.7],[-6.3,-.95],[-7.2,-1.6]],2).then(()=>{n.yaw=PI/2;n.home=[-7.2,-1.6,PI/2,'stand']})}cut(0);cap('You owe Nobody.',0,5)}""")
r("rump:0,nameK:0,","rump:0,debt:0,nameK:0,");r("rump:S.rump,","rump:S.rump,debt:S.debt,")
r("m.known=1;await say(m.name,m.t[tier]);","m.known=1;await say(m.name,S.debt&&m===MP[4]?'Not in here. Too many ears.':m.t[tier]);")
r("cap(tier===0?","cap(S.debt&&m===MP[4]?'':tier===0?")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
t=open('t16.py').read()
t=t.replace("await until(\"!!dl\",15); await shot('111'); await go(); await until(play)","await until(\"!!dl\",15); await shot('111'); await go(); await adv(2.5); await shot('112'); await until('!!dl',15); await adv(1.6); await shot('113'); await go(); await until('!!dl',9); await adv(1.5); await shot('114'); await go(); await until('!!dl',9); await adv(1.5); await shot('115'); await go(); await until(play); print('debt',await ev('S.debt'))")
open('t16.py','w').write(t)
