p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# the cat keeps to the doctor's. Or he's down with Sly
i=s.index("const CSP=[");j=s.index(",CV=[[",i)
s=s[:i]+"const CATN=6,CSP=[{x:-12.93,z:10.6,a:-PI/2,y:.81,o:[-10,10.6],up:1},{x:-12.62,z:6.4,a:-PI/2,y:.18,o:[-9.9,6.4],hp:-.55},{x:-12.3,z:7.95,a:PI/2,y:.18,o:[-9.9,8.5]},{x:-12.1,z:9.7,a:PI/2+.5,y:.18,o:[-9.8,9.8]},{x:-10.3,z:4.3,a:1.1,y:0,o:[-9.4,4.6]},{x:-20.93,z:9.32,a:2.35,y:.81,o:[-21.9,9.3],up:1},{x:.7,z:-10.12,a:.12,y:.79,o:[0,-8],up:1}]"+s[j:]
r(",[8,12]];",",[8,12],[-10,13.2],[-21.9,13.2]];")
r("do j=floor(random()*CSP.length);while","do j=floor(random()*CATN);while")
r("catPut(floor(random()*CSP.length));if(random()<.55)catGo(floor(random()*(CSP.length-1)+CAT.i+1)%CSP.length)","catPut(floor(random()*CATN));if(random()<.5)catGo(floor(random()*(CATN-1)+CAT.i+1)%CATN)")
r("hy=look?clamp(angd(c.yaw,to),-1.35,1.35):.35*sin(tm*.23)*sin(tm*.61);","hy=look?clamp(angd(c.yaw,to),-1.35,1.35):(s.up||s.hp?.14:.35)*sin(tm*.23)*sin(tm*.61);")
r("look?-clamp(1.1/max(d,.7),0,.75):0,min(1,dt*4))}","look?-clamp(1.1/max(d,.7),0,.75):!c.w&&s.hp||0,min(1,dt*4))}\n"
"/* down there he sits on the desk, and he knows you by now */const catCel=()=>S.cat&&S.wall>.05&&S.ev<5&&!S.hyde,catDown=dt=>{const c=CAT,d=hypot(pl.x-c.x,pl.z-c.z);if((c.bl-=dt)<-.12)c.bl=R(2,6);if(c.hold)return;const g=sin(tm*.31)>.72?angd(c.yaw,-2.2):clamp(angd(c.yaw,atan2(pl.x-c.x,pl.z-c.z)),-1.35,1.35);c.hy=lerp(c.hy,d<7?g:.3*sin(tm*.23),min(1,dt*3));c.hp=lerp(c.hp,d<7?-clamp(.75/max(d,.7),0,.6):0,min(1,dt*3))};")
r("const inCel=()=>{asCut();","const inCel=()=>{asCut();if(S.cat)catPut(6);")
r("if(scn==='town'&&S.cat)catTick(dt);","if(scn==='town'&&S.cat)catTick(dt);if(scn==='cel'&&catCel())catDown(dt);")
r("if(scn==='cel'){person(PE.cor);person(kell);","if(scn==='cel'){if(catCel())catDraw();person(PE.cor);person(kell);")
r("{x:-.35,z:-10,y:.9,r:1.6,l:()=>'Take the bottle'","{x:.7,z:-10.12,r:1.5,l:()=>'Talk to the cat',on:()=>catCel()&&S.wall>.95&&pl.x>.25,f:catTalk},{x:-.35,z:-10,y:.9,r:1.6,l:()=>'Take the bottle'")
# something for him to stand on, under two of the doctor's windows
r("w.box(-12.95,.18,-.8,.46,.62,.5,[.42,.31,.22]);","for(const[x,z,y]of[[-12.95,10.6,.18],[-20.95,9.35,0]]){w.box(x,y,z,.46,.8-y,.5,[.42,.31,.22]);w.box(x,.5,z,.49,.06,.53,[.3,.21,.15]);col(x-.24,x+.24,z-.26,z+.26)}w.box(-12.95,.18,-.8,.46,.62,.5,[.42,.31,.22]);")
open(p,'w').write(s)
