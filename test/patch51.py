p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- steady ground: no more vertex snapping
r("gl.uniform2f(U.sn,calm?0:W*.75,H*.75)","gl.uniform2f(U.sn,0,0)")
# --- round mouth
r("function skull(o,g,nx,ny,nz){","""/* the mouth: both lips are arcs of a circle. A bigger smile gets wider and fuller, never pointed. w = half width, r = how far the corners come up, h = half the opening */
const MW=s=>.6+.095*max(0,s-.2)-.012*max(0,s-1)**2,MH=s=>.105+.034*clamp(s-.6,0,1.8),MU=(X,w)=>sqrt(max(0,1-(X/w)**2)),MC=(s,X)=>{const w=MW(s),t=min(1,X/w)*.95;return-.5+.52*(1-exp(-.8*s))*(1-sqrt(1-t*t))/.688};
function skull(o,g,nx,ny,nz){""")
r("const mw=.66,yc=-.5+g.smile*.72*nx*nx,mh=.115*sqrt(max(0,1-(X/mw)**2))+.004,","const mw=MW(g.smile),yc=MC(g.smile,X),m0=MH(g.smile),mh=m0*MU(X,mw)+.004,")
r("ease(clamp((yc-ny)/.115*.5+.5))","ease(clamp((yc-ny)/m0*.5+.5))")
r("x*=1+g.gape*.16*gs(X,ny,.6,-.45,.3,.35)}","x*=1+g.gape*.16*gs(X,ny,.6,-.45,.3,.35);{const u=clamp(g.smile-.5,0,1.7)*(g.mo??1),a=mw+.03,b=MC(g.smile,mw);z+=f*u*(.011*gs(X,ny,a*.86,b+.2,.2,.13)-.006*gs(X,ny,a+.05,b-.02,.07,.16))}}")
a=s.index("if(o.mouth&&nz>0){const d=ny+.5");b=s.index("\n",a)
s=s[:a]+"""if(o.mouth&&nz>0){/* rows of the mesh bunch up along the lips. Always in order, so the skin never folds */
const d=ny+.5,k=min(1,nz*2.5),X=abs(nx),c=MC(g.smile,X),h=MH(g.smile)*max(.05,MU(X,MW(g.smile))),D=.13,m=d>D?(ny>.6?ny:lerp(c+h,.6,(d-D)/(1.1-D))):d<-D?lerp(-1,c-h,(d+.5)/(.5-D)):c+d/D*h;ny=clamp(lerp(ny,m,k),-.999,.999);nz=sqrt(max(0,1-nx*nx-ny*ny));q=acos(ny)/PI}"""+s[b:]
r("const lipP=(X,k)=>{const yc=-.5+g.smile*.72*X*X,mh=.115*sqrt(1-(X/.66)**2),ny=yc+k*mh*.98;","const lipP=(X,k)=>{const yc=MC(g.smile,abs(X)),mh=MH(g.smile)*MU(X,MW(g.smile)),ny=yc+k*mh*.98;")
a=s.index("if(o.teeth==='row'");b=s.index("/* the little man: what's left",a)
s=s[:a]+s[b:]
r("m=m||{b:gl.createBuffer(),i:gl.createBuffer()};gl.bindBuffer(gl.ARRAY_BUFFER,m.b)","m=m||{b:gl.createBuffer(),i:gl.createBuffer()};if(o.teeth==='row')teeth(g,lipP,m);gl.bindBuffer(gl.ARRAY_BUFFER,m.b)")
r("function headMesh(o,g,m){","""/* his teeth: ordinary ones, all of them, shut together. The lips slide over them, the teeth stay where they are */
tex('teeth',512,128,(x,w,h)=>{const row=(y0,dir,W,len)=>{for(const s of[-1,1]){let u=0;W.forEach((q,i)=>{const a=256+s*u,b=256+s*(u+q),X=min(a,b)+1.6,Y=q-3.2,L=len[i],sh=1-.075*i,g=x.createLinearGradient(0,y0,0,y0+dir*L);g.addColorStop(0,`rgb(${[246,238,216].map(v=>v*sh|0)})`);g.addColorStop(.6,`rgb(${[236,224,194].map(v=>v*sh|0)})`);g.addColorStop(1,`rgb(${[196,168,124].map(v=>v*sh|0)})`);x.fillStyle=g;x.beginPath();x.roundRect(X,dir>0?y0:y0-L,Y,L,dir>0?[i===2?7:4,i===2?7:4,10,10]:[10,10,4,4]);x.fill();u+=q})}};
fill(x,'#3c1712',w,h);x.fillStyle='#7c3a34';x.fillRect(0,46,w,12);x.fillRect(0,70,w,12);
x.save();x.translate(0,64);x.scale(1,-1);row(3,1,[37,29,32,28,27,36,34],[50,45,50,43,41,38,36]);x.restore();row(67,1,[24,26,29,29,29,38,36],[42,42,45,41,39,37,35]);
x.fillStyle='#1c0a08';x.fillRect(0,62.5,w,3)},false);
function teeth(g,lip,m){const v=[],ix=[],N=30,w=MW(g.smile)*.985,mo=g.mo??1,T=.034;m.tn=0;if(mo<=.12)return;
for(const s of[1,-1])for(let i=0;i<=N;i++){const X=w*sin((i/N*2-1)*PI/2),a=lip(X,1),b=lip(X,-1),H=a[1]-b[1],H0=g.gape>.02?min(H,2*MH(g.smile)*MU(X,MW(g.smile))*.165*mo+.001):H,U=H0*.6,L=H0*.4,p=s>0?a:b,l=s>0?U:L,u=.5+Math.asin(X)*.415,z=p[2]-.0058-.004*(X/w)**4,e=.0045,f=z+(s>0?0:-.0012),
/* the biting edge stays put and the lip hides the rest */yb=s>0?p[1]-l:p[1]+l;v.push(p[0],p[1]+s*e,f,X*.5,.15*s,1,u,s>0?.5-(l+e)/T*.42:.5+(l+e)/T*.42,1,1,1,p[0],yb,s>0?lerp(a[2],b[2],.6*H0/max(H,1e-4))-.0058:lerp(b[2],a[2],.4*H0/max(H,1e-4))-.007,X*.5,-.1*s,1,u,.5,1,1,1)}
for(const o of[0,2*(N+1)])for(let i=0;i<N;i++){const a=o+i*2;ix.push(a,a+1,a+3,a,a+3,a+2)}
m.tt=m.tt||{b:gl.createBuffer(),i:gl.createBuffer()};gl.bindBuffer(gl.ARRAY_BUFFER,m.tt.b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.DYNAMIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.tt.i);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.DYNAMIC_DRAW);m.tn=m.tt.n=ix.length}
function headMesh(o,g,m){""")
r("U:44,V:58","U:52,V:64",3)
r("draw(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);","draw(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);if(p.f.m.tn)draw(p.f.m.tt,'teeth',hd,[.97,.95,.92],.08);")
r("o.longh?226:o.mouth?146:158","o.longh?226:o.mouth?116:158");r("o.longh?230:o.mouth?148:165","o.longh?230:o.mouth?118:165")
# --- shoes
r("draw(MS.ball,'white',mul(ft,T(0,-.015,.055),Sc(.052,.045,.125)),[.1,.07,.06]);draw(MS.cube,'white',mul(ft,T(0,-.06,.045),Sc(.09,.02,.23)),[.06,.045,.04]);",
"draw(MS.shoe,'white',mul(ft,Sc(s,1,1)),p.shoes||[.135,.1,.085]);draw(MS.hem,'cloth',mul(K,Sc(w,1,1)),p.pants);")
r("const MS={cube:","""/* a plain leather shoe, built in slices from heel to toe: a thin sole, a low heel, a rounded toe. The soles sit just at -.056 */
const shoeG=g=>{const S=[[-.062,.019,.036,.012],[-.056,.03,.066,.012],[-.038,.036,.088,.012],[-.01,.036,.1,.011],[.018,.0355,.096,.007],[.045,.037,.076,.003],[.075,.0415,.058,0],[.105,.0445,.047,0],[.132,.043,.04,0],[.154,.036,.033,.001],[.168,.024,.024,.002],[.175,.009,.013,.003]],n=10,Y=-.048,off=z=>.007*clamp((z-.02)/.1)-.004*clamp((z-.12)/.05);
const P=(j,i)=>{const[z,w,h,b]=S[j],a=i/n*PI;return[off(z)+w*cos(a)*(1+.06*sin(a)),Y+b+h*Math.pow(sin(a),.75),z]},c=k=>[k,k,k];
const V=(p,q,k)=>g.v.push(...p,...q,.5,.5,...c(k)),N=(j,i)=>{const L=S.length-1;return norm(cross(sub(P(min(L,j+1),i),P(max(0,j-1),i)),sub(P(j,min(n,i+1)),P(j,max(0,i-1)))))};
for(let j=0;j<S.length-1;j++)for(let i=0;i<n;i++){const k=S[j][0]>.1?1.12:1;for(const[a,b]of[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]])V(P(j+a,i+b),N(j+a,i+b),k)}
for(const e of[0,S.length-1])for(let i=1;i<n-1;i++)g.quad(P(e,0),P(e,i),P(e,i+1),P(e,n),c(.9),1,1);
/* the sole: the shoe's own outline, a hair wider, and thin */
const o=(j,s,t)=>{const[z,w,,b]=S[j];return[off(z)+s*(w+.0035),Y+b-(t?.008:-.001),z+(j===0?-.003:j===S.length-1?.003:0)]};
for(let j=0;j<S.length-1;j++){for(const s of[-1,1])g.quad(o(j,s,1),o(j+1,s,1),o(j+1,s,0),o(j,s,0),c(.5),1,1);g.quad(o(j,-1,1),o(j,1,1),o(j+1,1,1),o(j+1,-1,1),c(.4),1,1);g.quad(o(j,-1,0),o(j,1,0),o(j+1,1,0),o(j+1,-1,0),c(.5),1,1)}
for(const j of[0,S.length-1])g.quad(o(j,-1,1),o(j,1,1),o(j,1,0),o(j,-1,0),c(.5),1,1);
/* the heel */
const H=[[-.063,.021],[-.054,.033],[-.036,.037],[-.012,.036]],q=(j,s,y)=>[s*H[j][1],y,H[j][0]],y0=-.056,y1=-.043;for(let j=0;j<3;j++){for(const s of[-1,1])g.quad(q(j,s,y0),q(j+1,s,y0),q(j+1,s,y1),q(j,s,y1),c(.42),1,1);g.quad(q(j,-1,y0),q(j,1,y0),q(j+1,1,y0),q(j+1,-1,y0),c(.35),1,1)}for(const j of[0,3])g.quad(q(j,-1,y0),q(j,1,y0),q(j,1,y1),q(j,-1,y1),c(.42),1,1);
/* laces */
for(let i=0;i<3;i++)g.box(off(.05),Y+.082-i*.011,.045+i*.014,.03,.004,.005,c(.45))};
const MS={shoe:mk(shoeG),hem:mk(g=>g.soft([[.046,-.3],[.0545,-.36],[.057,-.412],[.05,-.41]],12,ONE,2)),cube:""")
r("fingers:1,skirt:1,gape:0,smile:1,es:.0145","fingers:1,skirt:1,shoes:[.082,.066,.063],gape:0,smile:1,es:.0145")
open(p,'w').write(s)
