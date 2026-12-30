p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- shared pieces
r("const SC={};\n","""const SC={};
/* a tall dead tree, and railroad track running east to west */
const tree=(w,x,z,h,q)=>{const k=[.17+q%3*.02,.12,.115],a=q*2.4,R0=.13+h*.018;at(mul(T(x,-.1,z),RY(a),RX(((q*7)%5-2)*.022)),()=>{w.lathe([[R0*1.7,0],[R0,.5],[R0*.72,h*.55],[.03,h]],6,k);const n=4+q%3;for(let i=0;i<n;i++){const y=h*(.36+.56*i/n),l=(h-y)*.42+.35;at(mul(T(0,y,0),RY(i*2.3+a),RX(.75+((i*5+q)%4)*.16)),()=>{w.lathe([[R0*.4,0],[.012,l]],4,k);for(const e of[-1,1])at(mul(T(0,l*(.45+.13*e),0),RY(1.6*e),RX(.7)),()=>w.lathe([[R0*.18,0],[.006,l*.5]],3,k))})}})};
const track0=(w,z,L)=>{w.box(0,0,z,L*2,.05,2.3,[.3,.24,.22],1);for(let i=-floor(L/.72);i<=L/.72;i++)at(mul(T(i*.72,.03,z),RY(((i*13+91)%7-3)*.02)),()=>w.box(0,0,0,.24,.1,1.95,[.27+((i*7+70)%5)*.02,.2,.16],1));for(const e of[-1,1]){w.box(0,.12,z+e*.6,L*2,.05,.12,[.3,.2,.17],1);w.box(0,.17,z+e*.6,L*2,.05,.06,[.72,.5,.42],1)}};
""")
# --- town: tracks and the tree line past the gate
r("for(let i=0;i<5;i++)at(mul(T(-6.5-i*1.1,0,21+i%2),RZ((i%3-1)*.12))","""track0(w,19.35,46);for(let i=0;i<34;i++){const e=i%2?1:-1;tree(w,e*(5.6+((i*37)%23)*.95),24.5+((i*29)%31)*.8,5.5+(i*11)%5,i)}
for(let i=0;i<5;i++)at(mul(T(-6.5-i*1.1,0,21+i%2),RZ((i%3-1)*.12))""")
# --- the walk
r("SC.cab=scene(","""/* past the gate: over the tracks, through the trees, to a window */
const OZ=50,path=z=>sin(z/OZ*2*PI)*2.4;
SC.out=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),d=G('dirt');d.quad([-60,0,100],[60,0,100],[60,0,-40],[-60,0,-40],[.6,.5,.45],22,26);for(let i=0;i<34;i++){const a=i*1.5-1.5,b=a+1.5;d.quad([path(a)-.75,.012,a],[path(b)-.75,.012,b],[path(b)+.75,.012,b],[path(a)+.75,.012,a],[.95,.8,.7],1,1)}
/* the back of the gate */
for(const s of[-1,1]){w.box(s*3,0,-2,.36,5.2,.36,[.3,.2,.17]);for(let i=0;i<34;i++)w.box(s*(3.3+i*.24),0,-2,.21,2+((i*37)%7)*.07,.06,[.3,.22,.19],1)}w.box(0,4.9,-2,7.4,.3,.3,[.3,.2,.17]);w.box(0,3.72,-2,3.2,1,.12,[.25,.16,.13]);sign('sgM',0,3.75,-1.93,3.1,.95);
track0(w,3.4,30);at(mul(T(-2.6,0,5.1),RY(.25)),()=>{w.box(0,0,0,.14,2.7,.14,[.3,.23,.2]);for(const a of[.72,-.72])at(mul(T(0,2.35,.1),RZ(a)),()=>w.box(0,-.09,0,1.5,.18,.05,[.62,.55,.48],1))});
/* trees: thick on both sides, never on the path */
let n=0;for(let i=0;i<150&&n<78;i++){const z=8+((i*.6180339)%1)*36,o=1.75+((i*.7548777)%1)**1.4*13,x=path(z)+(i%2?1:-1)*o;tree(w,x,z,5.5+(i*11)%5,i);if(o<7)col(x-.2,x+.2,z-.2,z+.2);n++}
for(let i=0;i<16;i++){const z=9+i*2.2,x=path(z)+(i%2?1:-1)*(1.3+(i*7)%5*.5);at(T(x,0,z),()=>w.lathe([[.2+(i%3)*.14,0],[.16+(i%3)*.1,.14+(i%3)*.08],[.001,.2+(i%3)*.1]],6,[.3,.24,.22]))}
at(mul(T(path(25)-2.4,.3,25),RY(.5),RX(PI/2)),()=>w.lathe([[.001,-1.9],[.3,-1.9],[.24,1.9],[.001,1.9]],8,[.22,.16,.14]));
/* the cabin */
const L=[.34,.24,.17],D=[.2,.13,.1];for(let i=0;i<8;i++){w.box(0,i*.32,OZ+3,6.3+(i%2)*.24,.31,6.2,L.map(v=>v*(.86+((i*5)%4)*.06)),1.2)}for(let i=0;i<5;i++)w.box(0,2.56+i*.3,OZ+3,6.1-i*1.2,.3,6,L.map(v=>v*.82),1.2);
for(const e of[-1,1])at(mul(T(e*1.72,3.32,OZ+2.8),RZ(-e*.46)),()=>w.box(0,0,0,4.2,.12,7.6,D,1));w.box(-2.2,2.6,OZ+4.4,.8,2.6,.8,[.3,.27,.26],1);
w.box(0,0,OZ-.75,2.2,.14,1.4,D,1);w.box(0,.14,OZ-.08,1.25,2.2,.12,D);w.box(0,.18,OZ-.12,1,2.05,.1,[.4,.23,.15],1.4);W.box(-.36,1.15,OZ-.2,.06,.06,.06,[1.4,1.1,.6]);
w.box(1.85,.98,OZ-.08,1.36,1.3,.12,D);for(const e of[-1,1])w.box(1.85+e*.95,1,OZ-.12,.5,1.24,.06,[.28,.18,.13],1.4);
/* something to finish him with */
at(T(-2.05,0,OZ-1.7),()=>{w.lathe([[.3,0],[.27,.46],[.001,.46]],9,[.36,.27,.2]);at(mul(T(0,.44,0),RZ(.62)),()=>{w.box(0,0,0,.05,.86,.05,[.45,.32,.2]);W.box(-.1,-.03,0,.3,.17,.035,[.5,.48,.48])})});col(-2.35,-1.75,OZ-2,OZ-1.4);col(-3.4,3.4,OZ-.12,OZ+7);col(-14,-3.1,-2.3,-1.8);col(3.1,14,-2.3,-1.8)});
const owin=mk(g=>g.quad([1.1,0,0],[0,0,0],[0,1.06,0],[1.1,1.06,0],ONE)),owx=1.3;
SC.cab=scene(""")
# inside: the same window from the other side
r("w.box(0,0,2.97,1.2,2.15,.06,d);w.box(0,.05,2.93","w.box(-1.9,.98,2.97,1.36,1.3,.08,d);W.box(-1.9,1.1,2.94,1.1,1.06,.06,[.035,.026,.024]);w.box(-1.9,1.1,2.91,.05,1.06,.04,d);w.box(0,0,2.97,1.2,2.15,.06,d);w.box(0,.05,2.93")
# --- travel
r("go('cab',0,2.1,PI,S.cab?'':'A cabin. Somebody\\'s breathing in there.');return}","go('out',0,.6,0,S.cab?'':'There\\'s a light way out there.');return}")
r("f:()=>go('town',0,13.2,PI)},{x:-.6,z:-2.9","f:()=>go('out',0,OZ-1.5,PI,S.cab?'Back through the trees.':'')},{x:-.6,z:-2.9")
r("const USE={town:[","const USE={out:[{x:0,z:OZ-.1,r:2.3,l:()=>'Go in',f:()=>go('cab',0,2.1,PI,S.cab?'':'Somebody\\'s breathing in there.')}],town:[")
r("async function go(to,x,z,yaw,t){cut(1);A.door();","async function go(to,x,z,yaw,t){cut(1);if(to!=='out'&&scn!=='out'||to==='cab'||scn==='cab')A.door();")
r("A.wg.gain.value=to==='town'?.12:.025;A.drone(to==='room'?.2:","A.wg.gain.value=to==='town'?.12:to==='out'?.15:.025;S.wx=null;S.ow=1;A.drone(to==='room'?.2:to==='out'?.05:")
r("const ARR={","const ARR={out:()=>S.cab?pl.z<13?[0,2.7,-1]:null:pl.z>OZ-13?[0,2.75,OZ-.7]:null,")
# --- what happens on the way
r("function townTick(dt){","""function outTick(dt){if(pl.z<-.9){go('town',0,13.2,PI);return}
if(!S.o1&&pl.z>2.3){S.o1=1;A.t(61,2.6,.16,'sine',58);A.t(1460,1.8,.03,'sine',1420)}
const snap=()=>{A.n(.035,.55,2600,500);A.n(.05,.3,900,200,'bandpass',.07);A.n(.4,.08,500,160,'lowpass',.3)};
if(!S.o2&&pl.z>14&&pl.z<30){S.o2=1;snap()}
/* somebody gets up and looks out */
if(!S.cab&&!S.o3&&pl.z>23){S.o3=1;const me=run;tween(2.2,t=>S.wx=lerp(1.5,.55,t)).then(()=>wait(2.6)).then(()=>tween(1.1,t=>S.wx=lerp(.55,-.45,t))).then(()=>{if(run===me)S.wx=null})}
if(S.cab&&!S.o4&&pl.z<31&&pl.z>8){S.o4=1;snap()}}
function townTick(dt){""")
r("if(scn==='town')townTick(dt);","if(scn==='town')townTick(dt);else if(scn==='out')outTick(dt);")
r("scn==='town'?3.1:2.3","scn==='town'||scn==='out'?3.1:2.3")
r("pl.z=clamp(pl.z,-13.3,16.5)}","pl.z=clamp(pl.z,-13.3,16.5)}else if(scn==='out')pl.x=clamp(pl.x,-9,9)")
r("if(A.c&&scn==='town')A.wf","if(A.c&&(scn==='town'||scn==='out'))A.wf")
# --- drawing
r("else if(scn!=='sal'){const k=S.quiet?.6:1,e={","""else if(scn==='out'){gl.uniform3f(U.a1,.36,.25,.25);gl.uniform3f(U.a2,.17,.11,.11);gl.uniform3fv(U.md,norm([.2,.6,.75]));gl.uniform3f(U.mc,.3,.22,.2);gl.uniform3f(U.fc,...OFC);gl.uniform1f(U.fd,.05);li.push([1.85,1.6,OZ-1.3,6.5,1.7*fl,1.2*fl,.55*fl],[0,2.4,-1,6,.75,.45,.3])}
else if(scn!=='sal'){const k=S.quiet?.6:1,e={""")
i=s.index("if(cam.fov>20)for(let i=0;i<46;i++){");j=s.index("}}",i)
# leaf loop ends with '...,.8)}}': keep one brace for the for, one for the if(town)
leaf=s[i:j+1]; assert leaf.count('{')==leaf.count('}'),leaf[-80:]
s=s[:i]+"drift()"+s[j+1:]
r("function render(){","const OFC=[.27,.17,.15];\nconst drift=()=>{"+leaf+"};\nfunction render(){")
r("else if(scn!=='sal'){gl.uniform1f(U.sky,0);const all=","""else if(scn==='out'){gl.uniform1f(U.sky,0);gl.depthMask(false);gl.uniform1f(U.fd,9);draw(skyM,'white',T(cam.x,0,cam.z));gl.uniform1f(U.fd,.05);gl.depthMask(true);for(const[t,m]of SC.out.g)draw(m,t);for(const[t,m]of SC.out.sg)draw(m,t);
/* the one light out here carries further than anything else does */
gl.uniform1f(U.fd,.0165);draw(owin,'win',T(owx,1.1,OZ-.16),[1.15*fl,1.05*fl,.9*fl],1);if(S.wx!=null){const x=owx+S.wx;if(x>owx-.2&&x<owx+1.3){const c=[.05,.025,.02];const cx=clamp(x,owx+.02,owx+1.08);draw(MS.ball,'white',mul(T(cx,1.78,OZ-.19),Sc(.15,.19,.02)),c,1);draw(MS.cube,'white',mul(T(cx,1.1,OZ-.18),Sc(.46,.5,.01)),c,1)}}gl.uniform1f(U.fd,.05);drift()}
else if(scn!=='sal'){gl.uniform1f(U.sky,0);const all=""")
# --- Cobb: the tracks reach town, the train doesn't
r("Railroad stops nine mile short of here. Nobody\\'ll say why. Deal.","Tracks run right up to the gate. Train quits nine mile short. Nobody\\'ll say why. Deal.")
open(p,'w').write(s)
