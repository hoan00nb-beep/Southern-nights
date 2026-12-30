import json
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
P=open('/home/claude/moc/pack.json').read()
i=s.index("const bodyM=p=>{");s=s[:i]+"const bodyM0=p=>{"+s[i+len("const bodyM=p=>{"):]
j=s.index("\n",i)
s=s[:j]+"""
/* ---- a few of them move the way a real person once did. Recorded at Carnegie Mellon ---- */
const MCP="""+P+""",MCN=['pel','tor','head','thL','shL','ftL','uaL','faL','thR','shR','ftR','uaR','faR'],MC_={},
qm=(w,x,y,z)=>[1-2*(y*y+z*z),2*(x*y+w*z),2*(x*z-w*y),0,2*(x*y-w*z),1-2*(x*x+z*z),2*(y*z+w*x),0,2*(x*z+w*y),2*(y*z-w*x),1-2*(x*x+y*y),0,0,0,0,1],
mcI=t=>{const b=atob(t),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new Int16Array(u.buffer)},
mcS=(c,f,b)=>{const i=floor(f)%c.n,j=(i+1)%c.n,u=f-floor(f),A=(i*13+b)*4,B=(j*13+b)*4,q=c.q;let d=0;for(let k=0;k<4;k++)d+=q[A+k]*q[B+k];const g=d<0?-u:u,v=[0,1,2,3].map(k=>q[A+k]*(1-u)+q[B+k]*g),l=hypot(...v)||1;return qm(v[0]/l,v[1]/l,v[2]/l,v[3]/l)},
mcC=k=>{if(MC_[k])return MC_[k];const c=MC_[k]={n:MCP[k].n,v:MCP[k].v,q:mcI(MCP[k].q),o:mcI(MCP[k].o)},Y=[];for(let i=0;i<c.n;i++){let lo=9;const P=mcS(c,i,0);for(const[s,b]of[[1,3],[-1,8]]){const a=xf(P,[s*.085,0,0]),e=xf(mcS(c,i,b),[0,-.41,0]),d=xf(mcS(c,i,b+1),[0,-.4,0]),F=mcS(c,i,b+2);for(const q of[[0,-.056,-.06],[0,-.056,.16]])lo=min(lo,a[1]+e[1]+d[1]+xf(F,q)[1])}Y.push(-lo)}c.y=Y.map((_,i)=>{let a=0,b=0;for(let j=-2;j<=2;j++){const g=Math.exp(-j*j/2);a+=g*Y[(i+j+c.n)%c.n];b+=g}return a/b});return c},
mcOn=(p,k)=>{if(p.mc&&p.mc.k===k)p.mc.on=1;else p.mc={k,c:mcC(k),f:0,w:0,on:1}},mcOff=p=>{if(p.mc)p.mc.on=0},
/* from how he stands to how they moved, and back */
mxM=(A,B,w)=>{if(w>=.999)return B;const M=A.map((v,i)=>lerp(v,B[i],w));for(const o of[0,4,8]){const l=hypot(M[o],M[o+1],M[o+2])||1,t=lerp(hypot(A[o],A[o+1],A[o+2]),hypot(B[o],B[o+1],B[o+2]),w)/l;M[o]*=t;M[o+1]*=t;M[o+2]*=t}return M},
mcTick=(p,dt)=>{const m=p.mc;if(!m)return;m.w=clamp(m.w+(m.on?1:-1)*dt*3.2);if(!m.on&&m.w<=0){p.mc=null;return}const d=m.x==null?0:hypot(p.x-m.x,p.z-m.z);m.x=p.x;m.z=p.z;m.f+=m.c.v>.1?min(d,.3)*15/(m.c.v*.96*p.h):dt*15;if(m.f>1e6)m.f=0},
mcBody=(p,b)=>{const m=p.mc,c=m.c,f=m.f,w=ease(m.w),h=p.h,R=RY(p.yaw),G=k=>mul(R,mcS(c,f,k)),at=(P,M)=>mul(T(...P),M,Sc(h)),i=floor(f)%c.n,j=(i+1)%c.n,u=f-floor(f),O=[0,1].map(k=>lerp(c.o[i*2+k],c.o[j*2+k],u)/32767*.3*.96*h),d=xf(R,[O[0],0,O[1]]),H=[p.x+d[0],lerp(c.y[i],c.y[j],u)*h+(p.y||0),p.z+d[2]],
t=mxM(b.t,at(H,G(1)),w),pel=at(H,G(0)),r=mxM(b.r,mul(pel,T(0,-.86,0)),w),nk=xf(at(H,G(1)),[0,.6+(p.nk||0),-.01]),hd=mxM(b.hd,mul(at(nk,mul(G(2),RY(p.hy||0),RZ(p.hr||0),RX(p.hp||0))),Sc(p.hs),T(0,p.f.ry*.94,.02)),w);m.L={};
for(const[s,o]of[[1,3],[-1,8]]){const A=at(xf(pel,[s*.085*p.w,0,0]),G(o)),K=at(xf(A,[0,-.41,0]),G(o+1)),F=at(xf(K,[0,-.4,0]),G(o+2)),B=at(xf(at(H,G(1)),[s*(p.round?.192:.215)*p.w,p.round?.475:.5,0]),G(o+3)),E=at(xf(B,[0,-.3,0]),G(o+4));m.L[s]={A,K,F,B,E}}
return{r,hip:lerp(b.hip,.86,w),t,hd}},
bodyM=p=>{const b=bodyM0(p);return p.mc&&p.mc.w>.001?mcBody(p,b):b},mcL=(p,s,k,M)=>p.mc&&p.mc.w>.001&&p.mc.L?mxM(M,p.mc.L[s][k],ease(p.mc.w)):M;
/* he drags his fingers down the seam, slow, and starts over */
const scrA=p=>{const c=(tm%1.9)/1.9,u=c<.68?ease(c/.68):1-ease((c-.68)/.32),a=reach(p,xf(bodyM0(p).hd,[lerp(-.122,-.088,u),lerp(-.07,-.15,u),lerp(.05,.085,u)]));return[a[0],a[1],a[2],.3,lerp(.46,.4,u),-.4,lerp(.14,.4,u),0]};
"""+s[j+1:]
# limbs
r("A=mul(r,T(s*.085*w+J.sx,hip,0),RZ(-J.sx/.83*(1-k0)+(p.flo?s*.16:0)),RX(-(p.flo?s>0?2.02:1.5:a))),K=mul(A,T(0,-.41,0),RX(-k));","A=mcL(p,s,'A',mul(r,T(s*.085*w+J.sx,hip,0),RZ(-J.sx/.83*(1-k0)+(p.flo?s*.16:0)),RX(-(p.flo?s>0?2.02:1.5:a)))),K=mcL(p,s,'K',mul(A,T(0,-.41,0),RX(-k)));")
import re
def wrap(start,key):
    global s
    assert s.count(start)==1,(start,s.count(start));i=s.index(start);eq=start.index('=')+1;j=i+eq;d=0;k=j
    while True:
        ch=s[k]
        if ch in'([{':d+=1
        elif ch in')]}':
            d-=1
        elif ch in',;' and d==0:break
        k+=1
    s=s[:j]+f"mcL(p,s,'{key}',"+s[j:k]+")"+s[k:]
wrap("ft=mul(K,","F");wrap("B=mul(t,T(s*(p.round?.192:.215)*w","B");wrap("E=mul(B,T(0,-.3,0),RY(s*tw),RX(-e))","E")
# the broom
r("if(p.bun){dr(","if(p===osc&&p.brm&&p.handL&&p.grip){const W=p.mc?ease(p.mc.w):0,a=p.handL,b=p.grip,hi=a[1]>b[1]?a:b,lo=a[1]>b[1]?b:a,d0=norm(sub(lo,hi)),d1=[d0[0],min(d0[1],-.62),d0[2]],d=p.bd=norm((p.bd||d1).map((v,m)=>lerp(v,d1[m],.3))),L=min(1.5,(hi[1]-.05)/max(.15,-d[1])),st=BRL[0].map((v,m)=>lerp(v,hi[m]-d[m]*.18,W)),e=BRL[1].map((v,m)=>lerp(v,hi[m]+d[m]*L,W)),M=(p0,p1)=>{const f=norm(sub(p1,p0)),x=norm(cross([.01,0,1],f)),z=cross(x,f);return[x[0],x[1],x[2],0,-f[0],-f[1],-f[2],0,-z[0],-z[1],-z[2],0,p0[0],p0[1],p0[2],1]},dd=norm(sub(e,st));draw(MS.tube,'grain',mul(M(st,e),Sc(.028,hypot(...sub(e,st))/1.03,.028)),[.62,.45,.28]);for(let k=-3;k<=3;k++)draw(MS.tube,'grain',mul(M(e,e.map((v,m)=>v+dd[m]*.1)),RZ(k*.13),T(0,.06,0),Sc(.045,.3,.05)),[.75,.58,.3])}if(p.bun){dr(")
r("function animate(p,dt){","const BRL=[[1.75,1.28,-3.32],[1.62,.07,-2.86]];\nfunction animate(p,dt){if((p.scr||p._sc)&&p.J){const k=p.scr&&!(p.walk>.05)&&p.pose!=='sit'?1:0;if(k)p.aR=scrA(p);else if(p._sc)p.aR=null;p._sc=k}mcTick(p,dt);")
# who does what
r("n.aR=tm%7.5<2.7?[1.3+sin(tm*13)*.07,2.25,-.5]:null","n.scr=tm%10.5<4.6?1:0;else if(n.walk>0)n.scr=0")
r("n.aR=[1.3,2.25,-.5];await say(n.name,'It\\'s coming loose. It always does.');n.aR=null;","n.scr=1;await wait(1.6);await say(n.name,'It\\'s coming loose. It always does.');n.scr=0;")
r("n.aR=[1.3,2.25,-.5];await tween(1,t=>{n.aR=[1.3+sin(tm*13)*.07,2.25,-.5];look()});n.aR=null;","n.scr=1;await tween(2.7,()=>look());n.scr=0;await tween(.4,()=>look());")
r("q.p=q.h?R(1.5,2.8):R(5,9)}n.aR=q.h&&q.p<2.2?[1.3+sin(tm*13)*.07,2.25,-.5]:null;const sp=q.h?0:1.62;","q.p=q.h?R(2.6,4):R(5,9)}n.scr=q.h&&q.p<3.2?1:0;if(q.h)mcOff(n);else mcOn(n,'nob');const sp=q.h?0:1.2;")
r("k=clamp((7.6-d)/3);","k=clamp((9.6-d)/3.2);")
r("if(d<4.6){void turned();return}","if(d<6.4){void turned();return}")
r("async function turned(){const me=run,n=MP[4];cut(1);","async function turned(){const me=run,n=MP[4];mcOff(n);n.scr=0;cut(1);")
r("function goHome(m){","function goHome(m){m.scr=0;m.mc=null;")
r("m.x=lerp(1.55,.92,u);m.z=lerp(-1.15,.55,u);m.walk=1;gait(m,.8,dtNow);","m.x=lerp(1.55,.92,u);m.z=lerp(-1.15,.55,u);m.walk=1;mcOn(m,'band');gait(m,.8,dtNow);")
r(".then(()=>m.walk=0);const reachy=",".then(()=>{m.walk=0;mcOff(m)});const reachy=")
r("if(scn==='cel')pen(dt);","if(scn==='bsh'){const go=mode==='play'&&!osc.hide&&!osc.ill&&osc.pose==='stand'&&!(osc.walk>.05);osc.brm=!osc.hide&&mode!=='title'?1:0;go?mcOn(osc,'osc'):mcOff(osc)}if(scn==='sal'){const m=MP[0];dl&&dl.who===m.name&&m.pose==='stand'&&!m.hide&&mode!=='cards'?mcOn(m,'talk'):mcOff(m)}if(scn==='cel')pen(dt);")
r("const OSC0={","const OSC0={mc:null,")
# credits
i=s.index("Kevin MacLeod",s.index('id="credits"'));k=s.rfind("<h2>",0,i);assert k>0
s=s[:k]+"<h2>Movement</h2><p>Some of the movement was recorded from real people. The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.</p>"+s[k:]
# ---- the journal: what's done gets scratched out, and it stays on the page
r("function jTick(){const t={},first=!S.jt;let up=[];for(const[k,,f]of JR){const v=f();t[k]=v?v.d?'*'+v.d:v[0]:'';if(!first&&t[k]&&t[k]!==S.jt[k])up.push(k)}S.jt=t;","function jTick(){const t={},first=!S.jt,W=S.jw||{};let up=[];for(const[k,,f]of JR){const v=f();t[k]=v?v.d?'*'+v.d:v[0]:'';if(!first&&t[k]&&t[k]!==S.jt[k])up.push(k);const o=!first&&S.jt[k];if(o&&o!==t[k]&&o[0]!=='*'&&k!=='rule'&&!S.jo.some(q=>q[1]===o))S.jo.push([W[k]||jWho(k),o])}S.jw=Object.fromEntries(JR.map(q=>[q[0],jWho(q[0])]));S.jt=t;")
r("lg:[],smk:null","lg:[],jo:[],jw:null,smk:null")
r("jl:S.jl,lg:[...S.lg],","jl:S.jl,lg:[...S.lg],jo:S.jo.map(q=>[...q]),")
r("jl:d.jl||'',jt:null,","jl:d.jl||'',jo:Array.isArray(d.jo)?d.jo.map(q=>[...q]):[],jw:null,jt:null,")
r("B.append(h);for(const z of c.o.todo)","B.append(h);for(const z of S.jo.filter(q=>q[0]===c.id).slice(-6))B.append(E('p',z[1],'sx'));for(const z of c.o.todo)")
r("L.push({n:nm(),o,","L.push({id,n:nm(),o,")
r("#jour p.dn{color:#5d432c;font-size:19px}","#jour p.dn{color:#5d432c;font-size:19px}#jour p.sx{color:#6b4d33;font-size:19px;text-align:left;text-decoration:line-through 2px #23130ccc}")
r("'The doctor needs his elixir. The undertaker keeps it for him, right across the street.'","'The doctor needs his elixir. The undertaker keeps it for him, right across the street. His name\\'s on the label.'")
r("n.open=1;n.aR=[1.3,2.25,-.5];await tween(.7,t=>{n.hp=-.62*t;n.hr=.22*t});n.aR=null;","n.open=1;/* tilt his head */await tween(.7,t=>{n.hp=-.62*t;n.hr=.22*t});")
open(p,'w').write(s)
