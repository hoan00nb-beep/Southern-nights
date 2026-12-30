import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- once you've got the job the gate never stops you, until the last night
r("if(pl.z>14.6&&abs(pl.x)<4&&canStk()){pl.z=cam.z=14.3;note('Nobody hasn\\'t come out yet. I ought to hide somewhere I can see this gate.');return}if(pl.z>14.6&&!S.fin&&(S.conf?S.cab&&!S.rip:S.debt||S.sct||S.tl||S.cab||S.nm===1)){go('out',0,.6,0,S.nm===1?'':S.tl===1&&!S.cab?'There he is.':S.cab?'':'There\\'s a light way out there.');return}if(pl.z>14.6){pl.z=cam.z=14.3;note('There\\'s no road past the gate anymore. Just fog. You took the job.')}return}",
"if(pl.z>14.6&&!S.fin){go('out',0,.6,0,S.nm===1?'':S.tl===1&&!S.cab?'There he is.':canStk()?'Nobody hasn\\'t come out yet.':S.cab||!cabOK()?'':'There\\'s a light way out there.');return}if(pl.z>14.6){pl.z=cam.z=14.3;note('He\\'s waiting on me upstairs. He\\'d only come get me.')}return}")
r("canGive()?'There\\'s a light on out there.':S.cab?'I need to get back to town.':'There\\'s a light on out there.',","canGive()?'There\\'s a light on out there.':S.cab?'I need to get back to town.':cabOK()?'There\\'s a light on out there.':pl.z>34?'Somebody built a cabin all the way out here.':canStk()?'I ought to be watching that gate.':'Nothing out here but trees.',")
# --- what you see through the gate is what's really out there: same tracks, same sign, same road, same trees
r("G('dirt').quad([-70,0,90],[70,0,90],[70,0,-50],[-70,0,-50],[.95,.8,.7],24,24);","G('dirt').quad([-70,0,17],[70,0,17],[70,0,-50],[-70,0,-50],[.95,.8,.7],24,11.5);G('dirt').quad([-70,0,90],[70,0,90],[70,0,17],[-70,0,17],[.72,.58,.52],24,12.5);")
i=s.index("track0(w,20.4,2.7);");j=s.index("7+(i*7)%4,i+3);",i)+len("7+(i*7)%4,i+3);")
s=s[:i]+"track0(w,22,4.2,30);xsign(w,24.1);woods(G('bark'),19);for(let i=0;i<30;i++){const x=-40+i*2.8;tree(G('bark'),x,64+((i*13)%9)*.9,7+(i*7)%4,i+3)}"+s[j:]
r("SC.town=scene((G,sign,col)=>{","""/* the road out of town, the crossing sign, and the trees along it. z0 is where the gate is */
const OZ=50,path=z=>sin(z/OZ*2*PI)*2.4;
const SWX=-31,SWZ=31,swT=x=>29.5+1.3*sin((x+1.3)*.33),swE=(x,z)=>hypot((x-SWX)/16.5,(z-SWZ)/15.5),FCX=44,FCZ=24,fz=x=>24-9*sin((x-2)*.075),fHole=(x,z,k=2.3)=>x>2.6&&x<42&&abs(z-fz(x))<k||hypot(x-FCX,z-FCZ)<(k>3?k+3:7.6),swHole=(x,z,k=1.08)=>fHole(x,z)||x<-2.6&&x>-17&&abs(z-swT(x))<2.1||swE(x,z)<k;
const xsign=(w,z)=>at(mul(T(-2.6,0,z),RY(.25)),()=>{w.box(0,0,0,.14,2.7,.14,[.3,.23,.2]);for(const a of[.72,-.72])at(mul(T(0,2.35,.1),RZ(a)),()=>w.box(0,-.09,0,1.5,.18,.05,[.62,.55,.48],1))}),
woods=(b,dz,col)=>{let n=0;for(let i=0;i<150&&n<78;i++){const z=8+((i*.6180339)%1)*36,o=1.75+((i*.7548777)%1)**1.4*13,x=path(z)+(i%2?1:-1)*o;if(abs(x-1.85*z/OZ)<.95||swHole(x,z))continue;tree(b,x,z+dz,5.5+(i*11)%5,i);if(o<7&&col)col(x-.2,x+.2,z-.2,z+.2);n++}};
SC.town=scene((G,sign,col)=>{""")
# the old copies
r("const cabOK=()=>S.nm!==1&&(S.cab||S.debt||S.tl>0);\nconst OZ=50,path=z=>sin(z/OZ*2*PI)*2.4;","const cabOK=()=>S.nm!==1&&(S.cab||S.debt||S.tl>0);")
r("const SWX=-31,SWZ=31,swT=x=>29.5+1.3*sin((x+1.3)*.33),swE=(x,z)=>hypot((x-SWX)/16.5,(z-SWZ)/15.5),swR=a","const swR=a")
r("FCX=44,FCZ=24,fz=x=>24-9*sin((x-2)*.075),fHole=(x,z,k=2.3)=>x>2.6&&x<42&&abs(z-fz(x))<k||hypot(x-FCX,z-FCZ)<(k>3?k+3:7.6),fOK","fOK")
r(",swHole=(x,z,k=1.08)=>fHole(x,z)||x<-2.6&&x>-17&&abs(z-swT(x))<2.1||swE(x,z)<k,SPOT",",SPOT")
r("track0(w,3,4.2,30);at(mul(T(-2.6,0,5.1),RY(.25)),()=>{w.box(0,0,0,.14,2.7,.14,[.3,.23,.2]);for(const a of[.72,-.72])at(mul(T(0,2.35,.1),RZ(a)),()=>w.box(0,-.09,0,1.5,.18,.05,[.62,.55,.48],1))});","track0(w,3,4.2,30);xsign(w,5.1);for(let i=0;i<5;i++)at(mul(T(-6.5-i*1.1,0,4+i%2),RZ((i%3-1)*.12)),()=>{w.box(0,0,0,.12,1.1,.08,[.3,.24,.22]);w.box(0,.7,0,.55,.12,.07,[.3,.24,.22])});")
i=s.index("let n=0;for(let i=0;i<150&&n<78;i++){const z=8+",s.index("trees: thick on both sides, never on the path"));j=s.index("n++}",i)+4
s=s[:i]+"woods(G('bark'),0,col);"+s[j:]
# the road itself
r("pathM=mk(d=>{for(let i=0;i<35;i++){const a=i*1.5-1.5,b=a+1.5;d.quad([path(a)-.75,.03,a],[path(b)-.75,.03,b],[path(b)+.75,.03,b],[path(a)+.75,.03,a],[.95,.8,.7],1,1)}})","""roadG=(d,z0,i0,i1)=>{const P=a=>path(max(0,a));for(let i=i0;i<i1;i++){const a=i*1.5-1.5,b=a+1.5;d.quad([P(a)-.75,.03,a+z0],[P(b)-.75,.03,b+z0],[P(b)+.75,.03,b+z0],[P(a)+.75,.03,a+z0],[.95,.8,.7],1,1)}},pathM=mk(d=>roadG(d,0,-12,34)),pathT=mk(d=>roadG(d,19,0,30)),
/* Mercy, from outside. You can just make it out */
backM=mk(g=>{const k=[.2,.14,.13];for(const[x,z,W,H,D]of[[-17,-10.5,7,3.3,7],[17,-10,7,3.3,7],[-17,-22,7,3.6,7.4],[17,-22,7,6.4,10],[0,-36.5,14,6.4,7]]){g.box(x,0,z,W,H,D,k);g.box(x,H,z,W+.4,.4,D+.4,k)}}),
backW=mk(g=>{for(const X of[-4.6,-2.6,2.6,4.6])g.box(X,1.1,-32.95,1.02,1.42,.04,ONE,0);g.box(0,.2,-32.95,1.7,2.3,.04,[.75,.6,.5],0);for(const Z of[-25.2,-18.8])for(const y of[1.1,3.85])at(mul(T(13.42,y,Z),RY(-PI/2)),()=>g.box(0,0,0,1.02,1.35,.04,ONE,0));for(const Z of[-24.2,-19.8])at(mul(T(-13.42,1.1,Z),RY(PI/2)),()=>g.box(0,0,0,1.02,1.42,.04,ONE,0))})""")
r("draw(mudM,'dirt');draw(pathM,'dirt');","draw(mudM,'dirt');draw(pathM,'dirt');")
r("/* the one light out here carries further than anything else does */","if(cam.z<34&&(S.sw||0)<.4&&(S.fw||0)<.4){gl.uniform1f(U.fd,.034);draw(backM,'wood');gl.uniform1f(U.fd,.024);draw(backW,'win',ID,S.fin?[.05,.04,.04]:[.95*fl,.8*fl,.62*fl],.95);gl.uniform1f(U.fd,lerp(lerp(.05,.068,S.sw||0),.085,S.fw||0))}\n/* the one light out here carries further than anything else does */")
r("else if(town){gl.uniform1f","else if(town){gl.uniform1f",0) if False else None
r("t==='winD'?draw(m,'win',ID,S.od?[wl,wl,wl]:[.1,.075,.085],S.od?.92:.5):draw(m,t);","t==='winD'?draw(m,'win',ID,S.od?[wl,wl,wl]:[.1,.075,.085],S.od?.92:.5):draw(m,t);if(cam.z>-6){gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(-3,-60);draw(pathT,'dirt');gl.disable(gl.POLYGON_OFFSET_FILL)}")
# he comes up the road
r("rider.z<pl.z+7?(pl.x>=0?pl.x-1.5:pl.x+1.5):0;","rider.z<pl.z+7?(pl.x>=0?pl.x-1.5:pl.x+1.5):path(max(0,rider.z-19));")
r("x:.4,y:0,z:38,yaw:PI,pose:'stand'","x:path(19),y:0,z:38,yaw:PI,pose:'stand'")
open(p,'w').write(s)
