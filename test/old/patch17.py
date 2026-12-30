p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# ---------- tracks that end in the weeds
i=s.index("const track0=(w,z,L)=>{");j=s.index("\n",i)
s=s[:i]+"""const weeds=(w,x,z,n,q=0)=>{for(let i=0;i<n;i++)at(mul(T(x+((i*37+q)%19-9)*.045,0,z+((i*23+q)%17-8)*.05),RY(i*1.9),RX(.12+(i%5)*.11)),()=>w.lathe([[.018,0],[.002,.28+((i*13+q)%7)*.075]],3,[.42+(i%3)*.05,.33,.2]))};
/* laid a long time ago, and never finished */
const track0=(w,z,E,L=46)=>{for(let i=0;;i++){const x=E-.5-i*.72;if(x<-L)break;if(i===1||i===4)continue;const k=max(0,1-i*.2);at(mul(T(x,-.02,z+k*.25*((i%2)*2-1)),RY(((i*13+3)%7-3)*.02+k*.5*((i%2)*2-1)),RZ(k*.06)),()=>w.box(0,0,0,.25,.1,2.15,[.4+((i*7)%5)*.02,.3,.24],1))}
for(const e of[-1,1]){const X=E-(e>0?1.1:.2),B=2.4;w.box((X-B-L)/2,.1,z+e*.6,X-B+L,.09,.09,[.95,.62,.5],1);at(mul(T(X-B,.1,z+e*.6),RY(-e*.09),RZ(e>0?.2:.05)),()=>w.box(B/2,0,0,B,.09,.09,[.9,.55,.42],1))}
for(let i=0;i<20;i++)weeds(w,E+.6-i*.42+((i*7)%5)*.12,z+((i*29)%13-6)*.17,i<9?8:4,i*3);for(let i=0;i<8;i++)weeds(w,E+.3+(i%4)*.35,z-1+i*.3,9,i*7)};"""+s[j:]
r("track0(w,19.35,46);","track0(w,20.4,2.7);")
r("tree(w,e*(5.6+((i*37)%23)*.95),24.5+((i*29)%31)*.8,5.5+(i*11)%5,i)}","tree(w,e*(5.6+((i*37)%23)*.95),25+((i*29)%31)*.8,5.5+(i*11)%5,i)}for(let i=0;i<26;i++)tree(w,-25+i*2+((i*7)%5)*.2,45+((i*13)%9)*.9,7+(i*7)%4,i+3);")
r("at(mul(T(-6.5-i*1.1,0,21+i%2),RZ((i%3-1)*.12))","at(mul(T(-6.5-i*1.1,0,23+i%2),RZ((i%3-1)*.12))")
r("track0(w,3.4,30);","track0(w,3,4.2,30);")
r("Tracks run right up to the gate. Train quits nine mile short. Nobody\\'ll say why. Deal.","Railroad stops nine mile short of here. Nobody\\'ll say why. Deal.")
# ---------- forest: a clear line to the window, a path that doesn't flicker
i=s.index("for(let i=0;i<34;i++){const a=i*1.5-1.5,b=a+1.5;");j=s.index("\n",i);s=s[:i]+s[j:]
r("tree(w,x,z,5.5+(i*11)%5,i);if(o<7)","if(abs(x-1.85*z/OZ)<.95)continue;tree(w,x,z,5.5+(i*11)%5,i);if(o<7)")
r("const owin=mk(","const pathM=mk(d=>{for(let i=0;i<35;i++){const a=i*1.5-1.5,b=a+1.5;d.quad([path(a)-.75,.012,a],[path(b)-.75,.012,b],[path(b)+.75,.012,b],[path(a)+.75,.012,a],[.95,.8,.7],1,1)}}),owin=mk(")
r("for(const[t,m]of SC.out.g)draw(m,t);for(const[t,m]of SC.out.sg)draw(m,t);","for(const[t,m]of SC.out.g)draw(m,t);gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(-1,-6);draw(pathM,'dirt');gl.disable(gl.POLYGON_OFFSET_FILL);for(const[t,m]of SC.out.sg)draw(m,t);")
r("draw(skyM,'white',T(cam.x,0,cam.z));gl.uniform1f(U.fd,.05)","draw(skyM,'white',mul(T(cam.x,0,cam.z),Sc(1,2.6,1)));gl.uniform1f(U.fd,.05)")
i=s.index("draw(owin,'win',T(owx,1.1,OZ-.16)");j=s.index("gl.uniform1f(U.fd,.05);drift()}",i)
s=s[:i]+"""{const D=hypot(cam.x-1.85,cam.z-OZ),k=max(1,D/17);draw(owin,'win',mul(T(1.85,1.63,OZ-.16),Sc(k),T(-.55,-.53,0)),[1.2*fl,1.05*fl,.9*fl],1);
if(S.wx!=null){const x=S.wx-.55,c=[.05,.025,.02],M=mul(T(1.85,1.63,OZ-.17),Sc(k));if(x>-.85&&x<.85){const h=clamp(x,-.52,.52);draw(MS.ball,'white',mul(M,T(h,.14,-.02),Sc(.14,.18,.01)),c,1);draw(MS.ball,'white',mul(M,T(h,-.4,-.01),Sc(clamp(.56-abs(h),.05,.32),.36,.01)),c,1)}}}"""+s[j:]
# ---------- find the queen, rebuilt
i=s.index("#lab .m{position:absolute");j=s.index("\n",i);s=s[:i]+"#lab canvas{position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated}#lab .pk,#lab .pk:disabled{position:absolute;padding:0;min-height:0;opacity:1;background:none;border:0;box-shadow:none}#lab .pk:focus-visible{outline:3px solid var(--tallow)}"+s[j:]
i=s.index("#lab .m,#lab .m:disabled{");j=s.index("\n",i);s=s[:i]+s[j+1:]
i=s.index("const dolores=()=>lesson(");j=s.index("const tully=()=>lesson(")
s=s[:i]+r"""/* the queen's table: three bent cards and a pair of quick hands */
let QG=null;const QA={};
function qArt(){if(QA.q)return;const w=140,h=199,mkc=f=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');f(x);return c},F="'IM Fell English',Georgia,serif",
paper=x=>{x.fillStyle='#1a1010';x.fillRect(0,0,w,h);x.fillStyle='#ece1c6';x.fillRect(4,4,w-8,h-8);for(let i=0;i<260;i++){x.fillStyle=`rgba(90,60,30,${R(.02,.1)})`;x.fillRect(R(4,w-6),R(4,h-6),R(1,4),R(1,2))}},
corner=(x,t,p,k)=>{x.fillStyle=k;x.textAlign='center';for(const s of[0,1]){x.save();if(s){x.translate(w,h);x.rotate(PI)}x.font='30px '+F;x.fillText(t,20,33);x.font='22px Georgia,serif';x.fillText(p,20,54);x.restore()}},
half=(x,g)=>{x.save();x.beginPath();x.rect(34,20,w-68,h/2-20);x.clip();x.fillStyle='#d9c79c';x.fillRect(34,20,w-68,90);x.fillStyle='#17100f';x.beginPath();x.ellipse(70,66,27,33,0,0,7);x.fill();x.fillRect(43,66,54,40);
x.fillStyle='#8f1a14';x.beginPath();x.moveTo(36,100);x.lineTo(56,88);x.lineTo(84,88);x.lineTo(104,100);x.fill();x.fillStyle='#d8b23a';for(let i=0;i<5;i++){x.beginPath();x.arc(50+i*10,93+(i%2)*3,2.6,0,7);x.fill()}
x.fillStyle='#efe4d4';x.fillRect(63,78,14,14);x.beginPath();x.ellipse(70,65,17,23,0,0,7);x.fill();x.fillStyle='rgba(90,40,40,.28)';x.beginPath();x.ellipse(60,71,5,8,0,0,7);x.ellipse(80,71,5,8,0,0,7);x.fill();
x.fillStyle='#0b0606';for(const e of[-1,1]){x.beginPath();x.ellipse(70+e*7.5,62,4.6,g?5.6:3.6,e*.15,0,7);x.fill()}x.fillStyle='#fff';for(const e of[-1,1])x.fillRect(69+e*7.5,g?61:62,2,2);x.strokeStyle='#5a3a30';x.lineWidth=1.4;x.beginPath();x.moveTo(70,64);x.lineTo(68,72);x.lineTo(71,73);x.stroke();
if(g){x.fillStyle='#4d0b08';x.beginPath();x.moveTo(56,72);x.quadraticCurveTo(70,79,84,72);x.quadraticCurveTo(70,92,56,72);x.fill();x.fillStyle='#f3ead2';for(let i=0;i<8;i++)x.fillRect(59+i*2.8,75+sin(i/7*PI)*1.8,2,4)}else{x.fillStyle='#a3211a';x.beginPath();x.moveTo(64,79);x.quadraticCurveTo(70,75.5,76,79);x.quadraticCurveTo(70,83,64,79);x.fill()}
x.fillStyle='#d8b23a';x.beginPath();x.moveTo(50,47);for(let i=0;i<5;i++){x.lineTo(50+i*10-1+1,30-(i===2?7:0));if(i<4)x.lineTo(55+i*10,41)}x.lineTo(90,47);x.fill();x.fillStyle='#a3211a';for(let i=0;i<4;i++)x.fillRect(53+i*10,42,4,4);x.restore()},
queen=g=>mkc(x=>{paper(x);x.strokeStyle='#a3211a';x.lineWidth=2;x.strokeRect(33,19,w-66,h-38);half(x,g);x.save();x.translate(w,h);x.rotate(PI);half(x,g);x.restore();x.strokeStyle='#d8b23a';x.lineWidth=3;x.beginPath();x.moveTo(34,h/2);x.lineTo(w-34,h/2);x.stroke();corner(x,'Q','♥','#a3211a')});
QA.q=queen(0);QA.g=queen(1);QA.f=mkc(x=>{paper(x);corner(x,'4','♠','#1a1010');x.font='44px Georgia,serif';for(const[a,b,k]of[[50,62,0],[90,62,0],[50,150,1],[90,150,1]]){x.save();x.translate(a,b);if(k)x.rotate(PI);x.fillText('♠',0,k?26:14);x.restore()}});
QA.b=mkc(x=>{x.fillStyle='#1a1010';x.fillRect(0,0,w,h);x.fillStyle='#e6d8b8';x.fillRect(4,4,w-8,h-8);x.fillStyle='#6a1713';x.fillRect(10,10,w-20,h-20);x.strokeStyle='rgba(236,220,180,.34)';x.lineWidth=2;x.save();x.beginPath();x.rect(10,10,w-20,h-20);x.clip();for(let i=-200;i<340;i+=13){x.beginPath();x.moveTo(i,0);x.lineTo(i+h,h);x.moveTo(i+h,0);x.lineTo(i,h);x.stroke()}x.restore();
x.fillStyle='#6a1713';x.beginPath();x.ellipse(w/2,h/2,33,24,0,0,7);x.fill();x.fillStyle='#e6d8b8';x.beginPath();x.moveTo(42,h/2);x.quadraticCurveTo(w/2,h/2-26,98,h/2);x.quadraticCurveTo(w/2,h/2+26,42,h/2);x.fill();x.fillStyle='#6a1713';x.beginPath();x.arc(w/2,h/2,10,0,7);x.fill();x.fillStyle='#140808';x.beginPath();x.arc(w/2,h/2,5,0,7);x.fill()})}
const QX=[-1.2,0,1.2];
function qNew(L){qArt();L.innerHTML='';const v=document.createElement('canvas');v.setAttribute('aria-hidden','true');L.append(v);const g=QG={L,v,x:v.getContext('2d'),t:0,sh:0,red:0,bits:[],hold:[null,null],press:null,h:[-1,1].map(s=>({s,x:s*1.5,y:-2.6})),c:[0,1,2].map(i=>({q:i===0,x:QX[i],y:-3.2,z:0,r:0,f:1,gl:0,hv:0,tr:[]})),sl:[0,1,2]};
g.pk=[0,1,2].map(i=>{const b=document.createElement('button');b.className='pk';b.disabled=true;b.setAttribute('aria-label',['Left card','Middle card','Right card'][i]);b.onpointerenter=b.onfocus=()=>{if(!b.disabled)g.hov=i};b.onpointerleave=b.onblur=()=>{if(g.hov===i)g.hov=null};L.append(b);return b});return g}
/* one card, drawn in strips so it can bend and turn over */
function qCard(g,c,a=1){const x=g.x,U=g.u,z=c.z+c.hv*.3,s=1+z*.17,px=g.cx+c.x*U,py=g.cy+(c.y-z*.36)*U,w=U*s,h=U*1.42*s,k=cos(c.f*PI),im=c.f>.5?QA.b:c.q?(c.g?QA.g:QA.q):QA.f,sw=max(.025,abs(k)),e=sin(c.f*PI),N=10;
if(a===1){x.save();x.translate(g.cx+c.x*U+U*(.05+z*.16),g.cy+c.y*U+U*(.07+z*.2));x.rotate(c.r);x.fillStyle=`rgba(0,0,0,${.42-.16*min(1,z)})`;const q=1+z*.05;x.fillRect(-U*sw*q/2,-U*.71*q,U*sw*q,U*1.42*q);x.restore()}
x.save();x.globalAlpha=a;x.translate(px,py);x.rotate(c.r);if(c.gl>0){x.fillStyle=`rgba(238,200,92,${c.gl*.9})`;const o=U*.055;x.fillRect(-w*sw/2-o,-h/2-o-U*.04,w*sw+o*2,h+o*2+U*.02)}
for(let i=0;i<N;i++){const u=i/N,m=(i+.5)/N*2-1,b=-(1-m*m)*U*(.045+.05*z)*(1-e*.6),hh=h*(1+m*e*.13),X=(u-.5)*w*sw,ww=w*sw/N+.8;x.drawImage(im,u*140,0,14,199,X,-hh/2+b,ww,hh);if(a===1){const d=(m>0?m*m*.2:m*m*.07)+e*.28;x.fillStyle=`rgba(20,6,4,${d})`;x.fillRect(X,-hh/2+b,ww-.8,hh)}}x.restore()}
/* her hand: lace cuff, long fingers, red nails */
function qHand(g,h){const x=g.x,U=g.u,X=g.cx+h.x*U,Y=g.cy+h.y*U,s=h.s;if(Y<-U*.7)return;x.save();x.translate(X,Y);x.rotate(clamp(-h.x*.16,-.4,.4)+s*.06);x.lineCap='round';x.fillStyle='#1c0d12';x.beginPath();x.moveTo(-U*.23,-U*.52);x.lineTo(U*.23,-U*.52);x.lineTo(U*.4,-U*4);x.lineTo(-U*.4,-U*4);x.fill();
x.fillStyle='#d3a183';x.fillRect(-U*.12,-U*.56,U*.24,U*.2);x.beginPath();x.ellipse(0,-U*.27,U*.225,U*.21,0,0,7);x.fill();
x.fillStyle='#0f0709';for(let i=0;i<6;i++){x.beginPath();x.arc((-.2+i*.08)*U,-U*.5,U*.055,0,7);x.fill()}
const fing=(a,b,c,d,w)=>{x.strokeStyle='#8d5a46';x.lineWidth=U*(w+.03);x.beginPath();x.moveTo(a*U,b*U);x.lineTo(c*U,d*U);x.stroke();x.strokeStyle='#dcab8d';x.lineWidth=U*w;x.stroke();x.fillStyle='#a3211a';x.beginPath();x.ellipse(c*U,d*U+U*.012,U*w*.36,U*w*.55,0,0,7);x.fill()};
fing(-s*.17,-.3,-s*.3,.0,.085);for(let i=0;i<4;i++){const o=(-.15+i*.1);fing(o,-.2,o*1.15,.13+(i===1||i===2?.05:i===(s>0?3:0)?-.05:0),.082)}x.restore()}
function qTick(dt){const g=QG,L=g.L;if(!g.v.isConnected){QG=null;return}g.t+=dt;const W=L.clientWidth,H=L.clientHeight;if(!W||!H)return;if(g.v.width!==W||g.v.height!==H){g.v.width=W;g.v.height=H}const x=g.x,U=g.u=min(W/3.85,H/2.3,132);g.cx=W/2;g.cy=H*.56;
for(const c of g.c){c.tr.push([c.x,c.y,c.z,c.r]);if(c.tr.length>4)c.tr.shift();const hv=g.hov!=null&&g.c[g.sl.indexOf(g.hov)]===c&&!g.pk[g.hov].disabled?1:0;c.hv+=(hv-c.hv)*min(1,dt*14)}
g.h.forEach((h,i)=>{const c=g.hold[i],to=c?[c.x,c.y-(c.z)*.36-.6]:g.rest||[h.s*1.05,-1.25],k=1-exp(-dt*(c?46:9));h.x+=(to[0]-h.x)*k;h.y+=(to[1]-h.y)*k});
const sh=calm?0:g.sh*U*.05;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.translate(R(-sh,sh),R(-sh,sh));g.sh=max(0,g.sh-dt*3);
/* the cloth she works on */
{const a=U*1.93,b=U*.98;x.fillStyle='#3d0f12';x.fillRect(g.cx-a,g.cy-b,a*2,b*2);x.strokeStyle='#8a6a2e';x.lineWidth=max(1,U*.025);x.strokeRect(g.cx-a+U*.07,g.cy-b+U*.07,a*2-U*.14,b*2-U*.14);x.strokeStyle='rgba(0,0,0,.28)';x.lineWidth=1;for(const q of QX)x.strokeRect(g.cx+(q-.5)*U,g.cy-U*.71,U,U*1.42)}
const o=[...g.c].sort((a,b)=>a.z-b.z);for(const c of o){const a=c.tr[0],v=hypot(c.x-a[0],c.y-a[1]);if(!calm&&v>.28)c.tr.slice(0,3).forEach((q,i)=>qCard(g,{...c,x:q[0],y:q[1],z:q[2],r:q[3],hv:0,gl:0},.08+.07*i));qCard(g,c)}
for(const h of g.h)qHand(g,h);
for(const b of g.bits){b.t+=dt;b.vy+=b.g*dt;b.x+=b.vx*dt;b.y+=b.vy*dt;const k=abs(cos(b.t*b.w));x.fillStyle=b.k;x.beginPath();x.ellipse(g.cx+b.x*U,g.cy+b.y*U,U*b.s*max(.15,k),U*b.s,0,0,7);x.fill()}g.bits=g.bits.filter(b=>b.t<b.l);
if(g.red>0){x.fillStyle=`rgba(163,33,26,${g.red*.4})`;x.fillRect(-9,-9,W+18,H+18);g.red-=dt*1.6}
g.pk.forEach((b,i)=>{b.style.left=g.cx+(QX[i]-.58)*U+'px';b.style.top=g.cy-U*.95+'px';b.style.width=U*1.16+'px';b.style.height=U*1.85+'px'})}
const eo=t=>1-(1-t)**3,eb=t=>1+2.2*(t-1)**3+1.2*(t-1)**2;
const thud=()=>{A.card();A.t(110,.05,.18,'sine',60)},whip=(p=1)=>A.n(.09,.16,2600*p,700,'bandpass');
const turn=(c,to,d=.24)=>{const f=c.f,z=c.z;whip();return tween(d,t=>{c.f=lerp(f,to,t);c.z=z+.55*sin(t*PI)})};
/* cards come off the top of the deck, spinning */
async function qDeal(g){g.sl=shuf([0,1,2]);g.rest=[0,-.95];for(const c of g.c)Object.assign(c,{y:-3.2,f:1,gl:0,g:0,z:.8,x:0});const o=g.c.map((c,i)=>[c,g.sl[i]]).sort((a,b)=>a[1]-b[1]);
await wait(.18);for(const[c,k]of o){whip(1.3);const r=R(2.2,3.4)*(k===0?-1:1);tween(.34,t=>{c.x=lerp(0,QX[k],t);c.y=lerp(-1.7,0,t);c.z=.8*(1-t);c.r=calm?0:r*(1-t)},eo).then(thud);await wait(.13)}await wait(.32);g.rest=null;for(const[c]of o){turn(c,0,.26);await wait(.09)}await wait(.3)}
const shuf=a=>{for(let i=a.length-1;i>0;i--){const j=floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const qGrab=(g,a,b)=>{const[l,r]=a.x<=b.x?[a,b]:[b,a];if(!(g.hold.includes(a)&&g.hold.includes(b)))g.hold=[l,r]};
/* the shuffle. a goes over the top, b slides under */
async function qSwap(g,i,j,d,fake){const a=g.c[i],b=g.c[j],A0=a.x,B0=b.x,w=abs(A0-B0)/1.2,s=B0>A0?1:-1;qGrab(g,a,b);whip(R(.8,1.3));await tween(d,t=>{const m=fake?.42*sin(t*PI):t,q=sin(t*PI);a.x=lerp(A0,B0,m);b.x=lerp(B0,A0,m);a.y=-(.34+.16*w)*q;b.y=(.2+.12*w)*q;a.z=.95*q;b.z=.22*q;a.r=calm?0:s*.2*q;b.r=calm?0:s*.13*q},t=>t*t*(3-2*t));for(const c of[a,b])c.y=c.z=c.r=0;if(!fake)[g.sl[i],g.sl[j]]=[g.sl[j],g.sl[i]];thud()}
async function qRing(g,dir,d){const f=g.c.map(c=>c.x),n=g.sl.map(k=>(k+dir+3)%3);qGrab(g,g.c[g.sl.indexOf(0)],g.c[g.sl.indexOf(2)]);whip(1.4);await tween(d,t=>{const q=sin(t*PI);g.c.forEach((c,i)=>{const far=abs(n[i]-g.sl[i])===2;c.x=lerp(f[i],QX[n[i]],t);c.y=far?-.62*q:.2*q;c.z=far?1.05*q:.25*q;c.r=calm?0:(far?-dir*.28:dir*.1)*q})},t=>t*t*(3-2*t));g.sl=n;for(const c of g.c)c.y=c.z=c.r=0;thud()}
/* all three into one pile, then out again */
async function qPile(g,d){const f=g.c.map(c=>c.x),o=shuf([0,1,2]);qGrab(g,g.c[g.sl.indexOf(0)],g.c[g.sl.indexOf(2)]);whip();await tween(d,t=>g.c.forEach((c,i)=>{c.x=lerp(f[i],(g.sl[i]-1)*.34,t);c.z=.1+g.sl[i]*.12*t}));const h=g.c.map(c=>c.x),n=g.sl.map(k=>o[k]);thud();await wait(.1);whip(1.3);await tween(d*1.5,t=>g.c.forEach((c,i)=>{c.x=lerp(h[i],QX[n[i]],t);c.y=(n[i]===1?.12:-.16)*sin(t*PI);c.z=(.1+g.sl[i]*.12)*(1-t)}),t=>t*t*(3-2*t));g.sl=n;for(const c of g.c)c.y=c.z=0;thud()}
async function qShuffle(g){const l=S.sleight,n=5+l,d0=max(.2,.37-.032*l);let last=-1,fk=0,pile=0;for(let i=0;i<n;i++){const d=max(.18,d0*lerp(1.05,.8,i/(n-1))),k=random();if(l>=4&&!pile&&i>1&&k<.22){pile=1;await qPile(g,d*1.05)}else if(i&&k<.2+.03*l)await qRing(g,random()<.5?1:-1,d*1.3);else{/* mostly she moves the queen. Never the same two twice running */
let p;do p=random()<.72?pick([[0,1],[0,2]]):[1,2];while(p[0]*3+p[1]===last);last=p[0]*3+p[1];if(random()<.5)p=[p[1],p[0]];const fake=i>1&&fk<1+(l>3)&&random()<.16;if(fake){fk++;last=-1}await qSwap(g,p[0],p[1],fake?d*.8:d,fake)}await wait(.025)}g.hold=[null,null]}
const spill=(g,X,Y,n)=>{for(let i=0;i<n;i++)g.bits.push({t:0,l:1.5,x:X+R(-.2,.2),y:Y,vx:R(-1.5,1.5),vy:R(-3.8,-1.8),g:8,w:R(6,14),s:R(.05,.085),k:pick(['#e3c566','#c99a3a','#f3e0a0'])})};
const dolores=()=>lesson(PE.dol,-4.6,3.05,async st=>{const D=PE.dol;talk(S.dol?'Back for more? Find the lady.':'New hands. I can tell. Find the queen three times my way and those fingers will learn something.',330);S.dol=1;const g=qNew($('#lab'));let dealt=0;
while(1){if(S.sleight>=6&&!S.demo){talk('Nothing left to teach you, honey. Go rob somebody.',330);await choose([['up','Get up']]);QG=null;return}
const go=dealt?null:qDeal(g);const k=await choose([['play','Find the queen',`$${fee()} in. Win: Sleight +1`],['up','Get up']]);if(k==='up'){QG=null;return}const f=fee();await go;if(dealt){g.rest=[0,-.5];g.c.forEach(c=>{const x0=c.x,r0=c.r;tween(.24,t=>{c.x=lerp(x0,0,t);c.y=-3.2*t*t;c.z=.4;c.r=r0*(1-t)},t=>t)});whip(.8);await wait(.3);await qDeal(g)}dealt=1;$('#talk').textContent='Watch the queen.';const q=g.c[0];
/* she holds the queen up, then everybody goes face down */
g.hold=[q.x<=0?q:null,q.x>0?q:null];await wait(.12);await tween(.26,t=>{q.z=.95*t;q.gl=t;q.r=calm?0:.07*sin(t*PI)},eb);await tween(.55,t=>{q.r=calm?0:.05*sin(t*PI*2)},t=>t);await tween(.16,t=>{q.z=.95*(1-t);q.gl=1-t});q.r=0;thud();g.hold=[null,null];
tween(.4,t=>D.hp=.3*t);for(const i of[0,1,2]){turn(g.c[g.sl.indexOf(i)],1,.22);await wait(.07)}await wait(.3);await qShuffle(g);
talk('Well? Where is she?',330);tween(.4,t=>D.hp=.3*(1-t));const at=await new Promise(r=>g.pk.forEach((b,i)=>{b.disabled=false;b.onclick=()=>r(i)}));g.hov=null;g.pk.forEach(b=>b.disabled=true);const c=g.c[g.sl.indexOf(at)],win=c===q;
/* a corner first, then the rest of it */
A.t(62,.2,.35,'sine',44);await tween(.42,t=>{c.z=.8*t;c.f=1-.3*t;c.r=calm?0:-.06*t},eo);A.t(62,.2,.35,'sine',44);await wait(.34);whip(1.5);if(!win)q.g=1;await tween(.13,t=>c.f=.7*(1-t),t=>t);thud();
if(win){tween(.2,t=>c.gl=t);spill(g,c.x,-.5,calm?0:22);S.sleight=min(6,S.sleight+1);S.money+=f;A.cash();talk(`There she is. Sleight is ${S.sleight} now. Steadier hands, slower eyes on you.`,330)}else{g.red=1;g.sh=1;S.money-=f;A.buzz();talk('No, honey. You watched the card. Watch the hands.',330)}
tween(.3,t=>{c.z=lerp(.8,win?.35:0,t);c.r=calm?0:-.06*(1-t)});await wait(.22);for(const o of g.c)if(o!==c){turn(o,0,.24);await wait(.1)}
if(!win){const s0=D.smile||0;await wait(.16);laugh(5,520);await tween(.7,t=>{q.z=.6*min(1,t*4);q.gl=min(1,t*4);q.r=calm?0:.1*sin(t*26)*(1-t);D.smile=lerp(s0,.9,sin(t*PI))},t=>t);D.smile=s0;await tween(.15,t=>{q.z=.6*(1-t)})}else await wait(.35);
if(S.money>=100&&!S.rich){S.rich=1;S.arrow=[0,2.45,-3.4]}st();if(S.money<=0){S.money=10;S.owed+=10;st();talk(`You're broke. Ten dollars slides over from the bar. That's $${S.owed} you owe him.`)}await wait(.2)}});
"""+s[j:]
r("dlgTick(dt);piano();","dlgTick(dt);piano();if(QG)qTick(dt);")
open(p,'w').write(s)
