# held 1.21 (Noah, 29 Dec 22:01, voice): "Wait, hold on. Maybe his hand should be on a tombstone nearby and you can scratch that?"
# "Also, he pours the vial into his hand later, so it just works."
# -> the wound is his HAND again (not his arm, not his back). A low footstone at the foot of the old grave, right beside him; his right hand rests on it
#    and his left does the counting. That hand is the one wound: "Wound him" from behind him or from his right side (reach 1.35 m).
#    The kill stays the neck: back of it from behind, throat from the front when his head is up.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("if(p.wolf)p.arm=xf(E,[0,-.06,0]);","")
rep("const YSC=1.35,YM=[19.9,17.5];","const YSC=1.35,YM=[19.9,17.5],/* the footstone his hand is on: x, z, how tall */YFS=[16.8,18.02,.69];")
rep("col(YM[0]-.12*YSC,YM[0]+.12*YSC,YM[1]-.32*YSC,YM[1]+.32*YSC);",
    "col(YM[0]-.12*YSC,YM[0]+.12*YSC,YM[1]-.32*YSC,YM[1]+.32*YSC);\n/* a footstone, at the foot of the one too worn to read */\nat(mul(T(YFS[0],0,YFS[1]),RY(-PI/2+.12),RX(-.05),Sc(.7)),()=>stone(W,.95,[.38,.36,.34]));weeds(w,YFS[0]-.3,YFS[1]+.3,3,5);col(YFS[0]-.1,YFS[0]+.1,YFS[1]-.2,YFS[1]+.2);")
rep("yPts=()=>ROU&&WB&&WB.hand&&WB.wh?{hand:WB.hand,throat:xf(WB.wh,[0,-.21,.03]),arm:WB.arm||WB.hand,nape:WB.nape||xf(WB.wh,[0,-.1,-.2])}:null,",
    "yPts=()=>ROU&&WB&&WB.hand&&WB.wh?{hand:S.yg?[YFS[0],YFS[2]+.03,YFS[1]]:WB.hand,throat:xf(WB.wh,[0,-.21,.03]),nape:WB.nape||xf(WB.wh,[0,-.1,-.2])}:null,")
a=s.index("/* whichever part of him you're looking at.");b=s.index("const YST=document.createElement('div')",a)
s=s[:a]+"""/* whichever part of him you're looking at. His hand on the footstone is the wound, from behind him or from that side of him.
   His neck is the kill: the back of it from behind, his throat from the front when his head is up.
   The neck has to be looked at squarely. Nobody kills him by a slip of the eye */
function yLock(){const P=yPts();YD.pt=null;if(!P)return 0;const f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],ang=q=>{const d=[q[0]-cam.x,q[1]-cam.y,q[2]-cam.z],l=hypot(d[0],d[1],d[2])||1;return acos(clamp((d[0]*f[0]+d[1]*f[1]+d[2]*f[2])/l,-1,1))},nr=(q,r)=>hypot(q[0]-pl.x,q[2]-pl.z)<r,bh=yBehind();
let b=9,k=0;for(const[i,q,ok,lim]of[[1,P.hand,nr(P.hand,1.35),.8],[2,P.throat,!bh&&S.yl&&S.ya>.6&&nr(P.throat,YR+.6),.95],[2,P.nape,bh&&nr(P.nape,YR+.1),.3]])if(ok){const a=ang(q);if(a<lim&&a<b){b=a;k=i;YD.pt=q}}return k}
"""+s[b:]
# the tick: his right hand stays on the stone, his left counts
rep("/* one, two, three. Twelve. Then he forgets, and looks around to see who made him forget */\nfunction yardTick(dt){","/* his right hand never leaves the stone */\nconst yHandOn=()=>{if(ROU&&WB&&WB.J)ROU.R=[...rch(WB,[YFS[0]+.02,YFS[2]+.1,YFS[1]],-1,.4),0,0,.2,0]};\n/* one, two, three. Twelve. Then he forgets, and looks around to see who made him forget */\nfunction yardTick(dt){")
rep("else{S.ya=min(1,S.ya+dt*3.2);crouch(1-.62*S.ya);","else{S.ya=min(1,S.ya+dt*3.2);crouch(1-.62*S.ya);yHandOn();")
rep("tween(.5,t=>{if(ROU&&S.yg)crouch(lerp(.38,1,t))});","tween(.5,t=>{if(ROU&&S.yg){crouch(lerp(.38,1,t));yHandOn()}});")
rep("h=P?P.hand:[17.62,.13,17.72],close=hypot(h[0]-pl.x,h[2]-pl.z)<YR+.15;","h=P?P.hand:[YFS[0],YFS[2],YFS[1]],close=hypot(h[0]-pl.x,h[2]-pl.z)<1.5;")
rep("if(!S.yl){q.R[0]=1.25+.16*max(0,sin(S.yt/.4*PI));","if(!S.yl){q.L=[1.25+.16*max(0,sin(S.yt/.4*PI)),.5,.12];yHandOn();")
rep("cap('He can\\'t see me back here. His arm, or the back of his neck.',0,5)","cap('He can\\'t see me back here. His hand on the stone, or the back of his neck.',0,5)")
rep("if(!YD.t&&!bh&&hypot(h[0]-pl.x,h[2]-pl.z)<3.6){YD.t=1;","if(!YD.t&&!bh&&hypot(q.x+.9-pl.x,q.z-pl.z)<3.2){YD.t=1;")
# the cut
rep("tg=lp?[...lp]:P?[...(k?bh?P.nape:P.throat:bh?P.arm:P.hand)]:k?[17.45,up?1.35:.8,17.5]:[17.62,up?.57:.13,17.72];",
    "tg=lp?[...lp]:P?[...(k?bh?P.nape:P.throat:P.hand)]:k?[17.45,up?1.35:.8,17.5]:[YFS[0],YFS[2],YFS[1]];")
rep("if(bh){/* from behind him you see it from the side */","if(bh||!k){/* his hand on the stone, and anything done from behind him, you see from the side */")
rep("/* it lands under his hand, black, and stays there. From his arm it runs down to the same place */const hp=P?P.hand:tg;S.ypl=[hp[0]+.03,hp[2],0];",
    "/* it runs down the stone and lands at the foot of it, black, and stays there */S.ypl=[YFS[0]+.24,YFS[1]-.04,0];")
rep("if(P)for(const[kk,c,K]of yBehind()?[[1,P.arm,[.55,.55,.5]],[2,P.nape,[.9,.1,.06]]]:[[1,P.hand,[.55,.55,.5]],[2,P.throat,S.yl&&S.ya>.6?[.9,.1,.06]:[.3,.04,.03]]]){if(kk===YD.k)continue;",
    "if(P)for(const[kk,c,K]of[[1,P.hand,[.55,.55,.5]],yBehind()?[2,P.nape,[.9,.1,.06]]:[2,P.throat,S.yl&&S.ya>.6?[.9,.1,.06]:[.3,.04,.03]]]){if(kk===YD.k)continue;")
rep("Object.assign(cam,aim(cam,[17.42,.3,17.62]));","Object.assign(cam,aim(cam,[P[0]+.2,.34,P[1]-.12]));")
assert 'P.arm' not in s
open(p,'w').write(s);print('p176 ok',len(s))
