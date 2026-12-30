p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("cab:[[.56,.42,.28],[.38,.27,.18],[.06,.04,.025],.03]","cab:[[.86,.66,.45],[.6,.44,.3],[.08,.055,.035],.02]")
# the neck: head tipped back, collar pulled open, stitches you can actually see
r("if(p.seam){draw(MS.tube,'cloth',mul(t,T(0,.665,-.018),Sc(.155,.13,.165)),p.coat.map(v=>v*.82));for(let i=0;i<15;i++){const a=(i/14-.5)*3.6;draw(MS.cube,'white',mul(t,T(sin(a)*.0535,.672-cos(a)*.012,cos(a)*.056-.018),RY(a),RZ(i%2?.5:-.5),Sc(.004,.024,.004)),[.12,.03,.03])}}",
"if(p.seam){if(!p.open)draw(MS.tube,'cloth',mul(t,T(0,.665,-.018),Sc(.155,.13,.165)),p.coat.map(v=>v*.82));for(let i=0;i<17;i++){const a=(i/16-.5)*3.9,y=.647-cos(a)*.008;draw(MS.cube,'white',mul(t,T(sin(a)*.0505,y,cos(a)*.0515-.02),RY(a),Sc(.0125,.0035,.004)),[.3,.05,.045]);if(i%2)draw(MS.cube,'white',mul(t,T(sin(a)*.0525,y-.0085,cos(a)*.0535-.02),RY(a),RZ(.18),Sc(.0032,.021,.004)),[.05,.02,.02])}}")
r("const nk=xf(bodyM(n).t,[0,.665,.05]);await camTo(1.4,{...aim(cam,nk),fov:13,sy:0});","n.open=1;n.aR=[1.3,2.25,-.5];await tween(.7,t=>{n.hp=-.62*t;n.hr=.22*t});n.aR=null;await wait(.3);const nk=xf(bodyM(n).t,[0,.645,.03]),lo={x:cam.x,y:nk[1]-.16,z:cam.z};await camTo(1.4,{...lo,...aim(lo,nk),fov:15,sy:-.1});")
r("await camTo(.35,{...aim(cam,headPos(n)),fov:38,sy:-.14});await say(n.name,'You went","n.hp=0;n.hr=0;await camTo(.3,{y:1.6,...aim({...cam,y:1.6},headPos(n)),fov:38,sy:-.14});await say(n.name,'You went")
r("n.seam=0;await wait(.6);","n.seam=0;n.open=0;await wait(.6);")
r("o={x:.2+s*2.5,z:11.4,y:1.55}","o={x:.2+s*2.9,z:8.5,y:1.45}")
r("cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.1};n.gape=0;","cam.yaw+=angd(cam.yaw,a.yaw)*.3;cam.pitch+=(a.pitch-cam.pitch)*.3};n.gape=0;")
open(p,'w').write(s)
