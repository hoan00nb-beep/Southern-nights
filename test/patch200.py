# HELD (big thing, not live, and not wired into the story): a walk-around PREVIEW of the new street from the rough layout (town/mercy_layout_rough_draft.png).
# Open the game with #street on the end of the address, press Skip, and pick "Preview: walk the new street". Nobody is there and no door opens: it is only for looking at the layout.
# The real town (SC.town) and everything that happens in it is untouched.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('SC.town=scene(');t=s[i:i+9000]
def cut_(a,b):
    x=t.index(a);y=t.index(b,x);return t[x:y]
BLD=cut_("const bld=(x,z,ry,W,H,k,o={})=>","const S1=[.52,.3,.24]")
FEN=cut_("const fence=(x0,z0,x1,z1)=>{","fence(-13.5,-13.8,-7,-13.8)")
BR=cut_("const br=(m,l,r,d)=>at(m,","br(T(-8.8,0,13.4)")
assert BLD.rstrip().endswith('});') and FEN.rstrip().endswith('};') and BR.rstrip().endswith(');'),(BLD[-20:],FEN[-20:],BR[-20:])
SCN=r"""
/* ============ PREVIEW ONLY: the new street, from the rough layout. Nothing in the story uses it ============ */
SC.town2=scene((G,sign,col)=>{const w=G('wood'),wi=G('win'),W_=G('white');
G('dirt').quad([-80,0,60],[80,0,60],[80,0,-75],[-80,0,-75],[.9,.76,.68],27,22);
const strip=(x0,z0,x1,z1,hw,k)=>{const dx=x1-x0,dz=z1-z0,l=hypot(dx,dz),nx=-dz/l*hw,nz=dx/l*hw;G('dirt').quad([x0+nx,.02,z0+nz],[x1+nx,.02,z1+nz],[x1-nx,.02,z1-nz],[x0-nx,.02,z0-nz],k,l/5,hw/2.5)};
strip(0,40,0,-12,5.4,[1.02,.86,.76]);strip(0,-12,30,-48,5.4,[1.02,.86,.76]);strip(-5,5.4,-40,7.4,3,[1,.84,.74]);
""" + BLD + FEN + BR + r"""
/* a wall that is not square to the map stops you with a row of small squares */
const rc=(x,z,ry,u0,u1,v0,v1)=>{const c=cos(ry),s_=sin(ry),nu=Math.ceil((u1-u0)/1.1),nv=Math.ceil((v1-v0)/1.1);for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const P=[];for(const a of[0,1])for(const b of[0,1]){const u=u0+(u1-u0)*(i+a)/nu,v=v0+(v1-v0)*(j+b)/nv;P.push([x+u*c+v*s_,z-u*s_+v*c])}col(min(...P.map(q=>q[0])),max(...P.map(q=>q[0])),min(...P.map(q=>q[1])),max(...P.map(q=>q[1])))}};
const board=(x,z,ry,y,W,H)=>at(mul(T(x,0,z),RY(ry)),()=>{w.box(0,y,.12,W,H,.08,[.3,.24,.2]);for(let i=0;i<3;i++)w.box(-W/2+W*(i+.5)/3,y+H*.3,.17,W/3-.1,H*.12,.03,[.2,.15,.13])});
const S1=[.52,.3,.24],S2=[.46,.42,.4],S3=[.5,.4,.27];
/* the Swallow, on the bend, turned to face you as you walk up */
if(!BMON){at(mul(T(TW2.sw[0],0,TW2.sw[1]),RY(TW2.sw[2])),()=>sign('sgS',0,4.9,.1,8.6,1.6));bld(TW2.sw[0],TW2.sw[1],TW2.sw[2],14,4.7,S1,{door:'bat',win:[-4.6,-2.6,2.6,4.6],posts:6,ff:2.2})}rc(TW2.sw[0],TW2.sw[1],TW2.sw[2],-7,7,-8,.35);
/* the hotel, a little crooked to the street */
at(mul(T(7.9,0,-3.6),RY(-1.82)),()=>sign('sgH',0,6.6,.1,4.6,1.15));bld(7.9,-3.6,-1.82,10,6.4,S3,{win:[-3.2,3.2],up:[-3.2,0,3.2],hot:1,posts:6});rc(7.9,-3.6,-1.82,-5,5,-7.85,.35);
/* east side: barber, undertaker */
at(mul(T(6.2,0,7.7),RY(-PI/2)),()=>{sign('sgB',0,3.9,.1,4,1);W_.box(2.6,.9,2.2,.16,1.5,.16,[.85,.8,.72]);for(let i=0;i<5;i++)W_.box(2.6,1+i*.3,2.2,.17,.12,.17,[.6,.08,.07])});bld(6.2,7.7,-PI/2,7.4,3.6,S2,{win:[-2.2,2.2]});col(5.85,13.9,4,11.4);
at(mul(T(6.2,0,19),RY(-PI/2)),()=>sign('sgU',0,3.82,.1,3.6,.9));bld(6.2,19,-PI/2,7,3.3,[.3,.25,.26],{win:[-2.1,2.1],dead:1,nk:1});col(5.85,13.9,15.5,22.5);
/* west side: the store (boarded up), the sheriff's office (locked), the doctor */
bld(-6.2,.5,PI/2,6.6,3.8,[.5,.42,.34],{win:[-2,2],dead:1,posts:4,ds:'plank'});board(-6.2,.5,PI/2,4,3.6,.9);col(-13.9,-5.85,-2.8,3.8);
bld(-6.2,10.4,PI/2,5.4,3.4,[.44,.36,.3],{win:[-1.6,1.6],doc:1,posts:3});board(-6.2,10.4,PI/2,3.55,2.6,.7);col(-13.9,-5.85,7.7,13.1);
at(mul(T(-6.2,0,17.6),RY(PI/2)),()=>sign('sgG',0,3.82,.1,3,.9));bld(-6.2,17.6,PI/2,7,3.3,[.62,.6,.54],{win:[-2.1,2.1]});col(-13.9,-5.85,14.1,21.1);
fence(-19,14.1,-13.9,14.1);fence(-19,14.1,-19,21.1);fence(-19,21.1,-13.9,21.1);
/* the depot, by the tracks */
at(T(-9.6,0,28.4),()=>sign('sgM',0,3.5,.1,3.1,.95));bld(-9.6,28.4,0,7.5,3.2,[.48,.36,.28],{win:[-2.4,2.4],dead:1,posts:4});col(-13.4,-5.8,21.4,28.75);w.box(-9.6,0,30.2,9.5,.3,1.6,[.34,.26,.2],1);col(-14.4,-4.8,29.4,31);
/* the livery: a barn you can walk straight through */
at(mul(T(TW2.lv[0],0,TW2.lv[1]),RY(TW2.lv[2])),()=>{const k=[.4,.3,.24],dk=k.map(v=>v*.6);for(const e of[-1,1]){w.box(e*4,0,-4.5,.3,4.6,9,k,.8);for(let i=0;i<3;i++){w.box(e*2.75,0,-1.8-2.4*i,2.2,1.25,.12,dk,1);w.box(e*1.7,0,-1.8-2.4*i,.14,1.7,.14,dk)}w.box(e*2.9,0,-7.9,1.6,.7,1.1,[.6,.5,.26],1)}
w.box(0,4.6,-4.5,8.6,.22,9.6,dk,1);for(const z of[0,-9]){w.box(0,3.3,z,8.3,1.3,.25,k,.8);w.box(0,4.6,z,5.4,1.1,.25,k,.8);w.box(0,5.7,z,2.6,.7,.25,k,.8)}w.box(0,3.45,.16,3.4,.8,.06,[.3,.24,.2]);
for(const e of[-1,1])w.box(e*2.6,0,2.4,.14,1,.14,dk);w.box(0,.9,2.4,5.4,.12,.12,dk)});
for(const e of[-1,1])rc(TW2.lv[0],TW2.lv[1],TW2.lv[2],e*4-.35,e*4+.35,-9,0);rc(TW2.lv[0],TW2.lv[1],TW2.lv[2],-2.8,2.8,2.25,2.55);
/* the corral, out past the bend */
{const cx=9,cz=-33,a=-.6,hw=6,hd=4,k=[.3,.22,.19];at(mul(T(cx,0,cz),RY(a)),()=>{for(const[u0,v0,u1,v1]of[[-hw,-hd,hw,-hd],[hw,-hd,hw,hd],[-hw,hd,-1.2,hd],[1.2,hd,hw,hd],[-hw,-hd,-hw,hd]]){const l=hypot(u1-u0,v1-v0),ax=u1!==u0;for(let i=0;i<=l/2;i++)w.box(ax?u0+i*2*sign_(u1-u0):u0,0,ax?v0:v0+i*2*sign_(v1-v0),.16,1.5,.16,k);for(const y of[.6,1.2])w.box((u0+u1)/2,y,(v0+v1)/2,ax?l:.1,.12,ax?.1:l,k,1)}});
for(const[u0,u1,v0,v1]of[[-hw,hw,-hd-.15,-hd+.15],[hw-.15,hw+.15,-hd,hd],[-hw,-1.2,hd-.15,hd+.15],[1.2,hw,hd-.15,hd+.15],[-hw-.15,-hw+.15,-hd,hd]])rc(cx,cz,a,u0,u1,v0,v1)}
/* the graveyard, behind the undertaker. The gate is on the alley */
fence(14.2,11.5,23,11.5);fence(23,11.5,23,22.6);fence(14.2,22.6,23,22.6);fence(14.2,11.5,14.2,12.5);fence(14.2,15.3,14.2,22.6);
for(let i=0;i<9;i++){const x=16+(i%3)*2.6+((i*7)%3)*.2,z=14+floor(i/3)*3-.3*(i%2);if(i%2){w.box(x,0,z,.1,1.1,.08,[.3,.24,.22]);w.box(x,.7,z,.55,.12,.07,[.3,.24,.22])}else W_.box(x,0,z,.6,.75+.1*(i%3),.14,[.34,.33,.32]);G('dirt').quad([x-.5,.03,z+1.9],[x+.5,.03,z+1.9],[x+.5,.03,z+.25],[x-.5,.03,z+.25],[.5,.36,.31],1,.5);col(x-.35,x+.35,z-.12,z+.12)}
/* the Mercy sign, across the street where you come in */
for(const s_ of[-1,1]){w.box(s_*3,0,24,.36,5.2,.36,[.3,.2,.17]);w.box(s_*2.5,4.2,24,.9,.18,.2,[.3,.2,.17]);col(s_*3-.25,s_*3+.25,23.75,24.25)}w.box(0,4.9,24,7.4,.3,.3,[.3,.2,.17]);at(mul(T(0,0,24),RY(PI)),()=>sign('sgM',0,3.75,.1,3.1,.95));at(T(0,0,24),()=>sign('sgM',0,3.75,.1,3.1,.95));w.box(0,3.72,24,3.2,1,.12,[.25,.16,.13]);
fence(-6.2,24,-3.2,24);fence(3.2,24,6.2,24);
/* the well and the dead tree, moved to the bend */
md(G,'well',-3.4,0,-6.1,.4,{t:{stone:'rock'},s:[1.06,1,1.06],k:[.58,.46,.42],kt:{stone:[.55,.5,.48]}});col(-4.35,-2.45,-7.05,-5.15);br(T(-10,0,-3.2),2.4,.24,3);col(-10.3,-9.7,-3.5,-2.9);
/* things left lying about */
md(G,'wagon',-12.5,0,5.6,1.5,{s:.92,k:[.52,.42,.38],kt:{canv:[.62,.55,.48]}});col(-13.4,-11.6,4.1,7.1);md(G,'bench',5.3,.18,5.2,-PI/2,{s:[.8,1,.9],k:[.55,.45,.4]});
for(const[x,z,n]of[[-5.4,-2.2,'barrel'],[-5.3,3.2,'barrelh'],[5.4,11.9,'barrelw'],[5.2,15.9,'barrel'],[-5.3,13.6,'barrel'],[-1.5,-12.6,'barrelw']]){md(G,n,x,0,z,x*3,{s:.86,k:[.62,.5,.44]});col(x-.32,x+.32,z-.32,z+.32)}
md(G,'crate',-5.2,0,7.2,.2,{s:[1.3,1.2,1.3],k:[.6,.48,.42]});col(-5.8,-4.6,6.6,7.8);md(G,'tower',7,-.02,36,.5,{k:[.5,.38,.34]});
/* the end of the tracks, and the trees all round */
track0(w,32,4.2,44);xsign(w,34.2);for(let i=0;i<64;i++){const a=i/64*2*PI,r=44+((i*13)%9)*1.4;tree(G('bark'),sin(a)*r*1.02,-8+cos(a)*r*1.05,7+(i*7)%4,i+3)}for(let i=0;i<22;i++)tree(G('bark'),-40+i*3.7,39+((i*13)%7),7+(i*5)%4,i+11);
col(-42,-38,-70,48);col(38,42,-70,48);col(-42,42,-56,-52);col(-42,42,37.5,40)});
"""
SCN=SCN.replace("sign_(","Math.sign(")
rep("SC.town=scene(","const TW2={sw:[-4,-15,.37],lv:[21,-25,-2.4]};"+SCN+"\nSC.town=scene(")
# light and sky for the preview
rep("const town=scn==='town',fl=","const town2=scn==='town2',town=scn==='town',fl=")
rep("if(town){gl.uniform3f(U.a1,.46,.27,.27);","if(town2){gl.uniform3f(U.a1,.46,.27,.27);gl.uniform3f(U.a2,.2,.1,.1);gl.uniform3fv(U.md,norm([.15,.42,.9]));gl.uniform3f(U.mc,.42,.3,.24);gl.uniform3f(U.fc,.4,.225,.18);gl.uniform1f(U.fd,.0235*min(1,cam.fov/40));"
 "if(cam.z<3)li.push([TW2.sw[0]+.8,2,TW2.sw[1]+2.3,8,1.5,1.15,.55],[TW2.sw[0]-3.5,2,TW2.sw[1]+1.5,5,.8,.6,.25],[5.8,2.4,-3,7,1.8,1.35,.65],[4,2,7.7,6,1.7,1.4,.8]);else li.push([4,2,7.7,6,1.7,1.4,.8],[-4,2.1,17.6,6.5,1.7,1.5,1.05],[5.8,2.4,-3,7,1.8,1.35,.65],[0,3.4,24,6,.5,.36,.3])}else if(town){gl.uniform3f(U.a1,.46,.27,.27);")
rep("if(town){gl.uniform1f(U.sky,1);gl.depthMask(false);draw(skyM,'sky',T(cam.x,0,cam.z));gl.depthMask(true);gl.uniform1f(U.sky,0);",
    "if(town2){gl.uniform1f(U.sky,1);gl.depthMask(false);draw(skyM,'sky',T(cam.x,0,cam.z));gl.depthMask(true);gl.uniform1f(U.sky,0);for(const[t,m]of SC.town2.g)t==='win'||t==='winH'?draw(m,'win',ID,ONE,.92):t==='winD'?draw(m,'win',ID,[.1,.075,.085],.5):draw(m,t);if(BMON)BMX.prop('saloon').part('t',mul(T(TW2.sw[0],0,TW2.sw[1]),RY(TW2.sw[2])),ONE,ONE);for(const[t,m]of SC.town2.sg)draw(m,t)}else if(town){gl.uniform1f(U.sky,1);gl.depthMask(false);draw(skyM,'sky',T(cam.x,0,cam.z));gl.depthMask(true);gl.uniform1f(U.sky,0);")
# the way in: only with #street on the address
rep("let JO=-1;const jList=","if(/street/.test(location.hash))JG.push(['Preview (not in the game yet)',[['st','Preview: walk the new street']]]);let JO=-1;const jList=")
rep("const[,,d,f]=JUMPS[k];","const ST=k==='st',[,,d,f0]=JUMPS[ST?0:k],f=ST?()=>go('town2',0,22,PI,'This is only a look at the new street. Nobody is home.'):f0;")
rep("for(const u of USE[scn]){","for(const u of USE[scn]||[]){")
open(p,'w').write(s);print('p200 ok',len(s))
