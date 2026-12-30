# held 1.21 (Noah, 29 Dec 21:30, voice): "maybe you should try and get behind the rougarou and he can stay where he is. And you should be able to try
# and get behind him." / "But it has to change like what part of him you cut. Like it should be like go for the kill or go for the cut...
# Wound him or kill him." / "And then the neck is the kill." / "Like the back of the neck."
# -> he only sees in front of him; behind him is a blind spot. Behind: his arm = wound, back of the neck = kill. In front: hand = wound,
#    throat (head up) = kill, as before. Labels are "Wound him" / "Kill him".
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# two more points on him: the upper arm that is counting, and the back of his neck
rep("if(s<0){p.hand=xf(H,[0,-.2,0]);p.HM=H;","if(s<0){p.hand=xf(H,[0,-.2,0]);p.HM=H;if(p.wolf)p.arm=xf(E,[0,-.06,0]);")
rep("const h=p.wh=mul(hd,T(0,.03,.055),Sc(1.04));","const h=p.wh=mul(hd,T(0,.03,.055),Sc(1.04));p.nape=xf(t,[0,.68,-.12]);")
rep("yPts=()=>ROU&&WB&&WB.hand&&WB.wh?{hand:WB.hand,throat:xf(WB.wh,[0,-.21,.03])}:null;",
    "yPts=()=>ROU&&WB&&WB.hand&&WB.wh?{hand:WB.hand,throat:xf(WB.wh,[0,-.21,.03]),arm:WB.arm||WB.hand,nape:WB.nape||xf(WB.wh,[0,-.1,-.2])}:null,\n"
    "/* he only sees what is in front of him */\nyBehind=(x=pl.x,z=pl.z)=>{const q=ROU;if(!q)return 0;const dx=x-q.x,dz=z-q.z,d=hypot(dx,dz)||1;return(dx*sin(q.yaw)+dz*cos(q.yaw))/d<-.3};")
a=s.index("/* whichever one you're looking at. His throat is only there when his head is up */\nfunction yLock(){");b=s.index("const YST=document.createElement('div')",a)
s=s[:a]+"""/* whichever part of him you're looking at. In front: his hand, and his throat when his head is up. Behind him: his arm, and the back of his neck.
   The neck has to be looked at squarely. Nobody kills him by a slip of the eye */
function yLock(){const P=yPts();YD.pt=null;if(!P)return 0;const f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],ang=q=>{const d=[q[0]-cam.x,q[1]-cam.y,q[2]-cam.z],l=hypot(d[0],d[1],d[2])||1;return acos(clamp((d[0]*f[0]+d[1]*f[1]+d[2]*f[2])/l,-1,1))},nr=(q,r)=>hypot(q[0]-pl.x,q[2]-pl.z)<r,bh=yBehind();
let b=9,k=0;for(const[i,q,ok,lim]of[[1,P.hand,!bh&&nr(P.hand,YR),.95],[1,P.arm,bh&&nr(P.arm,YR),.8],[2,P.throat,!bh&&S.yl&&S.ya>.6&&nr(P.throat,YR+.6),.95],[2,P.nape,bh&&nr(P.nape,YR+.1),.3]])if(ok){const a=ang(q);if(a<lim&&a<b){b=a;k=i;YD.pt=q}}return k}
"""+s[b:]
rep("if(k)near={l:()=>k===1?'Cut his hand':'Cut his throat',f:()=>yCut(k-1)};","if(k)near={l:()=>k===1?'Wound him':'Kill him',f:()=>yCut(k-1)};")
rep("function yHud(){const k=mode==='play'&&S.yg&&scn==='town'?(yHid()?1:2):0;if(k===YD.s)return;YD.s=k;YST.hidden=!k;YST.textContent=k===1?'Out of sight':'In the open';YST.className=k===2?'open':''}",
    "function yHud(){const k=mode==='play'&&S.yg&&scn==='town'?(yBehind()?3:yHid()?1:2):0;if(k===YD.s)return;YD.s=k;YST.hidden=!k;YST.textContent=k===3?'Behind him':k===1?'Out of sight':'In the open';YST.className=k===2?'open':''}")
# the tick: behind him he never has you
rep("S.yt-=dt;const hid=yHid(),P=yPts(),h=P?P.hand:[17.62,.13,17.72],close=hypot(h[0]-pl.x,h[2]-pl.z)<YR+.15;",
    "S.yt-=dt;const bh=yBehind(),hid=bh||yHid(),P=yPts(),h=P?P.hand:[17.62,.13,17.72],close=hypot(h[0]-pl.x,h[2]-pl.z)<YR+.15;\nif(bh&&!YD.b&&hypot(q.x-pl.x,q.z-pl.z)<2.4){YD.b=1;cap('He can\\'t see me back here. His arm, or the back of his neck.',0,5)}")
rep("if(close&&!YD.c){YD.c=1;","if(close&&!bh&&!YD.c){YD.c=1;")
rep("if(!YD.t&&hypot(h[0]-pl.x,h[2]-pl.z)<3.6){YD.t=1;","if(!YD.t&&!bh&&hypot(h[0]-pl.x,h[2]-pl.z)<3.6){YD.t=1;")
rep("YD.k=0;YD.c=0;YD.t=0;cut(0);S.quiet=1};","YD.k=0;YD.c=0;YD.t=0;YD.b=0;YD.pt=null;cut(0);S.quiet=1};")
# you can stand at his back now: keep the player off his body, not off a wide circle round his hands. And a little quicker on your feet
rep("const dx=pl.x-17.05,dz=pl.z-17.5,d=hypot(dx,dz)||1;if(d<1.3){pl.x=17.05+dx/d*1.3;pl.z=17.5+dz/d*1.3}}",
    "const cx=clamp(pl.x,16.95,17.5),dx=pl.x-cx,dz=pl.z-17.5,d=hypot(dx,dz)||1,r=dx>0?.85:.8;if(d<r){pl.x=cx+dx/d*r;pl.z=17.5+dz/d*r}}")
rep("wd>.02?3.1-1.7*min(1,wd/.6):S.yg?.55:","wd>.02?3.1-1.7*min(1,wd/.6):S.yg?.8:")
# the cut
rep("async function yCut(k){const up=S.yl&&S.ya>.5;yEnd();cut(1);S.quiet=1;const q=ROU,P=yPts(),tg=P?[...(k?P.throat:P.hand)]:k?[17.45,up?1.35:.8,17.5]:[17.62,up?.57:.13,17.72];if(!up)q.jaw=0;",
    "async function yCut(k){const up=S.yl&&S.ya>.5,bh=S.yg&&yBehind(),lp=YD.pt&&YD.k===k+1?YD.pt:null;yEnd();cut(1);S.quiet=1;const q=ROU,P=yPts(),tg=lp?[...lp]:P?[...(k?bh?P.nape:P.throat:bh?P.arm:P.hand)]:k?[17.45,up?1.35:.8,17.5]:[17.62,up?.57:.13,17.72];if(!up)q.jaw=0;")
rep("{const C={x:18.72,y:1.2,z:17.62};await camTo(.3,{...C,...aim(C,k?q.head||[17.6,.9,17.5]:[tg[0],tg[1]+.14,tg[2]]),fov:52})}A.hit('slit',1.1);",
    "if(bh){/* from behind him you see it from the side */const C={x:17.25,y:1.1,z:19.15};Object.assign(cam,{...C,...aim(C,[tg[0]+.05,tg[1]-.1,tg[2]]),fov:50,sx:0,sy:0,roll:0});await wait(.22)}else{const C={x:18.72,y:1.2,z:17.62};await camTo(.3,{...C,...aim(C,k?q.head||[17.6,.9,17.5]:[tg[0],tg[1]+.14,tg[2]]),fov:52})}A.hit('slit',1.1);")
rep("S.blp=tg;S.blk=k?0:1;S.blw=k?1:0;S.bln=0;","S.blp=tg;S.blk=k?0:1;S.blw=k?bh?-1:1:0;S.bln=0;")
rep("if(k===0){/* it lands under his hand, black, and stays there */S.ypl=[tg[0]+.03,tg[2],0];","if(k===0){/* it lands under his hand, black, and stays there. From his arm it runs down to the same place */const hp=P?P.hand:tg;S.ypl=[hp[0]+.03,hp[2],0];")
rep("draw(MS.cube,'white',mul(T(B0[0]+a*t*(w?1:-.5),B0[1]+b*t*(w?1:.45)-4.9*t*t,B0[2]+c*t),","draw(MS.cube,'white',mul(T(B0[0]+a*t*(S.blw<0?-.7:w?1:-.5),B0[1]+b*t*(w?1:.45)-4.9*t*t,B0[2]+c*t),")
# the marks: the two for the side of him you are on
rep("if(P)for(const[kk,c,K]of[[1,P.hand,[.55,.55,.5]],[2,P.throat,S.yl&&S.ya>.6?[.9,.1,.06]:[.3,.04,.03]]]){if(kk===YD.k)continue;",
    "if(P)for(const[kk,c,K]of yBehind()?[[1,P.arm,[.55,.55,.5]],[2,P.nape,[.9,.1,.06]]]:[[1,P.hand,[.55,.55,.5]],[2,P.throat,S.yl&&S.ya>.6?[.9,.1,.06]:[.3,.04,.03]]]){if(kk===YD.k)continue;")
rep("if(P){const c=YD.k===1?P.hand:P.throat,K=YD.k===1?[1,1,.95]:[1.25,.1,.06],","if(P){const c=YD.pt||(YD.k===1?P.hand:P.throat),K=YD.k===1?[1,1,.95]:[1.25,.1,.06],")
open(p,'w').write(s);print('p174 ok',len(s))
