# held 1.21 (Noah, 29 Dec 21:12, playtest note on the graveyard game): "It needs a way bigger area... the neck. It doesn't seem easy to get to or
# clearly visible as an option... The tombstones need to be a little bit bigger. And it needs to just play a lot better."
# First step, safe parts only: the whole graveyard is in play (was the east third), stones a third bigger, both targets always marked,
# the throat easier to reach and open longer. Moving him to block the gate waits on his answer (it moves where the blood lands).
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const YM=[19.9,17.5];","const YSC=1.35,YM=[19.9,17.5];")
rep("at(mul(T(x,0,z),RY(-PI/2+a),RX(-.05-abs(a)*.5),RZ(a*.6)),()=>{if(k==='dog'){","at(mul(T(x,0,z),RY(-PI/2+a),RX(-.05-abs(a)*.5),RZ(a*.6),Sc(k==='dog'?1:YSC)),()=>{if(k==='dog'){")
rep("sign(t,0,.06,.071,.54,k==='chip'?.7:h*.72)});col(x-.12,x+.12,z-.32,z+.32)}","sign(t,0,.06,.071,.54,k==='chip'?.7:h*.72)});{const q=k==='dog'?1:YSC;col(x-.12*q,x+.12*q,z-.32*q,z+.32*q)}}")
rep("at(mul(T(YM[0],0,YM[1]),RY(-PI/2+.07),RX(-.09),RZ(.05)),()=>stone(W,.6,[.4,.38,.36]));","at(mul(T(YM[0],0,YM[1]),RY(-PI/2+.07),RX(-.09),RZ(.05),Sc(YSC)),()=>stone(W,.6,[.4,.38,.36]));")
rep("col(YM[0]-.12,YM[0]+.12,YM[1]-.32,YM[1]+.32);","col(YM[0]-.12*YSC,YM[0]+.12*YSC,YM[1]-.32*YSC,YM[1]+.32*YSC);")
rep("const YEYE=[17.5,17.5],YR=1.5,YD={k:0,kt:0,c:0,s:-1},YSTN=[...GR.filter(g=>g[6]!=='dog').map(g=>[g[0]-.14,g[0]+.14,g[1]-.34,g[1]+.34]),[YM[0]-.14,YM[0]+.14,YM[1]-.34,YM[1]+.34],[22.05,22.55,18.45,18.95]];",
    "const YEYE=[17.1,17.5],YR=1.7,YD={k:0,kt:0,c:0,s:-1,t:0},YSTN=[...GR.filter(g=>g[6]!=='dog').map(g=>[g[0]-.14*YSC,g[0]+.14*YSC,g[1]-.34*YSC,g[1]+.34*YSC]),[YM[0]-.14*YSC,YM[0]+.14*YSC,YM[1]-.34*YSC,YM[1]+.34*YSC],[22.05,22.55,18.45,18.95]];")
rep("aT=S.yl&&S.ya>.6&&hypot(P.throat[0]-pl.x,P.throat[2]-pl.z)<YR+.2?ang(P.throat):9;","aT=S.yl&&S.ya>.6&&hypot(P.throat[0]-pl.x,P.throat[2]-pl.z)<YR+.6?ang(P.throat):9;")
rep("if(S.yw>(close?.85:.3)){heard();return}","if(S.yw>(close?1.6:.3)){heard();return}")
rep("else{S.yl=1;S.yn=0;S.yt=R(2.1,3);S.yw=0;","else{S.yl=1;S.yn=0;S.yt=R(2.1,3);S.yw=0;if(!YD.t&&hypot(h[0]-pl.x,h[2]-pl.z)<3.6){YD.t=1;cap('His head\\'s up. That\\'s his throat.',0,3.5)}")
rep("const yardGo=()=>{Object.assign(S,{yg:1,yn:0,yt:.7,yl:0,yw:0,ya:0,ypl:null,ybt:null});YD.k=0;YD.c=0;","const yardGo=()=>{Object.assign(S,{yg:1,yn:0,yt:.7,yl:0,yw:0,ya:0,ypl:null,ybt:null});YD.k=0;YD.c=0;YD.t=0;")
rep("if(S.yg){pl.x=clamp(pl.x,17.95,22.6);pl.z=clamp(pl.z,15.35,19);","if(S.yg){pl.x=clamp(pl.x,14.7,22.6);pl.z=clamp(pl.z,13.05,19.05);")
# both marks are always there once you are near enough to see them. The one you are on is the bright ring, as before
rep("if(scn==='town'&&S.yg&&YD.k&&mode==='play'){const P=yPts();if(P){",
    "if(scn==='town'&&S.yg&&mode==='play'){const P=yPts();if(P)for(const[kk,c,K]of[[1,P.hand,[.55,.55,.5]],[2,P.throat,S.yl&&S.ya>.6?[.9,.1,.06]:[.3,.04,.03]]]){if(kk===YD.k)continue;const D=hypot(c[0]-cam.x,c[1]-cam.y,c[2]-cam.z);if(D>5.5)continue;const r=[-cos(cam.yaw),0,sin(cam.yaw)],f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],u=cross(r,f),R0=D*.05;gl.disable(gl.DEPTH_TEST);for(let i=0;i<8;i++){const a=i/8*2*PI-tm*.6,x=cos(a)*R0,y=sin(a)*R0;B([c[0]+r[0]*x+u[0]*y,c[1]+r[1]*x+u[1]*y,c[2]+r[2]*x+u[2]*y],D*.026,K)}gl.enable(gl.DEPTH_TEST)}}\nif(scn==='town'&&S.yg&&YD.k&&mode==='play'){const P=yPts();if(P){")
open(p,'w').write(s);print('p173 ok',len(s))
