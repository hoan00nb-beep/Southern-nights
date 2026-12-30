p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("function split(q,k){","function ripDraw(q,k){");r("{split(p,S.sp);continue}","{ripDraw(p,S.sp);continue}")
# the quiet after: Nobody gets himself back
r("await fade(0,2.4);cut(0);cap('Everybody heard it.',0,5)}","""await fade(0,2.4);await wait(1.8);const n=MP[4];if(n!==S.mark&&!n.hide){n.stare=0;n.look=null;n.yaw=-PI/2;await camTo(1.8,{...aim(cam,headPos(n)),fov:34});A.t(196,2.4,.09,'sine',196);A.t(294,2.4,.06,'sine',294,.5);await wait(.5);const y0=n.yaw,y1=atan2(cam.x-n.x,cam.z-n.z);await tween(2.2,t=>{n.yaw=y0+angd(y0,y1)*t;track(n,.1)()});n.stare=1;n.home=[n.x,n.z,n.yaw,'stand'];await wait(.6);await say(n.name,'I remember. I remember who I am.');await camTo(.6,{fov:62})}cut(0);cap('Everybody in the room is looking at the hole.',0,5)}""")
# the judge's name is a loaded gun
r("['He\\'s just a man','He\\'s the rugaroo','I need more time']);if(i===2){","['He\\'s just a man','He\\'s the rugaroo','I need more time',...(S.jn?['Say his name']:[])]);if(i===3){await wait(.5);await say('','\"'+JNAME+'.\"');A.drone(0,.03);const s0=rider.smile;await tween(1.6,t=>{rider.smile=lerp(s0,0,t);track(rider,.2)()});await wait(1.4);await say(rider.name,'Who told you that?');cam.sy=0;swallow('said',{open:1.7,lean0:0,lean:.3,roll:.35});return}if(i===2){")
r("name:['Nobody','He took your name.'],","name:['Nobody','He took your name.'],said:['Swallowed','You said his name too soon.'],")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
