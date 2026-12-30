# v1.10 (Noah, 29 Dec): "I actually like the more detailed version of the characters right now. Let's put them in the game."
# The detailed Blender models of Abel, Mrs. Pell, Cobb, Tully, Oscar, and Nobody (body), hung on the bones the old bodies used.
# Hands stay the game's own (they have finger poses). Nobody keeps the game's head (the drooping face, the seam, the peel). The player's own body is not swapped yet.
# Mrs. Pell keeps the game's dress and legs (they already fold to sit). Talking is the game's own mouth on the new faces.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
D={k:json.load(open('/home/claude/bm/bm_%s.json'%k)) for k in('abel','pell','cobb','tully','oscar','nobody')}
data='const BMP='+json.dumps(D,separators=(',',':'))+';\n'
RT=r'''/* ---- people as they were modelled in Blender, the detailed versions. Each part hangs on the bone the old body used:
   t torso, h head, hat, A legs (cloth that runs over the knee), F feet, B sleeves (over the elbow), S and E the stiff bits on the upper arm and forearm ---- */
let BMON=1;
const BMX=(()=>{const up=m=>{gl.bindBuffer(gl.ARRAY_BUFFER,m.b);gl.bufferData(gl.ARRAY_BUFFER,m.a,gl.DYNAMIC_DRAW)};
const dec=q=>{const b=Uint8Array.from(atob(q.d),c=>c.charCodeAt(0)),nv=q.nv;let p=0;const i16=n=>{const a=new Int16Array(b.buffer.slice(p,p+2*n));p+=2*n;return a},i8=n=>{const a=new Int8Array(b.buffer.slice(p,p+n));p+=n;return a},u8=n=>{const a=b.slice(p,p+n);p+=n;return a};
const P=i16(nv*3),N=i8(nv*3),U_=i16(nv*2),K=u8(nv*3),I=new Uint16Array(b.buffer.slice(p,p+2*q.ni));p+=2*q.ni;
const a=new Float32Array(nv*11);for(let i=0;i<nv;i++){const j=i*11,l=hypot(N[3*i],N[3*i+1],N[3*i+2])||1;a[j]=P[3*i]*q.s;a[j+1]=P[3*i+1]*q.s;a[j+2]=P[3*i+2]*q.s;a[j+3]=N[3*i]/l;a[j+4]=N[3*i+1]/l;a[j+5]=N[3*i+2]/l;a[j+6]=U_[2*i]/2048;a[j+7]=U_[2*i+1]/2048;a[j+8]=K[3*i]/255;a[j+9]=K[3*i+1]/255;a[j+10]=K[3*i+2]/255}
const m={a,nv,n:q.ni,b:gl.createBuffer(),i:gl.createBuffer()};if(q.w){m.src=new Float32Array(a);m.W=Float32Array.from(u8(nv),v=>v/255)}
gl.bindBuffer(gl.ARRAY_BUFFER,m.b);gl.bufferData(gl.ARRAY_BUFFER,a,q.w?gl.DYNAMIC_DRAW:gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.i);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,I,gl.STATIC_DRAW);return m};
/* cloth that runs over a joint: each point leans on the bone above, the bone below, or some of both */
const skin=(m,A,B,L)=>{const s=m.src,a=m.a,W=m.W;for(let i=0;i<m.nv;i++){const j=i*11,x=s[j],y=s[j+1],z=s[j+2],w=W[i],u=1-w,y1=y+L,nx=s[j+3],ny=s[j+4],nz=s[j+5];
a[j]=u*(A[0]*x+A[4]*y+A[8]*z+A[12])+w*(B[0]*x+B[4]*y1+B[8]*z+B[12]);a[j+1]=u*(A[1]*x+A[5]*y+A[9]*z+A[13])+w*(B[1]*x+B[5]*y1+B[9]*z+B[13]);a[j+2]=u*(A[2]*x+A[6]*y+A[10]*z+A[14])+w*(B[2]*x+B[6]*y1+B[10]*z+B[14]);
const p=u*(A[0]*nx+A[4]*ny+A[8]*nz)+w*(B[0]*nx+B[4]*ny+B[8]*nz),q=u*(A[1]*nx+A[5]*ny+A[9]*nz)+w*(B[1]*nx+B[5]*ny+B[9]*nz),r=u*(A[2]*nx+A[6]*ny+A[10]*nz)+w*(B[2]*nx+B[6]*ny+B[10]*nz),l=1/(hypot(p,q,r)||1);a[j+3]=p*l;a[j+4]=q*l;a[j+5]=r*l}up(m)};
const mk=(key,D)=>{const M={},o={c:D.c,m:M,k:key},T_=n=>n==='white'?'white':'bm_'+key+'_'+n,each=(L,X,tn)=>{for(const[m,t]of L)draw(M[m],T_(t),X,tn)};
for(const n in D.t){const[w,h,b,av]=D.t[n],nm=T_(n);tex(nm,w,h,x=>{x.fillStyle=av;x.fillRect(0,0,w,h)});const im=new Image;im.onload=()=>{gl.bindTexture(gl.TEXTURE_2D,TX[nm]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D)};im.src='data:image/jpeg;base64,'+b}
for(const n in D.m)M[n]=dec(D.m[n]);const d=D.d;
o.torso=(t,tn)=>each(d.t,t,tn);
o.head=d.h.length?(p,hd,tn)=>{each(d.h,hd,tn);if(p.hat)each(d.hat,mul(hd,T(0,.08,0),RZ(p.htilt||0),T(0,-.08,0)),tn)}:null;
o.leg=d.A.L.length?(s,A,K,F,tn)=>{const n=s>0?'L':'R';for(const[m,t]of d.A[n]){skin(M[m],A,K,.41);draw(M[m],T_(t),ID,tn)}each(d.F[n],F,tn)}:null;
o.arm=(s,B,E,tn)=>{const n=s>0?'L':'R';for(const[m,t]of d.B[n]){skin(M[m],B,E,.3);draw(M[m],T_(t),ID,tn)}each(d.S[n],B,tn);each(d.E[n],E,tn)};
return o};
const WHO={'Abel Finch':'abel','Mrs. Pell':'pell','Cobb':'cobb','Tully Crane':'tully','Oscar Laboux':'oscar','Nobody':'nobody'},ALL={};
/* which model a person wears. Looked up once, by the name they had the first time they were drawn; the face they had then is the face the new head stands for */
const of=p=>{if(p._bm===undefined){const k=WHO[p.name];p._bm=k&&BMP[k]?ALL[k]||(ALL[k]=mk(k,BMP[k])):0;p._bf=p.f}return p._bm||null};
return{of,ALL}})();
'''
rep("/* ---- the judge as he was modelled in Blender, the low version. Measured parts hung on the same bones everybody else has ---- */",data+"/* ---- the judge as he was modelled in Blender, the low version. Measured parts hung on the same bones everybody else has ---- */")
rep("const JWSC=Sc(JWM.c.sa),JWRO=",RT+"const JWSC=Sc(JWM.c.sa),JWRO=")
# ---- person(): the new parts instead of the old ones ----
rep("jw=JWM.on&&p===rider,k0=J.k,","jw=JWM.on&&p===rider,bm=BMON&&!jw&&!p.wolf&&!p.drape?BMX.of(p):null,bh=bm&&bm.head&&p.f===p._bf,btn=p.tn||ONE,k0=J.k,")
rep("if(!jw)legSkin(p,s,r,hip,t,A,K,dr);","if(!jw&&!(bm&&bm.leg))legSkin(p,s,r,hip,t,A,K,dr);")
rep("if(jw)JWM.leg(s,A,K,ft);else{dr(MS.shoe,","if(jw)JWM.leg(s,A,K,ft);else if(bm&&bm.leg)bm.leg(s,A,K,ft,btn);else{dr(MS.shoe,")
rep("else if(jw)JWM.arm(s,B,E);else armSkin(p,s,t,B,E,dr);","else if(jw)JWM.arm(s,B,E);else if(bm)bm.arm(s,B,E,btn);else armSkin(p,s,t,B,E,dr);")
rep("if(p.garter||(p.mourn&&s>0))dr(MS.tube,","if(!bm&&(p.garter||(p.mourn&&s>0)))dr(MS.tube,")
rep("if(p.cuff)dr(MS.tube,'cloth',mul(E,T(0,-.225,0),","if(p.cuff&&!bm)dr(MS.tube,'cloth',mul(E,T(0,-.225,0),")
rep("if(!p.wolf&&!p.dress&&!p.drape&&!jw)dr(MS.seat,","if(!p.wolf&&!p.dress&&!p.drape&&!jw&&!bm)dr(MS.seat,")
rep("if(jw)JWM.torso(t);else if(p.bp&&p.bp.coat){","if(jw)JWM.torso(t);else if(bm)bm.torso(t,btn);else if(p.bp&&p.bp.coat){")
rep("if(!(p.gape>.3)&&!jw){if(p.round)dr(MS.neck,","if(!(p.gape>.3)&&!jw&&!bh){if(p.round)dr(MS.neck,")
rep("else if(jw)JWM.head(p,hd);else dr(p.f.m,p.f.t,hd,","else if(jw)JWM.head(p,hd);else if(bh)bm.head(p,hd,p.tn||(p.ill?[.86,.93,.88]:ONE));else dr(p.f.m,p.f.t,hd,")
rep("else dr(MS.ball,'white',mul(hd,T(e[0],e[1]-.003-.006*J.m,e[2]-.002),Sc(.021-.006*J.m,.0025+.0115*J.m,.006)),[.07,.018,.016])}","else dr(MS.ball,'white',mul(hd,T(e[0],e[1]+(bh?bm.c.my:0)-.003-.006*J.m,e[2]+(bh?bm.c.mz:0)-.002),Sc(.021-.006*J.m,.0025+.0115*J.m,.006)),[.07,.018,.016])}")
rep("if(!jw&&!p.noeyes&&!(p.f===FC.raw))for(const q of[-1,1])dr(MS.ball,'white',mul(hd,T(q*p.f.rx*1.0,.012,-.008),","if(!jw&&!bh&&!p.noeyes&&!(p.f===FC.raw))for(const q of[-1,1])dr(MS.ball,'white',mul(hd,T(q*p.f.rx*1.0,.012,-.008),")
rep("if(p.acc)for(const[n,k]of p.acc)ACC[n](p,t,hd,k);if(p.dress){","if(p.acc)for(const[n,k]of p.acc)if(!(bm&&bm.c.acc.includes(n)))ACC[n](p,t,hd,k);if(p.dress){")
rep("dots(p,hd);if(p.hat&&!jw)dr(MS[p.hat],","dots(p,hd);if(p.hat&&!jw&&!bh)dr(MS[p.hat],")
# credits: the reference models these were measured from
rep("None of that model is in the game.</p>","None of that model is in the game.</p> <h2>The townsfolk</h2><p>Abel Finch, Mrs. Pell, Cobb, Tully Crane, Oscar Laboux and Nobody were modelled for this game in Blender. Their proportions were measured from these models on Sketchfab: “Grandma” by francescotava (Mrs. Pell’s face), “mustache older man face” by brainRoot (Tully’s face), “Fat Turkish Man High Quality (Free Download)” by Alemi3D (Cobb’s and Oscar’s build), and “Arthur-morgan-rigged-red-dead-redemption-2” by JK 3D (Abel’s build). Each is licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0). None of those models is in the game.</p>")
open(p,'w').write(s);print('p157 ok',len(s))
