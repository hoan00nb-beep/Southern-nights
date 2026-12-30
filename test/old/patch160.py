# v1.13 (Noah, 29 Dec, playtest fixes by voice): the journal line, the barber's light, walking and running speed, the scratches on your door,
# the coroner's steps, and a game that can't be killed by one bad frame any more (it says what broke instead).
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 1. "Tell somebody with a badge" was clunky
rep("'The doctor works for Mr. Sly. Tell somebody with a badge before I go back in that cellar.'","'The doctor works for Mr. Sly. I need the law before I go back in that cellar.'")
# 6. a little faster on foot, and a little more out of a run
rep("S.chase?3.95*(1+.25*RUN.v):scn==='town'||scn==='out'?3.1*(1+.65*RUN.v):2.3*(1+.5*RUN.v))","S.chase?3.95*(1+.3*RUN.v):scn==='town'||scn==='out'?3.45*(1+.75*RUN.v):2.6*(1+.58*RUN.v))")
# 8. one bad frame used to stop the whole game for good. Now it carries on, and says what broke
rep("function loop(t){const dt=min(.08,(t-last)/1000||0);last=t;if(!window.HOLD&&!SK.ff){mlTick(dt);skTick(dt);padTick(dt);step(dt);render()}requestAnimationFrame(loop)}",
"""let snE=null,snN=0;function snBroke(e,w){const m=String(e&&(e.stack||e.message)||e);if(e&&e.name&&/NotAllowed|Abort|NotSupported/.test(e.name)||/play\\(\\)|AudioContext|ResizeObserver/.test(m))return;const t=w+': '+m.replace(/\\s+/g,' ').slice(0,280);if(++snN>300||snE===t)return;snE=t;try{localStorage.snErr=JSON.stringify({t,scn,mode,at:Date.now()})}catch(_){}
let b=document.getElementById('snerr');if(!b){b=document.createElement('div');b.id='snerr';b.style.cssText='position:fixed;left:8px;right:8px;bottom:8px;z-index:99;font:12px/1.35 monospace;color:#f4e3c0;background:rgba(40,8,8,.9);padding:8px 10px;border:1px solid #7a1410;border-radius:4px';document.body.appendChild(b);b.onclick=()=>b.remove()}
b.textContent=(w==='gpu'?'':'Something broke in the game ('+scn+'). Send Noah this line, then tap it away. ')+t;
/* a scene that dies in the dark would leave a black screen for good, so hand the game back */
if(w==='scene'&&mode==='cut'&&+$('#fade').style.opacity>.9){try{tw=[];dl=null;el('#dlg',0);dark=1;shake=0;$('#fade').style.opacity=0;cut(0)}catch(_){}}}
addEventListener('unhandledrejection',e=>snBroke(e.reason,'scene'));cv.addEventListener('webglcontextlost',e=>{e.preventDefault();snBroke('The picture was lost, most likely the device ran short of memory. Reload the page. Your game is saved.','gpu')});
function loop(t){requestAnimationFrame(loop);const dt=min(.08,(t-last)/1000||0);last=t;if(!window.HOLD&&!SK.ff){try{mlTick(dt);skTick(dt);padTick(dt);step(dt)}catch(e){snBroke(e,'step')}try{render()}catch(e){snBroke(e,'draw')}}}""")
# 11. the coroner: two steps every time, and a slow drift your way that never stops
rep("MO.mv={q,x:MO.n<=2?1:0,to:q?[LX[q[0]],LZ[q[1]]]:[pl.x,pl.z],t:-.4,s:0}","MO.mv={q,x:1,to:q?[LX[q[0]],LZ[q[1]]]:[pl.x,pl.z],t:-.4,s:0}")
rep("if(MO.lit>0){MO.lit-=dt;u.hy=lerp(u.hy,","/* and he never quite stands still */if(!MO.mv&&d>1.3){const q=morNext(MO.a,morNear(pl.x,pl.z));if(q){const dx=LX[q[0]]-u.x,dz=LZ[q[1]]-u.z,l=hypot(dx,dz),sp=min(l,.13*dt);if(l>.001){const nx=u.x+dx/l*sp,nz=u.z+dz/l*sp;if(hypot(nx-pl.x,nz-pl.z)>1.3){u.x=nx;u.z=nz}}if(l<.04)MO.a=q}}\nif(MO.lit>0){MO.lit-=dt;u.hy=lerp(u.hy,")
# 3. the scratches on your door: four torn gouges, not four black bars
rep("/* a fly: it walks a little, rests, and takes off when you get close */",
"""/* what was at your door: four gouges raked down the wood, torn pale at the edges, starting above where a man can reach */
const SCRM=rkM(g=>{const X=-1.146,rnd=(i,k)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5453;return v-Math.floor(v)};
for(let c=0;c<4;c++){const y0=2.17-c*.03-(c===3?.11:0),z0=-1.74-c*.1,len=[.98,1.14,1.08,.82][c],ang=.2+.035*c,N=16,P=[];
for(let i=0;i<=N;i++){const u=i/N,l=u*len,bend=.03*Math.sin(u*3.1+c)+.01*Math.sin(u*9+c*2);P.push([y0-l*Math.cos(ang)+bend*Math.sin(ang),z0-l*Math.sin(ang)-bend*Math.cos(ang),(.0035+.0105*Math.pow(Math.sin(Math.PI*Math.pow(u,.62)),.75))*(1+.3*(rnd(i,c)-.5))])}
for(let i=0;i<N;i++){const a=P[i],b=P[i+1],dy=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dy,dz)||1,ny=-dz/l,nz=dy/l,pt=(q,w,x=0)=>[X+x,q[0]+ny*w,q[1]+nz*w];
g.quad(pt(a,-a[2]*2),pt(b,-b[2]*2),pt(b,b[2]*2),pt(a,a[2]*2),[.56+.1*rnd(i,c+1),.41,.27],1,1);
g.quad(pt(a,-a[2],.002),pt(b,-b[2],.002),pt(b,b[2],.002),pt(a,a[2],.002),[.07,.035,.025],1,1);
if(rnd(i,c+7)>.5){const sd=rnd(i,c+3)>.5?1:-1,w=a[2]*2,m=[(a[0]+b[0])/2-.03*rnd(i,c+9),(a[1]+b[1])/2],tip=[X+.001,m[0]+ny*sd*(w+.01+.022*rnd(i,c+11)),m[1]+nz*sd*(w+.01+.022*rnd(i,c+11))];g.quad(pt(a,sd*w,.001),pt(b,sd*w,.001),tip,tip,[.72,.54,.36],1,1)}}}});
/* a fly: it walks a little, rests, and takes off when you get close */""")
rep("if(scn==='hall'&&S.slept)for(let i=0;i<4;i++)draw(MS.cube,'white',mul(T(-1.15,1.72-i*.02,-2.17+i*.115),RX(.16),Sc(.012,1.05-.12*abs(i-1.4),.022)),[.05,.025,.018]);","if(scn==='hall'&&S.slept)draw(SCRM,'white',ID,ONE,.2);")
# 5. if you kill Oscar, the barber shop goes dark
rep("if(d2.win)draw(cubeR,'white',mul(T(13.415,3.86,-3),Sc(.02,1.27,.9)),[.03,.022,.022]);","if(d2.win)draw(cubeR,'white',mul(T(13.415,3.86,-3),Sc(.02,1.27,.9)),[.03,.022,.022]);\nif(S.ros===2)for(const z of[-5.3,-.7])draw(cubeR,'white',mul(T(-13.4,1.1,z),Sc(.02,1.42,1.02)),[.03,.022,.022]);")
# 2. the deputy holding his wound: elbow down at his side, the hand flat on the wound itself
rep("const HWND=D=>{const a=rch(D,xf(bodyM(D).t,[.0,.245,.235]),-1,1.05);","const HWND=D=>{const a=rch(D,xf(bodyM(D).t,[.0,.16,.21]),-1,.15);")
# 4. the deputy in his room: hands on his knees, and one of them comes up when he talks
rep("if(scn==='dep'){bugStep(d2.plate,dt,dPLATE);","""if(scn==='dep'){const p=MP[3];if(!p.hide&&!p.dead&&!p.hold&&p.pose==='sit'&&(p.aR==null||p.aR===DHR||p.aR._d)&&(p.aL==null||p.aL===DHL||p.aL._d)){const k=d2.dtk=lerp(d2.dtk||0,mode==='cut'&&dl?1:0,min(1,dt*3)),w=calm?0:1,R=(s,x,y,z,sp,cu)=>{const a=rch(p,xf(bodyM(p).t,[x,y,z]),s,sp),o=[a[0],a[1],a[2],a[3],0,0,cu,0];o._d=1;return o};
p.aR=R(-1,lerp(-.11,-.2+.02*w*sin(tm*1.7),k),lerp(.07,.3+.025*w*sin(tm*2.3),k),lerp(.34,.3,k),lerp(.12,.3,k),lerp(.3,.15,k));p.aL=R(1,.11,.07,.34,.12,.3)}
bugStep(d2.plate,dt,dPLATE);""")
open(p,'w').write(s);print('p160 ok',len(s))
