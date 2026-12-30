p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# the blade stays where he dropped it
r("S.rzr=0;osc.hold=null;A.s('glass',.3,.7);","S.rzr=0;osc.hold=null;S.rzg=[11.85,.03,15.05];A.s('glass',.3,.7);")
i=s.index("async function oscAlone(shot,q,F,me){");j=s.index("async function quitting()",i)
s=s[:i]+r"""async function oscAlone(shot,q,F,me){const p=rider,n=MP[4],G=[11.85,.03,15.05],Z=14.62;n.hide=1;S.rzg=G;
shot(10.95,1.55,14.0,headPos(p),36);A.drone(.12,.6);{const m0=p.smile;await tween(1.5,t=>{p.smile=lerp(m0,0,t);p.lean=lerp(.1,-.06,t);track(p,.1)()})}await wait(.4);{const y0=p.yaw;await tween(.95,t=>p.yaw=y0+angd(y0,-PI/2)*t)}
/* nobody's there */
shot(10.75,1.75,15.95,[7.35,1.4,14.45],44);await wait(1.9);p.lean=0;
{const y0=p.yaw;shot(10.95,1.55,14.0,headPos(p),36);await tween(.8,t=>{p.yaw=y0+angd(y0,PI/2)*t;const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.3;cam.pitch+=(a.pitch-cam.pitch)*.3})}await tween(.7,t=>p.smile=.9*t);
/* he comes. He leaves the blade where it fell */
const jx=9.3;Object.assign(p,{x:jx,z:Z,yaw:PI/2,lean:0,hr:0,hp:0,aL:null,...LANT([.2,.3,.1])});Object.assign(ROU,{x:12.3,z:14.72,yaw:-PI/2,off:0});shot(8.6,1.2,16.5,[10.7,1.2,14.5],60);A.s('howl',1,.8)||A.wail();rumble(700,1,1);await tween(.55,t=>{crouch(.75*t);ROU.jaw=.3+.6*t});A.s('growl',1.5);
let kt=0;const legs=dt=>{ROU.R=[1.2+.9*sin(tm*15),.4,.1];ROU.L=[1.2+.9*sin(tm*15+PI),.4,.1];ROU.hr=calm?0:.07*sin(tm*21);if((kt-=dt)<0){kt=.17;A.n(.09,.55,200,70);rumble(60,.5,.2)}};
await tween(1.15,t=>{const u=t*t*.55+t*.45;ROU.x=lerp(12.3,5.5,u);crouch(.78);legs(dtNow);ROU.jaw=.9;const v=ease(clamp((u-.17)/.17));p.z=lerp(Z,13.35,v);p.lean=-.12*sin(v*PI);p.yaw=PI/2-.55*v;const a=aim(cam,[lerp(10.7,7.6,ease(u)),1.15,14.35]);cam.yaw+=angd(cam.yaw,a.yaw)*.25;cam.pitch+=(a.pitch-cam.pitch)*.25},t=>t);
A.n(.35,.6,700,120,'bandpass');const yA=p.yaw;
/* he doesn't hurry. He keeps his back to it */
shot(13.3,.34,15.55,[10.4,1.2,14.2],62);let on=1;const beast=(async()=>{await tween(.35,t=>{ROU.x=lerp(5.5,4.9,t);crouch(.78);legs(dtNow)});await tween(1.5,t=>{ROU.yaw=-PI/2-PI*t;crouch(.8);ROU.jaw=.5+.3*sin(tm*9);ROU.R=[1.2+.3*sin(tm*8),.4,.1];ROU.L=[1.2+.3*sin(tm*8+PI),.4,.1]});ROU.yaw=PI/2;A.s('growl2',.9);while(on){crouch(.82+.08*sin(tm*5));ROU.jaw=.5+.25*sin(tm*7);await tween(.05)}})();
await walkP(p,[[11.15,14.72]],1.35);{const y0=p.yaw,y1=atan2(G[0]-p.x,G[2]-p.z);await tween(.3,t=>p.yaw=y0+angd(y0,y1)*t)}
await tween(.95,t=>{p.lean=1.25*t;p.hp=.25*t;p.aR=[lerp(.2,1.3,t),lerp(.3,.1,t),0,0,0,0,.2]});await wait(.3);/* it comes up to meet him */A.n(.12,.12,3200,1800,'bandpass');await tween(.2,t=>{const g=p.grip||[11.4,.9,14.8];S.rzg=[0,1,2].map(i=>lerp(G[i],g[i],t*t))},t=>t);S.rzg=null;S.rzr=2;p.hold=null;p.rt=.5;A.t(2500,.7,.05,'sine',2550);A.n(.1,.25,5200,2600,'highpass');
await wait(.2);await tween(1.0,t=>{p.lean=1.25*(1-t);p.hp=.25*(1-t);p.aR=[lerp(1.25,.3,t),lerp(.12,.45,t),.06*t,0,0,0,.95];p.rt=lerp(.5,1,t);p.smile=lerp(.9,1.7,t);p.yaw=lerp(p.yaw,PI/2,.1);const a=aim(cam,[lerp(10.4,10.8,t),lerp(1.05,1.5,t),14.5]);cam.yaw+=angd(cam.yaw,a.yaw)*.1;cam.pitch+=(a.pitch-cam.pitch)*.1});p.yaw=PI/2;await wait(.45);
/* here he comes again */
on=0;await beast;A.s('howl',1,.86)||A.wail();rumble(600,1,1);const x0=ROU.x,px=p.x;p.stare=1;
await tween(.98,t=>{const u=t*t*.6+t*.4;ROU.x=lerp(x0,px-1.75,u);ROU.z=lerp(14.72,p.z,u);crouch(.72*(1-.6*t));legs(dtNow);ROU.jaw=.8+.4*t},t=>t);
/* and he turns around */
shot(12.75,1.35,16.35,[10.4,1.55,14.7],50);const y0=p.yaw;A.n(.16,1.2,7200,2200,'highpass');await tween(.17,t=>{p.yaw=y0+PI*t;p.aR=[lerp(1.2,1.5,t),lerp(1.1,.12,t),lerp(.55,-.45,t),0,0,0,.95];p.rt=lerp(1,.15,t);p.lean=.12*t;ROU.x=lerp(px-1.75,px-1.2,t)},t=>t);
const H=ROU.head||[px-.9,1.7,p.z];A.s('rip',1.3);A.s('splat',1.3,.9,.04);A.crack();rumble(260,1,.6);S.blp=[H[0],H[1]-.2,H[2]];void tween(.9,t=>S.bl=max(.01,t),t=>t).then(()=>S.bl=0);ROU.off=1;ROU.hr=0;S.rhd={x:H[0],y:H[1],z:H[2],a:PI/2,b:0,c:0,jaw:.8,out:1};A.drone(0,.05);
/* the rest of him doesn't know yet */
const bx=ROU.x,bz=ROU.z;void tween(.75,t=>{ROU.x=lerp(bx,px+1.55,1-(1-t)*(1-t));ROU.z=lerp(bz,13.75,t);crouch(lerp(.4,1,t));ROU.y=lerp(-.12,-.95,t*t);ROU.R=[lerp(1.6,.3,t),.4,.1];ROU.L=[lerp(1.6,.2,t),.4,.1]},t=>t).then(()=>{A.n(.3,.9,220,50);rumble(200,.9,.2)});
await tween(.7,t=>{S.rhd.x=lerp(H[0],11.35,t);S.rhd.z=lerp(H[2],15.55,t);S.rhd.y=lerp(H[1],.17,t)+1.0*sin(t*PI)*(1-t*.5);S.rhd.b=-t*7;p.aR=[lerp(1.5,.9,t),lerp(.12,.2,t),-.45,0,0,0,.95]},t=>t);A.n(.3,.9,240,50);
/* it stops where you can see it */
shot(12.5,.34,16.45,[11.5,.24,15.65],44);await tween(.7,t=>{S.rhd.z=lerp(15.55,15.75,t);S.rhd.x=lerp(11.35,11.6,t);S.rhd.b=lerp(-7,-2.5*PI+.5*PI,t);S.rhd.a=lerp(PI/2,1.0,t);S.rhd.jaw=.8-.45*t});await wait(1);await tween(1.6,t=>S.rhd.out=1-t);await wait(.6);
p.aR=[.25,.3,.05,0,0,0,.95];p.rt=1;p.lean=0;shot(12.75,.95,16.5,headPos(p),36);{const y0=p.yaw,y1=atan2(cam.x-p.x,cam.z-p.z);await tween(1.4,t=>{p.yaw=y0+angd(y0,y1)*t;p.smile=lerp(1.7,1.5,t);const a=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,a.yaw)*.2;cam.pitch+=(a.pitch-cam.pitch)*.2})}await wait(.4);await q('Just a man, you said.');await wait(.4);
$('#fade').style.opacity=1;S.rhd=null;S.rzr=0;p.rt=null;p.aR=null;ROU=null;S.yo=0;osc.hide=1;await wait(1.5);if(run!==me)return;await buried('head')}
"""+s[j:]
open(p,'w').write(s)
