p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r("{x:-10.3,z:4.3,a:1.1,y:0,o:[-9.4,4.6]}","{x:-12.35,z:13.1,a:1.75,y:0,o:[-11.3,12.9]}")
r("function catTick(dt){const c=CAT,d=hypot(pl.x-c.x,pl.z-c.z),to=atan2(pl.x-c.x,pl.z-c.z);if((c.bl-=dt)<-.12)c.bl=R(2,6);if(S.chase||S.tw)return;","""/* there's a way around behind the doctor's. He'll show you, if you let him */
const catG=()=>S.cat&&!S.pk&&!S.fin,CATW=[[-13.7,13.1],[-17.6,13.15],[-21.9,13.05],[-21.9,9.35]];
function catTick(dt){const c=CAT,d=hypot(pl.x-c.x,pl.z-c.z),to=atan2(pl.x-c.x,pl.z-c.z);if((c.bl-=dt)<-.12)c.bl=R(2,6);if(S.chase||S.tw)return;
const g=catG();if(g&&!c.hold&&!c.w){c.t=20;if(c.i===4&&d<4.3){c.i=5;c.w=[...CATW,[CSP[5].x,CSP[5].z]];A.meow(.16,1.05)}else if(c.i===5&&pl.x>-11.5&&d>11){c.i=4;c.w=[...[...CATW].reverse(),[CSP[4].x,CSP[4].z]]}else if(c.i!==4&&c.i!==5)catGo(4)}""")
r("if(c.w&&!c.hold){/* he stops to see who you are */if(d<1.6&&c.p<2.6&&mode==='play')","if(c.w&&!c.hold){/* he waits on you, if you fall behind */if(g&&c.i===5&&d>5.2){c.v=lerp(c.v,0,min(1,dt*6));c.p=0}else /* he stops to see who you are */if(!g&&d<1.6&&c.p<2.6&&mode==='play')")
r("c.v=lerp(c.v,c.w.length===1&&CSP[c.i].up?.8:1.05,min(1,dt*4))","c.v=lerp(c.v,c.w.length===1&&CSP[c.i].up?.8:g?1.3+(d<2?.7:0):1.05,min(1,dt*4))")
r("if(to==='town'&&S.cat){catPut(floor(random()*CATN));if(","if(to==='town'&&S.cat){catPut(catG()?4:floor(random()*CATN));if(!catG()&&")
r("c.k=0;c.i=2;c.w=[...cPath([c.x,c.z],CSP[2].o),[CSP[2].x,CSP[2].z]];","c.k=0;c.i=4;c.w=[...cPath([c.x,c.z],CSP[4].o),[CSP[4].x,CSP[4].z]];")
r("const look=d<4.2&&","const look=(d<4.2||g&&c.w&&c.v<.3||g&&c.i===4&&d<9)&&")
open(p,'w').write(s)
