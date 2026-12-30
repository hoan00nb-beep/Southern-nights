/* ---- the studio: one person, plain backdrop ---- */
window.HOLD=1;TST=1;size=()=>{gl.viewport(0,0,W,H)};
const NAME=new Map();for(const k in MS)NAME.set(MS[k],k);NAME.set(bandM,'band wrap');
const IN=39.3701;let REC=null,EXP=null,SKIN=0;const draw0=draw;
const vOf=m=>m.v||(m===SQD[Object.keys(SQD).find(k=>SQD[k]===m)]?null:null);
let skN=0;const lastSkin={};
draw=function(m,t,M=ID,k=ONE,em=0){let v=m.v,nm=NAME.get(m),n=m.n;if(m.b===SQV){nm='limb skin';v=SQF.slice(0,(Object.keys(SQD).find(r=>SQD[r]===m)*(SQN+1))*11)}
if(!nm){for(const q in HM)if(HM[q]===m)nm='hand '+q}if(!nm)nm=m.tn?'head':'?';
let N=M;if(REC||EXP){const V=v&&v.length?v:null;let lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];if(V)for(let i=0;i<V.length;i+=11){const p=xf(M,[V[i],V[i+1],V[i+2]]);for(let j=0;j<3;j++){lo[j]=min(lo[j],p[j]);hi[j]=max(hi[j],p[j])}}else{const p=xf(M,[0,0,0]);lo=p.slice();hi=p.slice()}
const r={nm,t,k:[...k],em,lo,hi,c:lo.map((a,i)=>(a+hi[i])/2),tri:n/3|0,M:[...M]};if(REC)REC.push(r);if(EXP){const o=EXP(r);if(!o)return;N=mul(T(...o),M);r.o=o}}
draw0(m,t,N,k,em)};
function studio(p,o={}){const w=o.w||600,h=o.h||900;cv.width=W=w;cv.height=H=h;gl.viewport(0,0,w,h);const c=o.cam,as=w/h,n=.05,fa=60,e=[c.x,c.y,c.z];let P;
if(o.orth){const s=o.orth;P=[1/(s*as),0,0,0,0,1/s,0,0,0,0,-2/(fa-n),0,0,0,-(fa+n)/(fa-n),1]}else{const f=Math.tan((c.fov||30)*PI/360);P=[1/(f*as),0,0,0,0,1/f,0,0,0,0,-(fa+n)/(fa-n),-1,0,0,-2*fa*n/(fa-n),0]}
const y=c.yaw,q=c.pitch,d=[sin(y)*cos(q),sin(q),cos(y)*cos(q)],r=[-cos(y),0,sin(y)],u=cross(r,d),dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],V=[r[0],u[0],-d[0],0,r[1],u[1],-d[1],0,r[2],u[2],-d[2],0,-dt(r,e),-dt(u,e),dt(d,e),1];const PV=mul(P,V);
Object.assign(cam,c);gl.uniformMatrix4fv(U.V,false,PV);gl.uniform2f(U.sn,0,0);gl.uniform2f(U.rs,w,h);gl.uniform3fv(U.eye,e);gl.uniform1f(U.tm,0);gl.uniform1f(U.dark,o.dark||1);gl.uniform1f(U.sky,0);
const a=o.amb||1;gl.uniform3f(U.a1,1.0*a,.98*a,.96*a);gl.uniform3f(U.a2,.42*a,.4*a,.4*a);gl.uniform3fv(U.md,norm(o.key||[-.45,.55,.8]));gl.uniform3f(U.mc,1.5*a,1.4*a,1.25*a);gl.uniform3f(U.fc,.1,.1,.1);gl.uniform1f(U.fd,0);const li=[];if(o.lamp&&p.hand)li.push([p.hand[0],p.hand[1]-.1,p.hand[2]+.2,3,1.4,1.0,.5]);while(li.length<6)li.push([0,-99,0,1,0,0,0]);gl.uniform4fv(U.lp,li.flatMap(l=>l.slice(0,4)));gl.uniform3fv(U.lc,li.flatMap(l=>l.slice(4)));gl.uniform4f(U.cp,0,0,0,1);
const b=o.bg||[.87,.83,.74];gl.clearColor(...b,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);EXP=o.exp||null;REC=o.rec||null;person(p);if(o.also)o.also();EXP=REC=null;
const cc=document.createElement('canvas');cc.width=w;cc.height=h;const x=cc.getContext('2d');x.drawImage(cv,0,0);cc.PV=PV;cc.at=q=>{const v=[0,1,2,3].map(i=>PV[i]*q[0]+PV[4+i]*q[1]+PV[8+i]*q[2]+PV[12+i]);return[(v[0]/v[3]*.5+.5)*w,(.5-v[1]/v[3]*.5)*h]};return cc}
const NEU={pose:'stand',x:0,y:0,z:0,yaw:0,aR:null,aL:null,look:null,stare:0,lean:0,hp:0,hr:0,hy:0,gape:0,mo:0,walk:0,still:1,hide:0,mc:null,tip:0,fl:null,ph:0,scr:0,blink:0};
/* arms a little out from his sides, so every edge can be seen */
const APOSE=[.02,.06,.32,0,0,0,.12,0];
function neutral(p,o={}){const keep={...p};Object.assign(p,NEU,{J:null,aR:APOSE,aL:APOSE},o);p.stare=0;p.look=[0,1.5,50];for(let i=0;i<60;i++){animate(p,.05);const J=p.J;J.sx=J.sv=J.s1=0;J.ly=J.lv=J.l1=0;J.tl=J.tv=0;J.nd=J.nv=0;J.tw=0;J.st=9;J.lt=9}p.J.L=[...APOSE];p.J.R=[...APOSE];tm=0;return()=>{for(const k in p)if(!(k in keep))delete p[k];Object.assign(p,keep,{J:null})}}
const sheet=(w,h,bg='#ded3bc')=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,w,h);return[c,x]};
