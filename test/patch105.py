p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# nobody knows who he is
r("$('#dlg h2').textContent=who||'';","$('#dlg h2').textContent=who===rider.name?'???':who||'';")
# after you're buried
r("await wait(1.4);over(card)}","await wait(1.4);await forever();if(mode!=='over')over(card)}")
r("[S.fin&&scn==='sal'?'cel':scn],o=","[S.fin&&scn==='sal'&&!S.jd?'cel':scn],o=")
r("if(S.fin){n=0;v*=.55}","if(S.fin){n=0;if(!S.jd)v*=.55}")
r("""/* ============ I quit ============ */""",r"""/* the last thing in every ending he wins. The bar's empty and the lamps are lit, and he's having the time of his life */
const DNC=[-.35,.95],sayA=(t,h)=>{const q=say(rider.name,t),d=dl;(async()=>{while(dl===d&&!d.done)await wait(.1);await wait(h);if(dl===d)dlgEnd(0)})();return q};
function jDance(k=1){const p=rider,D=S.jd,dt=dtNow;D.a+=dt*.62*k;D.w+=dt*6.1;const w=D.w,sp=(D.u=(D.u+dt)%5.2)<1.5?ease(D.u/1.5)*2*PI:0;p.x=DNC[0]+cos(D.a)*.85*k;p.z=DNC[1]+sin(D.a)*.85*k;
p.yaw=atan2(-sin(D.a),cos(D.a))+sp;p.walk=1;p.ph+=dt*5.6;p.y=.09*abs(sin(w*.5));p.lean=-.05+.05*sin(w*.5);p.hr=.17*sin(w*.5);p.hp=-.1+.05*sin(w);p.hy=.25*sin(w*.25);
const q=.5+.5*sin(w*.25);const pa=lerp(1.25,2.55,q),pb=lerp(2.55,1.25,q);p.aR=[pa+.12*sin(w),lerp(1.2,.6,q),.75*cos(pa)+.1*sin(w*.5),0,.3*q,.4,.2];p.aL=[pb-.12*sin(w),lerp(.6,1.2,q),.75*cos(pb)+.1*sin(w*.5),0,.3*(1-q),.4,.2]}
async function forever(){const me=run,p=rider,tall=innerHeight>innerWidth,F=v=>tall?v+15:v;cut(1);S.te=0;S.quiet=0;S.jd={a:-1.9,w:0,u:2.2};scn='sal';dark=1;A.drone(0,.2);for(const k in PE)PE[k].hide=1;osc.hide=rec.hide=kell.hide=you.hide=1;
Object.assign(p,{J:null,hide:0,x:.5,y:0,z:.9,yaw:PI,pose:'stand',walk:0,hold:null,cR:null,cL:null,gape:0,mo:0,smile:.4,hr:0,hy:0,hp:.1,lean:.12,look:null,stare:0,still:0,sr:0,tip:0,aR:[.75,1.1,.05],aL:[.5,.9,.1]});GL={h:1,f:1,s:0};
/* he's already going when you see him */
const lip=()=>reach(p,xf(bodyM(p).hd,[-.03,-.15,.17])).slice(0,3),D=S.jd;D.g=0;p.smile=.9;
let on=1;const dance=(async()=>{while(on&&run===me)await tween(.5,()=>{if(!on)return;jDance(1);if(D.g>0){const b=lip();p.aR=p.aR.map((v,i)=>i<3?lerp(v,b[i],D.g):v*(1-D.g));p.yaw+=angd(p.yaw,atan2(cam.x-p.x,cam.z-p.z)-.45)*D.g;p.aL=p.aL.map((v,i)=>lerp(v,[.15,.22,1.3,0,0,0,0][i],D.g));p.hp=lerp(p.hp,-.42,D.t||0);p.hr*=1-D.g;p.hy*=1-D.g;GL.tip=D.t||0;GL.f=min(GL.f,1-(D.t||0))}},t=>t)})();
const shot=(a,b,d,y0,y1,f0,f1)=>tween(d,t=>{cam.x=lerp(a[0],b[0],t);cam.z=lerp(a[2],b[2],t);cam.y=lerp(a[1],b[1],t);const q=aim(cam,[lerp(DNC[0],p.x,.6),lerp(y0,y1,t),lerp(DNC[1],p.z,.6)]);cam.yaw=q.yaw;cam.pitch=q.pitch;cam.fov=lerp(F(f0),F(f1),t)},t=>t);
void fade(0,2.2);await shot([-2.9,.8,5.6],[-1.9,.7,5.2],7.5,1.6,1.6,54,50);if(run!==me)return;
/* a sip, and he never misses a step */
void(async()=>{await wait(1);await tween(.8,t=>D.g=t);await tween(.6,t=>D.t=t);A.n(.12,.3,500,160);A.t(120,.2,.3,'sine',60);await wait(.55);await tween(.6,t=>D.t=1-t);await tween(.7,t=>D.g=1-t)})();await shot([1.7,1.5,4.0],[1.1,1.75,4.0],5.2,1.75,2.05,44,27);if(run!==me)return;
/* he comes round to you, and he doesn't look away again */
on=0;await dance;const q0={x:p.x,z:p.z,yaw:p.yaw,aR:[...p.aR],aL:[...p.aL],hy:p.hy,hr:p.hr,hp:p.hp,lean:p.lean,y:p.y},V={x:DNC[0]+.05,y:2.12,z:DNC[1]+2.7};Object.assign(cam,V);p.stare=1;let am=1,fv=[F(62),F(13)];
const sway=t=>{const u=ease(clamp(t*8)),bm=max(.25,am),w=(D.w+=dtNow*4.4*am+.0001);p.x=lerp(q0.x,DNC[0],u)+.2*sin(w*.5)*am*u;p.z=lerp(q0.z,DNC[1],u);p.y=lerp(q0.y,.05*abs(sin(w*.5))*am,u);p.ph+=dtNow*4*am;p.walk=am>.25?1:0;p.yaw=q0.yaw+angd(q0.yaw,atan2(cam.x-p.x,cam.z-p.z))*u;p.hr=lerp(q0.hr,.15*sin(w*.5)*am,u);p.hy=q0.hy*(1-u);p.hp=lerp(q0.hp,-.04,u);p.lean=lerp(q0.lean,0,u);
const R1=[.15,.22,(1.38+.16*sin(w*.5)*bm),0,0,0,.25],L1=[.15,.22,(1.38-.16*sin(w*.5)*bm),0,0,0,0];p.aR=[0,1,2,3,4,5,6].map(i=>lerp(q0.aR[i]||0,R1[i]||0,u));p.aL=[0,1,2,3,4,5,6].map(i=>lerp(q0.aL[i]||0,L1[i]||0,u));
const h=headPos(p),a=aim(cam,[h[0],h[1]-.02,h[2]]);if(t<.02){cam.yaw=a.yaw;cam.pitch=a.pitch}cam.yaw+=angd(cam.yaw,a.yaw)*.12;cam.pitch+=(a.pitch-cam.pitch)*.12;cam.fov=lerp(fv[0],fv[1],t*t*(3-2*t)*.4+t*.6);am=1-ease(clamp((t-.5)/.4));p.smile=lerp(1,.35,clamp(t*2.4))};
void(async()=>{await wait(2.6);for(const[l,h]of[['I never sleep.',1.7],['I will never die.',1.9],['I will live forever.',2.4]]){if(run!==me)return;await sayA(l,h);await wait(.7)}})();
await tween(16.5,sway,t=>t);if(run!==me)return;while(dl)await wait(.2);p.walk=0;S.quiet=1;await wait(1.3);
/* there it is */
A.t(1180,3.4,.05,'sine',1240);await tween(3.2,t=>{p.smile=lerp(.35,2,t);p.mo=.55*t;p.hr=.13*t;const h=headPos(p),a=aim(cam,h);cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.1});await wait(1.1);$('#fade').style.opacity=1;A.crack();S.jd=null;GL=null;await wait(2.4)}
/* ============ I quit ============ */""")
# you can always find out where Nobody goes, even with the deputy gone
r("canStk=()=>S.sct===1&&!S.tl","canStk=()=>(S.sct===1||S.ev>=7&&S.od&&!S.conf&&!S.sv)&&!S.tl")
r("if(!S.cab)return null;\nif(S.pot===2)","if(!S.cab)return S.ev<7||!S.od?null:S.tl===1?['Nobody went south, out the gate. Follow him and don\\'t get close.','He went south, out the gate.']:['Nobody\\'s boots are muddy every morning. Hide in the graveyard, by the gate, and see where he goes at night.',scn==='town'?'I could watch that gate from the graveyard.':'Nobody\\'s boots are always muddy.'];\nif(S.pot===2)")
r("if(S.ev<7&&!S.conf&&!S.sv&&!S.debt&&(S.sct===1||S.sct===2)&&","if((S.ev<7&&(S.sct===1||S.sct===2)||S.ev>=7&&S.od&&!S.cab)&&!S.conf&&!S.sv&&!S.debt&&")
r("return S.sct===1?S.tl===1?'He went south, out the gate.'","return S.sct===1||S.ev>=7?S.tl===1?'He went south, out the gate.'")
r("'Nobody\\'s a visage. Show Mr. Sly the badge and ask him what that is.'","S.ev>=7?'Nobody wears other people\\'s faces. That little man in the saloon might know something about it.':'Nobody\\'s a visage. Show Mr. Sly the badge and ask him what that is.'")
open(p,'w').write(s)
s=open(p).read()
r("S.sct===1&&!S.tl&&!S.debt&&!S.cab&&S.nm!==1){pl.z=cam.z=14.3;","canStk()&&!S.sct>0==false){pl.z=cam.z=14.3;") if 0 else r("abs(pl.x)<4&&S.sct===1&&!S.tl&&!S.debt&&!S.cab&&S.nm!==1){","abs(pl.x)<4&&canStk()){")
r("S.debt||S.sct||S.cab||S.nm===1)){go('out'","S.debt||S.sct||S.tl||S.cab||S.nm===1)){go('out'")
r("return['Nobody went south, out the gate. Follow him and don\\'t get close.','He went south, out the gate.'];if(S.sct===1)","return['Nobody went south, out the gate. Follow him and don\\'t get close.','He went south, out the gate.'];if(S.tl>1)return['Nobody\\'s keeping a sick man out at that cabin. Go back out there and talk to him.','I ought to go see that man in the cabin.'];if(S.sct===1)")
r("return S.ev<7||!S.od?null:S.tl===1?","return S.ev<7||!S.od?null:S.tl>1?['Nobody\\'s keeping a sick man out at that cabin. Go back out there and talk to him.','I ought to go see that man in the cabin.']:S.tl===1?")
r("return S.sct===1||S.ev>=7?S.tl===1?'He went south, out the gate.'","return S.sct===1||S.ev>=7?S.tl>1?'I ought to go see that man in the cabin.':S.tl===1?'He went south, out the gate.'")
open(p,'w').write(s)
s=open(p).read()
# around the chair, not through it, and down into it
r("await walkP(m,[[3.4,-.3],[2.6,.2]],1.7);if(run!==me)return;Object.assign(m,{yaw:0,pose:'sit',x:2.6,z:.52});","await walkP(m,[[3.75,.1],[3.22,.6]],1.7);if(run!==me)return;await sitIn(m);if(run!==me)return;")
r("m.pose='stand';m.z=.2;await walkP(m,[[3.6,-.4],[4.4,1.6]],1.9);","await sitOut(m);await walkP(m,[[3.75,.1],[4.4,1.6]],1.9);")
r("async function table(){","""const sitIn=async m=>{const x0=m.x,z0=m.z,y0=m.yaw;m.walk=1;await tween(.42,t=>{m.x=lerp(x0,2.8,t);m.z=lerp(z0,.66,t);m.yaw=y0+angd(y0,0)*t;m.ph+=.16},t=>t);m.walk=0;m.pose='sit';A.s('wood1',.35,1.3);await tween(.38,t=>{m.x=lerp(2.8,2.6,t);m.z=lerp(.66,.52,t);m.y=.36*(1-t)*m.h;m.lean=.3*sin(t*PI)});Object.assign(m,{x:2.6,z:.52,y:0,yaw:0,lean:0})},
sitOut=async m=>{await tween(.36,t=>{m.y=.36*t*m.h;m.lean=.3*sin(t*PI);m.z=lerp(.52,.66,t);m.x=lerp(2.6,2.75,t)});Object.assign(m,{pose:'stand',y:0,lean:0})};
async function table(){""")
open(p,'w').write(s)
s=open(p).read()
r(":scn==='lob'?'It\\'s always upstairs.':'The judge is waiting on me.'",":'The judge is waiting on me.'")
open(p,'w').write(s)
