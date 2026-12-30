p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- arms and legs grow out of the body: one skin from the chest to the wrist, and from the hips to the ankle ----------
rep("function person(p){","""const SQV=gl.createBuffer(),SQD={},SQN=10,sqI=r=>{if(SQD[r])return SQD[r];const o=[];for(let j=0;j<r-1;j++)for(let i=0;i<SQN;i++){const a=j*(SQN+1)+i,b=a+SQN+1;o.push(a,b,a+1,a+1,b,b+1)}const i=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,i);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(o),gl.STATIC_DRAW);return SQD[r]={i,n:o.length,b:SQV}},SQF=new Float32Array(24*(SQN+1)*11),SQC=[...Array(SQN+1)].map((_,i)=>[cos(i/SQN*2*PI),sin(i/SQN*2*PI)]);
/* R: slices from top to bottom, [where, which way is sideways, half width, half depth, color] */
const SQT=new Float64Array(96),SQX=new Float64Array(96),SQO=new Float64Array((SQN+1)*2);SQC.forEach((c,i)=>{SQO[i*2]=c[0];SQO[i*2+1]=c[1]});
function skin(R,dr,tx,k){const n=R.length,F=SQF;let q=0;
for(let j=0;j<n;j++){const a=R[j?j-1:0][0],b=R[j<n-1?j+1:j][0],x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],l=sqrt(x*x+y*y+z*z)||1;SQT[j*3]=x/l;SQT[j*3+1]=y/l;SQT[j*3+2]=z/l}
for(let j=n-1;j>=0;j--){const r=R[j][1],o=j*3,x=r?r[0]:SQX[o+3],y=r?r[1]:SQX[o+4],z=r?r[2]:SQX[o+5],u=SQT[o],v=SQT[o+1],w=SQT[o+2],d=x*u+y*v+z*w,a=x-u*d,b=y-v*d,c=z-w*d,l=sqrt(a*a+b*b+c*c)||1;SQX[o]=a/l;SQX[o+1]=b/l;SQX[o+2]=c/l}
for(let j=0;j<n;j++){const r=R[j],c=r[0],rx=r[2],rz=r[3],K=r[4]||ONE,o=j*3,t0=SQT[o],t1=SQT[o+1],t2=SQT[o+2],X0=SQX[o],X1=SQX[o+1],X2=SQX[o+2],Z0=X1*t2-X2*t1,Z1=X2*t0-X0*t2,Z2=X0*t1-X1*t0,A=R[j?j-1:0],B=R[j<n-1?j+1:j],p0=B[0][0]-A[0][0],p1=B[0][1]-A[0][1],p2=B[0][2]-A[0][2],sl=(A[2]+A[3]-B[2]-B[3])*.5/(sqrt(p0*p0+p1*p1+p2*p2)||1);let m=0,bx=0,bz=0;
/* a sharp bend needs a longer slice, or it pinches */
if(j&&j<n-1&&!r[5]){let a0=c[0]-A[0][0],a1=c[1]-A[0][1],a2=c[2]-A[0][2],b0=B[0][0]-c[0],b1=B[0][1]-c[1],b2_=B[0][2]-c[2];const la=1/(sqrt(a0*a0+a1*a1+a2*a2)||1),lb=1/(sqrt(b0*b0+b1*b1+b2_*b2_)||1);a0*=la;a1*=la;a2*=la;b0*=lb;b1*=lb;b2_*=lb;m=1/max(.72,sqrt(max(0,(1+a0*b0+a1*b1+a2*b2_)/2)))-1;if(m>.002){a0=b0-a0;a1=b1-a1;a2=b2_-a2;const l=1/(sqrt(a0*a0+a1*a1+a2*a2)||1);bx=(X0*a0+X1*a1+X2*a2)*l;bz=(Z0*a0+Z1*a1+Z2*a2)*l}else m=0}
const vv=j/(n-1);for(let i=0;i<=SQN;i++){const e=SQO[i*2],f=SQO[i*2+1];let g=e*rx,h=f*rz;if(m){const w=(g*bx+h*bz)*m;g+=w*bx;h+=w*bz}let nx=e/rx,nz=f/rz;const nl=1/sqrt(nx*nx+nz*nz);nx*=nl;nz*=nl;const n0=X0*nx+Z0*nz+t0*sl,n1=X1*nx+Z1*nz+t1*sl,n2=X2*nx+Z2*nz+t2*sl,L=1/sqrt(n0*n0+n1*n1+n2*n2);F[q]=c[0]+X0*g+Z0*h;F[q+1]=c[1]+X1*g+Z1*h;F[q+2]=c[2]+X2*g+Z2*h;F[q+3]=n0*L;F[q+4]=n1*L;F[q+5]=n2*L;F[q+6]=i/SQN;F[q+7]=vv;F[q+8]=K[0];F[q+9]=K[1];F[q+10]=K[2];q+=11}}
const I_=sqI(n);gl.bindBuffer(gl.ARRAY_BUFFER,SQV);gl.bufferData(gl.ARRAY_BUFFER,SQF.subarray(0,q),gl.DYNAMIC_DRAW);dr(I_,tx,ID,k)}
const ax_=(M,i=0)=>[M[i],M[i+1],M[i+2]],mv=(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)],rat=(a,b)=>a?a.map((v,i)=>v/max(.004,b[i])):null;
function armSkin(p,s,t,B,E,dr){const h=p.h,w=p.w,lm=p.limb||1,me=p===rider,S=SHW(p)*w,y=p.round?.475:.5,k=p.slv||p.coat,g=p.glove?rat(p.glove,k):null,q=(me?1.1:p.shw??(p.shw=p.acc&&p.acc.some(a=>a[0]==='shawl')?.8:1))*lm*h,xb=ax_(B),xe=ax_(E),xt=ax_(t),R=[],P=(M,Y,a,b,f,c)=>{const o=xf(M,[0,Y,0]);R.push([o,f==null?ax_(M):norm(mv(xb,xe,f)),a*q,b*q,c])};
/* it starts inside his chest */R.push([xf(t,[s*(S-.13),y-.05,0]),null,.046*q,.056*q,,1]);R.push([xf(t,[s*(S-.08),y-.032,0]),null,.056*q,.064*q,,1]);R.push([mv(xf(t,[s*(S-.04),y-.026,0]),xf(B,[0,-.03,0]),.25),null,.061*q,.0665*q,,1]);
R.push([mv(xf(t,[s*(S-.014),y-.036,0]),xf(B,[0,-.036,0]),.6),null,.0615*q,.067*q,,1]);
P(B,-.075,.0605,.0655);P(B,-.12,.058,.063);P(B,-.18,.054,.059,.08);P(B,-.235,.051,.056,.22);P(B,-.275,.0495,.0545,.38);
R.push([mv(xf(B,[0,-.3,0]),mv(xf(B,[0,-.262,0]),xf(E,[0,-.038,0]),.5),.5),norm(mv(xb,xe,.5)),.049*q,.054*q]);
P(E,-.028,.0485,.053,.64,g);P(E,-.07,.0475,.0515,.82,g);P(E,-.125,.0455,.049,null,g);P(E,-.19,.042,.0455,null,g);P(E,-.245,.0395,.0425,null,g);P(E,-.284,.04,.0425,null,g);P(E,-.2845,.012,.012,null,g);skin(R,dr,'cloth',k)}
function legSkin(p,s,r,hip,t,A,K,dr){const h=p.h,w=p.w,k=p.pants,g=p.mud?rat(p.mud,k):null,xa=ax_(A),xk=ax_(K),R=[],P=(M,Y,a,b,f,c)=>R.push([xf(M,[0,Y,0]),f==null?ax_(M):norm(mv(xa,xk,f)),a*w*h,b*h,c]);
R.push([xf(t,[s*.05*w,.06,0]),xa,.07*w*h,.082*h]);R.push([mv(xf(t,[s*.075*w,.012,0]),xf(A,[0,-.02,0]),.5),xa,.079*w*h,.089*h]);
P(A,-.075,.078,.0855);P(A,-.15,.0735,.08);P(A,-.24,.068,.0735);P(A,-.32,.0635,.069,.1);P(A,-.372,.061,.0665,.28);
R.push([mv(xf(A,[0,-.41,0]),mv(xf(A,[0,-.37,0]),xf(K,[0,-.04,0]),.5),.5),norm(mv(xa,xk,.5)),.0595*w*h,.065*h,g&&mv(ONE,g,.5)]);
P(K,-.04,.059,.0635,.72,g);P(K,-.1,.0585,.0635,.9,g);P(K,-.17,.0565,.0615,null,g);P(K,-.25,.0515,.0565,null,g);P(K,-.33,.0475,.053,null,g);P(K,-.398,.049,.054,null,g);P(K,-.3985,.02,.02,null,g);skin(R,dr,'cloth',k)}
function person(p){""")
rep("dr(MS.tube,'cloth',mul(A,Sc(.145*w,.41,.155)),p.pants);dr(MS.tube,'cloth',mul(K,Sc(.115*w,.41,.125)),p.mud||p.pants);const ft","legSkin(p,s,r,hip,t,A,K,dr);const ft")
a=s.index("const lm=p.limb||1;if(p===rider)dr(MS.ball,'cloth',mul(B");b=s.index("if(p.wolf){dr(MS.ball,'cloth',mul(B,T(0,-.035,0)")
s=s[:a]+"const lm=p.limb||1;if(p.wolf){dr(MS.tube,'cloth',mul(B,Sc(.112*lm,.31,.12*lm)),p.slv||p.coat);dr(MS.tube,'fur',mul(E,Sc(.08,.3,.084)),FUR)}else armSkin(p,s,t,B,E,dr);"+s[b:]
rep("dr(MS.ball,'cloth',mul(B,T(0,-.3,-.002),Sc(.05*lm,.05*lm,.053*lm)),p.slv||p.coat);","if(p.wolf)dr(MS.ball,'cloth',mul(B,T(0,-.3,-.002),Sc(.05*lm,.05*lm,.053*lm)),p.slv||p.coat);")
# ---------- a chest with shoulders instead of a box, hips under it, and a neck that comes up out of it ----------
rep("tube:mk(g=>g.soft([[.001,.09]","""trunk:mk(g=>{const Q=[[-.035,.02,.02,0],[-.034,.142,.09,0],[-.012,.153,.1015,0],[.1,.157,.1015,0],[.22,.17,.1035,0],[.34,.187,.104,-.002],[.43,.2,.1015,-.005],[.49,.2,.094,-.008],[.53,.178,.084,-.01],[.56,.137,.074,-.011],[.585,.095,.065,-.012],[.605,.066,.056,-.012],[.606,.01,.01,-.012]],N=20,sp=(v,e)=>Math.sign(v)*Math.pow(abs(v),e),P=(j,i)=>{const[y,a,b,z]=Q[j],u=i/N*2*PI,e=j<8?.66:.66+.34*(j-7)/5;return[sp(sin(u),e)*a,y,sp(cos(u),e)*b+z]},L=Q.length-1,n=(j,i)=>norm(cross(sub(P(j,i+1),P(j,i-1)),sub(P(min(L-1,j+1),i),P(max(1,j-1),i))));for(let j=0;j<L;j++)for(let i=0;i<N;i++)for(const[a,b]of[[0,0],[0,1],[1,1],[0,0],[1,1],[1,0]])g.v.push(...P(j+a,i+b),...n(j+a,i+b),(i+b)/N*3,Q[j+a][0]*2,1,1,1)}),
seat:mk(g=>g.soft([[.001,.06],[.13,.05],[.137,.0],[.143,-.055],[.118,-.105],[.06,-.13],[.001,-.134]],14,ONE,1)),
nape:mk(g=>g.soft([[.085,-.012],[.066,.014],[.054,.045],[.05,.09],[.05,.17]],12)),
tube:mk(g=>g.soft([[.001,.09]""")
rep("else{dr(MS.torso,'cloth',mul(t,Sc(w,1,1.1)),p.coat);","else{dr(MS.trunk,'cloth',mul(t,Sc(w,1,1.1)),p.coat);")
rep("else dr(MS.tube,'white',mul(t,T(0,.69,-.02),Sc(.1,.16,.1)),sk)}","else dr(MS.nape,'white',mul(t,T(0,.585,-.014)),sk)}")
rep("if(p.bld)dr(MS.ball,'white',mul(t,T(.02","if(!p.wolf&&!p.dress&&!p.drape)dr(MS.seat,'cloth',mul(t,Sc((p.fat?1.12:1)*w,1,p.fat?.8:.68)),p.pants);if(p.bld)dr(MS.ball,'white',mul(t,T(.02")
rep("dr(MS.cube,'cloth',mul(t,T(0,.06,.105),RX(-.02),Sc(.1*w,.46,.02)),p.shirt)","dr(MS.cube,'cloth',mul(t,T(0,.03,.111),RX(-.02),Sc(.1*w,.47,.02)),p.shirt)")
rep("mul(B,T(0,-.13,0),Sc(.124*lm,.05,.132*lm))","mul(B,T(0,-.13,0),Sc(.137*lm,.05,.148*lm))")
rep("skirt:mk(g=>g.lathe([[.3,-.66],[.24,-.3],[.17,.06]],8,[1,1,1],2))","skirt:mk(g=>g.soft([[.001,.1],[.1,.098],[.165,.06],[.205,-.12],[.24,-.3],[.272,-.48],[.3,-.66]],16,[1,1,1],2))")
# ---------- the deputy leaves a job alone once it's done ----------
rep("if(d.r&&!S.ros){","if(d.r&&S.od){S.tr++;save();continue}\nif(d.r&&!S.ros){")
rep("/* he knows who's got it */\n","/* he knows who's got it. If Nobody's all right, nobody needs it */\nif(S.sv){await q(pick(['I\\'m thinking about going out there. I\\'m still thinking about it.','I moved the bed back. That\\'s a start.']));return bye()}\n")
rep("if(!S.od||S.ev>=7)return null;if(S.badge)","if(!S.od||S.ev>=7)return null;if(S.sv&&!S.bk&&!S.badge)return S.tr>3?{d:'The deputy was supposed to ride out with Sheriff Dunn. He stayed home.'}:null;if(S.badge)")
rep("()=>S.ev>=7||S.badge||S.bk||!S.tr&&!S.sk?'':","()=>S.ev>=7||S.badge||S.bk||S.sv&&S.tr>3||!S.tr&&!S.sk?'':")
rep("S.ev<7&&!S.badge?S.key?","S.ev<7&&!S.badge&&!S.sv?S.key?")
# ---------- the first time you walk out and the doctor's lamp comes on ----------
rep("(S.od?1:.12)","lerp(.12,1,docL())")
rep("S.od?[wl,wl,wl]:[.1,.075,.085],S.od?.92:.5)","[.1,.075,.085].map(v=>lerp(v,wl,docL())),lerp(.5,.92,docL()))")
rep("async function go(to,x,z,yaw,t){","""const docL=()=>S.od?S.dlv??(S.doc||S.dlk?1:0):0;
async function docLamp(){const me=run,A_={x:-4.6,y:1.75,z:6.4},g=[-13.2,1.75,8.5];cut(1);Object.assign(pl,{x:cam.x,z:cam.z,yaw:cam.yaw,pitch:0});S.dlk=1;S.dlv=0;save();await wait(.5);const e={x:pl.x,y:1.62,z:pl.z};await camTo(1.2,{...aim(e,g),fov:40});await wait(.35);if(run!==me)return;A.n(.05,.3,2600,900);for(const[v,d]of[[.7,.07],[.1,.16],[.8,.06],[.25,.3],[.6,.12]]){S.dlv=v;await wait(d)}const v0=S.dlv;await tween(.7,t=>S.dlv=lerp(v0,1,t));if(run!==me)return;await wait(.2);await camTo(2.2,{...A_,...aim(A_,g),fov:46});await wait(.5);await say('','Looks like the doctor\\'s up.');S.dlv=null;if(run!==me)return;await back(1.1);cut(0);gW=goalNow();gN=20}
async function go(to,x,z,yaw,t){""")
rep("await fade(0,.6);cut(0);if(t)cap(t,0,4)}\nfunction resume","await fade(0,.6);if(to==='town'&&S.od&&!S.doc&&!S.dlk&&!S.fin&&!S.chase&&S.nm!==1)return docLamp();cut(0);if(t)cap(t,0,4)}\nfunction resume")
rep("sct:0,hfl:0,badge:0","sct:0,hfl:0,dlk:0,dlv:null,badge:0")
rep("hfl:S.hfl,badge","hfl:S.hfl,dlk:S.dlk,badge")
rep("S.tr++;save();if(new_)return bye('That deputy had something else to ask me.');","S.tr++;save();if(new_)return bye(S.sv?'':'That deputy had something else to ask me.');")
#@@MORE
open(p,'w').write(s)
