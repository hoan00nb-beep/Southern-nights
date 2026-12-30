import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
# pennies counter had the same name as the humming timer
i=s.index("function yardDraw(){");j=s.index("async function brush(){")
s=s[:i]+s[i:j].replace("S.pn","S.pny")+s[j:]
r("yo:0,pn:0,","yo:0,pny:0,")
# the man in the corner, once the judge is gone from the bar
r("async function corner(){cut(1);const p=PE.cor;S.quiet=1;await faceUp(p,.5,1.1);","async function corner(){cut(1);const p=PE.cor;S.quiet=1;await faceUp(p,.5,1.1);\nif(S.ch2){p.stare=1;p.hp=0;await say(p.name,'Shh. Not a word. Follow me.');S.quiet=0;A.n(.8,.25,500,150,'bandpass');S.door=1;tween(1,t=>S.dr=t);await back();Object.assign(p,{pose:'stand',lean:0,x:-7.3});await walkP(p,[[-8.6,-5.1]],1.6);p.hide=1;S.door=2;save();cut(0);cap('He left the door open.',0,4);return}\n")
r("if(S.corner===2)cap(S.ch2?'At the bar, an empty stool is turning.':'At the bar, a head is turning.')","if(S.corner===2)cap('At the bar, a head is turning.')")
r("Object.assign(S,{ch2:1,quiet:0,mark:null});","Object.assign(S,{ch2:1,quiet:0,mark:null});if(S.corner||S.door){S.door=4;S.dr=1;PE.cor.hide=1}/* you've met him, so from here on he stays down in the cellar */")
# being dragged
i=s.index("function dragDraw(){");j=s.index("function pitDraw(){")
s=s[:i]+r"""function dragDraw(){const h=rider.handL||[rider.x-.5,.7,rider.z],P=[.34,.25,.19],B=[.2,.12,.08],f=[h[0]-.1,h[1]-.04,h[2]],k=[lerp(cam.x+.6,f[0],.5),.52,lerp(cam.z,f[2],.55)];limbTo([cam.x+.62,.17,cam.z-.06],k,.15,P);limbTo(k,f,.12,P);draw(MS.cube,'white',mul(T(f[0]+.03,f[1]-.03,f[2]),RZ(.45),Sc(.11,.25,.1)),B);
const u=sin(tm*5)*.02,z=cam.z+.24;limbTo([cam.x+.62,.15,cam.z+.12],[cam.x+1.02,.24+u,z],.15,P);limbTo([cam.x+1.02,.24+u,z],[cam.x+1.46,.09,z+.06],.12,P);draw(MS.cube,'white',mul(T(cam.x+1.5,.03,z+.06),Sc(.1,.24,.1)),B)}
"""+s[j:]
r("y:.46+sin(tm*3.1)*.025","y:.6+sin(tm*3.1)*.025");r("cam.pitch" if False else "pitch:.24,fov:64","pitch:.2,fov:62")
r("Object.assign(cam,{x:19.6,z:16.0,y:.5,roll:0});","Object.assign(cam,{x:19.0,z:16.1,y:.6,roll:0});Object.assign(p,{aL:[.12,.25,.12,0,0,0,.1],aR:[.35,.5,.12]});")
# the grave
r("Object.assign(cam,{x:0,y:.32,z:-.78,yaw:0,pitch:.95,roll:.05,fov:62,sx:0,sy:0})","Object.assign(cam,{x:0,y:.42,z:-.72,yaw:0,pitch:1.02,roll:.05,fov:W>H?52:47,sx:0,sy:0})")
r("cam.pitch=.95+.02*sin(t*PI)","cam.pitch=1.02+.02*sin(t*PI)")
r("aR:[.7,.7,-.1,0,0,0,1],aL:[1.05,.6,-.2,0,0,0,1],look:null,stare:1}","aR:[.3,.95,.12,-.35,0,0,1],aL:[.62,.5,.05,-.45,0,0,1],cR:1,cL:1,look:null,stare:1}")
r("T(0,lerp(.72,1.0,S.sw||0),lerp(.34,.5,S.sw||0)),RZ(.35-.2*(S.sw||0))","T(-.04,lerp(.62,.95,S.sw||0),lerp(.36,.55,S.sw||0)),RZ(.3-.2*(S.sw||0))")
r("draw(skyM,'sky',T(cam.x,0,cam.z));gl.depthMask(true);gl.uniform1f(U.sky,0);for(const[t,m]of SC.pit.g)","draw(skyM,'sky',mul(T(cam.x,-6,cam.z),Sc(.3,1.75,.3)));gl.depthMask(true);gl.uniform1f(U.sky,0);for(const[t,m]of SC.pit.g)")
r("x=cos(a)*q*.36,y=sin(a)*q*.5,","x=cos(a)*q*(W>H?.33:.14),y=sin(a)*q*(W>H?.2:.25),")
r("R(.055,.1),R(0,6),R(.8,1.15)]","R(.05,.085),R(0,6),R(.8,1.15)]")
# hands back to normal on a restart
r("bleed(0);Object.assign(rider,{J:null,eb:0,","bleed(0);Object.assign(rider,{J:null,cR:null,cL:null,eb:0,")
open(p,'w').write(s);open('/tmp/a.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
