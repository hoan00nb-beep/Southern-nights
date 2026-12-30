p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# two readings of the same skull: a small kind mouth, and the real one
r("const kell=mkP({name:GOOD,f:face({rx:.113,ry:.168,rz:.132,nose:1.2,gaunt:.45,taper:.55,chin:.75,skin:'#d9b596',hairc:'#a89f8e',brow:.2,mouth:1,sock:17,sd:.55,old:3,U:36,V:46}),",
"""const KS={rx:.116,ry:.168,rz:.134,nose:1.2,gaunt:.2,taper:.5,chin:.65,skin:'#d9b596',hairc:'#b9b1a2',bald:1},KF=[face({...KS,brow:-.7,sock:14,sd:.42,old:1,frown:-1.6,lip:'rgba(170,80,66,.55)'}),face({...KS,gaunt:.45,brow:.5,mouth:1,sock:19,sd:.75,old:1,U:44,V:58})];
const kell=mkP({name:GOOD,f:KF[0],tuft:1,tash:1,""")
r("name:GOOD,x:.75,z:-1.15,y:0,yaw:-.12,pose:'stand',coat:[.74,.74,.68]","name:GOOD,f:KF[0],tash:1,tk0:0,x:.75,z:-1.15,y:0,yaw:-.12,pose:'stand',coat:[.55,.55,.5]")
r("name:BAD,x:0,z:-10.75,y:-.02,yaw:0,pose:'sit',coat:[.1,.082,.08],shirt:[.2,.15,.13],ribbon:0,hat:'hat',hatc:[.1,.08,.075]","name:BAD,f:KF[1],tash:0,x:0,z:-10.75,y:-.02,yaw:0,pose:'sit',coat:[.17,.13,.12],shirt:[.3,.2,.16],ribbon:0,hat:'hat',hatc:[.2,.15,.13]")
r("smile:0,lean:.3,hp:.42,hr:0,hy:0,aR:[.95,.75,-.1]","smile:0,lean:.24,hp:.3,hr:0,hy:0,aR:[.95,.75,-.1]")
r("p.stare=0;p.hp=.42;p.smile=0;await back(.5)","p.stare=0;p.hp=.3;p.smile=0;p.mo=0;await back(.5)")
# hair at the temples on both of him, and a moustache on only one
r("if(p.specs){const k=","""if(p.tuft)for(const q of[-1,1])for(let i=0;i<4;i++)draw(MS.ball,'fur',mul(hd,T(q*(p.f.rx*.96+.004*(i%2)),.045-i*.027,-.022-i*.012),RZ(q*.3),Sc(.022,.03,.034)),[.92,.89,.82]);
if(p.tash){const k=p.tk0||0,G=mul(hd,T(-.03*k,-.3*k,.12*k),RZ(.7*k));for(const q of[-1,1])for(let i=0;i<4;i++)draw(MS.tube,'fur',mul(G,T(q*(.008+i*.0125),-.05-i*i*.0011,.143-i*i*.0024),RZ(q*(.55+i*.16)),RX(-.15),Sc(.024,.046-i*.004,.022)),[1.05,1.02,.94])}
if(p.specs){const k=""")
r("const q=Math.sign(e[0]);draw(MS.cube,'white',mul(G,","const q=Math.sign(e[0]);if(k<.12)draw(MS.cube,'white',mul(G,")
r("[.25,.95,.45],.75)}","[.12,.62,.28],.4)}")
# the unmasking: spectacles, then the moustache, then the mouth under it
r("await tween(3.2,t=>{p.smile=lerp(.55,0,t);cam.fov=lerp(f,29,t);track(p,.15)()},t=>t);","await tween(3.2,t=>{cam.fov=lerp(f,29,t);track(p,.15)()},t=>t);")
r("await wait(.35);p.name=BAD;const a0=[...p.aR];await tween(1.2,t=>{p.specs=t<.5?1:0;","""await wait(.3);const mq=()=>reach(p,xf(bodyM(p).hd,[-.05-.03*(p.tk0||0),-.09-.3*(p.tk0||0),.17+.1*(p.tk0||0)])),b0=[...p.aR];await tween(.8,t=>{if(t>.3)p.specs=0;const q=mq();p.aR=b0.map((v,i)=>lerp(v,q[i],t));track(p,.12)()});await wait(.4);
Object.assign(p,{f:KF[1],smile:0,mo:0,gape:0,_g:-1});A.n(.5,.55,5200,1500,'bandpass');await tween(.75,t=>{p.tk0=t;p.aR=mq();p.hr=-.1*sin(t*PI);track(p,.12)()});await wait(.5);p.name=BAD;const a0=[...p.aR];await tween(1.2,t=>{p.tash=t<.4?1:0;""")
r("tween(3,t=>p.smile=lerp(0,1.05,t));await say(p.name,'There\\'s no Doc Kell.","tween(3,t=>{p.smile=lerp(0,1,t);p.mo=.55*t});await say(p.name,'There\\'s no Doc Kell.")
r("await wait(.4);p.specs=1;const a1=[...p.aR];","""await tween(.8,t=>{p.smile=lerp(1,.2,t);p.mo=.55*(1-t)});await wait(.4);p.tash=1;const c1=[...p.aR];await tween(.8,t=>{const q=mq();p.aR=c1.map((v,i)=>lerp(v,q[i],t))});await tween(.7,t=>{p.tk0=1-t;p.aR=mq();track(p,.12)()});p.f=KF[0];await wait(.35);p.specs=1;const a1=[...p.aR];""")
r("p.hp=.1*(1-t);p.smile=lerp(1.05,.55,t);track(p,.15)()});A.drone(0,.3);","p.hp=.1*(1-t);track(p,.15)()});A.drone(0,.3);")
# Cutter shows his teeth
r("tween(2.4,t=>p.smile=lerp(0,.95,t));await say(p.name,'Folks call me Cutter.","tween(2.4,t=>{p.smile=lerp(0,.9,t);p.mo=.5*t});await say(p.name,BAD==='Cutter'?'Folks call me Cutter.")
r("Folks call me Cutter. Try and forget it.');","Folks call me Cutter. Try and forget it.':'Folks call me '+BAD+'. Try and forget it.');")
r("c={x:0,y:1.52,z:-8.75};A.drone(.18,1)","c={x:0,y:1.2,z:-8.85};A.drone(.18,1)")
# gravestones: the round tops had no normal
r("g.quad([0,0,.065],[cos(a)*.31,sin(a)*c,.065],[cos(b)*.31,sin(b)*c,.065],[0,0,.065],k);g.quad([0,0,-.065],[cos(b)*.31,sin(b)*c,-.065],[cos(a)*.31,sin(a)*c,-.065],[0,0,-.065],k);","g.quad([cos(a)*.31,sin(a)*c,.065],[cos(b)*.31,sin(b)*c,.065],[0,0,.065],[1e-3,0,.065],k);g.quad([cos(b)*.31,sin(b)*c,-.065],[cos(a)*.31,sin(a)*c,-.065],[0,0,-.065],[-1e-3,0,-.065],k);")
r("draw(stoneT,'grave',M,[.95,.92,.88])","draw(stoneT,'grave',M,[1,.97,.93],.3)")
# light
r("cel:[[.36,.28,.22],[.25,.19,.15],[.035,.025,.02],.07]","cel:[[.62,.48,.37],[.42,.32,.25],[.05,.036,.027],.05]")
r("li.push([.2,1.85,-.9,5.2,1.7*fl,1.2*fl,.6*fl]","li.push([.2,1.75,-.9,6.8,2.7*fl,1.95*fl,1*fl]")
r("[-.62,1.08,-9.95,4,2.1*fl,1.4*fl,.6*fl],[0,.95,-10.0,1.5,.8*fl,.5*fl,.22*fl]","[-.62,1.1,-9.85,4.6,2.8*fl,1.95*fl,.9*fl],[.25,1.05,-9.6,2.2,1.3*fl,.9*fl,.45*fl]")
r("doc:[[1.05,.98,.84].map(v=>v*(S.dl??1)),[.78,.7,.58]","doc:[[1.35,1.28,1.14].map(v=>v*(S.dl??1)),[.98,.9,.78]")
r("[.8,.92,.82],'paper',[.8,.78,.7]","[1,1.06,1.02],'paper',[1.05,1.02,.94]")
r("S.wall>.9?null:[0,2.02,-4.35]","S.wall>.9||pl.z<-2.2?null:[0,2.02,-4.35]")
s=s.replace("[-11,2.9,8.5]","[-10.9,2.25,8.5]")
open(p,'w').write(s)
