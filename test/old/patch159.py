# v1.12 (Noah, 29 Dec: "You can also go ahead with all those detail upgrades if you haven't implemented those yet."):
# a second batch of the small details from his detail ideas list. None of them touch the story, and they use the details' own dice.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
AMB2=r"""
/* ============ small details, second batch ============ */
const d2={scn:'',door:-99,page:-99,leaf:0,win:null,winN:0,key:null,bed:0,sk:0,sunk:-99,crow:-1e9,cfly:-99,shell:null,shN:0,mothN:0,moth:-99,
bar:{p:[-1.2,1.142,-4.4],i:0,air:0,next:0},plate:{p:[-2.06,.842,-1.45],i:0,air:0,next:0}},
dBAR=[[-1.2,1.142,-4.4],[1.1,1.142,-4.25],[3.2,1.142,-4.5],[0,1.142,-4.62]],dPLATE=[[-2.06,.842,-1.45],[-2.15,.842,-1.37],[-1.85,.752,-1.72]],dRING=[[-.7,-4.3],[.35,-4.52],[2.5,-4.3],[2.74,-4.38],[-2.9,-4.5]],dCROW2=[20.6,.99,13.4];
/* things that lie flat on something that already lies on something (a ring on the bar top, a moth on the glass) need the same lift the scenery gets, or they sink into it */
const rkM=(f,L=3)=>{const g=new Geo;f(g);for(let i=3;i<g.v.length;i+=11){g.v[i]*=L+1;g.v[i+1]*=L+1;g.v[i+2]*=L+1}return g.mesh()},cubeR=rkM(g=>g.box(0,0,0,1,1,1)),limbR=rkM(g=>g.box(0,-1,0,1,1,1)),
ringR=rkM(d=>{for(let i=0;i<24;i++){const a=i/24*2*PI,b=(i+1)/24*2*PI;d.quad([cos(a)*.84,0,sin(a)*.84],[cos(b)*.84,0,sin(b)*.84],[cos(b),0,sin(b)],[cos(a),0,sin(a)],ONE,1,1)}});
/* a fly: it walks a little, rests, and takes off when you get close */
function bugStep(f,dt,spots){const near=hypot(pl.x-f.p[0],pl.z-f.p[2]);
if(f.air>0){f.air+=dt;const u=min(1,f.air/1.8),a=f.a0+u*7,to=spots[f.i],k=sin(u*PI);f.p=[lerp(f.from[0],to[0],u)+sin(a)*.25*k,lerp(f.from[1],to[1],u)+.35*k,lerp(f.from[2],to[2],u)+cos(a)*.25*k];if(u>=1){f.air=0;f.walk=0;f.next=tm+dRr(1,4)}return}
if(near<1.05&&tm>(f.cool||0)&&mode==='play'){f.from=[...f.p];f.i=(f.i+1+floor(dR()*(spots.length-1)))%spots.length;f.air=.001;f.a0=dR()*6;f.cool=tm+3;if(!(S.quiet>0))A.t(210,.3,.008,'sawtooth',250);return}
if(tm>=f.next){f.walk=!f.walk;f.next=tm+(f.walk?dRr(.5,1.4):dRr(.8,3));if(f.walk){const a=dR()*6.28;f.d=[cos(a),sin(a)]}}
if(f.walk&&f.d){f.p[0]+=f.d[0]*.05*dt;f.p[2]+=f.d[1]*.05*dt;const q=spots[f.i],dx=f.p[0]-q[0],dz=f.p[2]-q[2],l=hypot(dx,dz);if(l>.12){f.p[0]=q[0]+dx/l*.12;f.p[2]=q[2]+dz/l*.12}}}
function bugDraw(f){draw(cubeR,'white',mul(T(f.p[0],f.p[1],f.p[2]),RY(f.d?atan2(f.d[0],f.d[1]):0),Sc(.008,.005,.012)),[.03,.03,.03]);if(f.air>0)draw(MS.cube,'white',mul(T(f.p[0],f.p[1]+.006,f.p[2]),RZ(sin(tm*60)*.6),Sc(.022,.002,.009)),[.5,.5,.5],.2)}
function amb2Step(dt,play,quiet){const was=d2.scn;if(was!==scn){d2.scn=scn;d2.leaf=0;if(scn==='sal'){d2.door=tm;if(!quiet&&was==='town')A.n(.3,.03,520,240,'bandpass',.25)}if(scn==='lob'&&was==='town')d2.page=tm}
if(scn==='sal'){bugStep(d2.bar,dt,dBAR);
/* one key goes down by itself */
if(play&&!quiet&&dN('pkey',50,110)){d2.key={i:floor(dRr(6,46)),t:tm};A.t([146.8,174.6,196,220][floor(dR()*4)],1.8,.02,'triangle')}}
if(scn==='lob'){/* the dead plant lets go of a leaf */if(play&&!d2.leaf&&dTL.still<1&&dN('pleaf',7,16)){d2.leaf=1;dP({k:'leaf',x:3.12,y:1.15,z:-4.22,vy:-.22,L:22,fl:.015,sw:1.1,ph:dR()*6,c:[.25,.2,.13]})}}
if(scn==='dep'){bugStep(d2.plate,dt,dPLATE);
/* a shell rolls a little way across his table */
if(play&&!d2.shell&&tm>d2.shN){d2.shell={t:0,x:-1.66,d:d2.shD=-(d2.shD||1)};d2.shN=tm+dRr(50,110);if(!quiet)for(let i=0;i<4;i++)A.t(2300,.03,.004,'sine',1900,i*.22)}
if(d2.shell){d2.shell.t+=dt;if(d2.shell.t>2.4){d2.shX=d2.shE;d2.shell=null}}}
if(scn==='my'){/* a moth at the glass */if(play&&tm>d2.mothN){d2.moth=tm;d2.mothN=tm+dRr(45,95)}if(tm-d2.moth<6&&play&&!quiet&&dN('mtap',.3,1))A.t(1700,.03,.01,'sine',1300)}
/* the bed, when you lie down on it */
if(d2.bed&&tm>=d2.bed){d2.bed=0;A.n(.26,.07,240,110,'lowpass');A.n(.2,.05,300,100,'lowpass',.32);for(let i=0;i<5;i++)dP({k:'puff',x:-2.15+dRr(-.4,.4),y:.62,z:-1.9+dRr(-.5,.5),vx:dRr(-.06,.06),vy:.1,vz:dRr(-.06,.06),L:1.7+i*.2,s:.16,b:.04})}
if(scn==='town'){
/* a lamp upstairs at the hotel goes out as you walk under it */
if(play&&!d2.win&&tm>d2.winN&&pl.x>9.5&&pl.x<13.2&&abs(pl.z+3)<1.6&&!S.fin){d2.win=tm;d2.winN=tm+dRr(150,260)}if(d2.win&&tm-d2.win>38)d2.win=null;
/* the graveyard: the gate creaks, dirt trickles off the newest mound, the crow leaves when the crickets do */
if(play&&!quiet&&hypot(pl.x-13.5,pl.z-14.8)<7&&dN('gate',9,21))A.n(.34,.045,640,260,'bandpass');
if(hypot(pl.x-22.05,pl.z-14.05)<10&&dN('crumb',2.5,6))for(let i=0;i<2;i++){const a=dR()*6.28;dP({k:'saw',x:22.05+cos(a)*.3,y:.27,z:14.05+sin(a)*.3,vx:cos(a)*.22,vy:0,vz:sin(a)*.22,g:.8,L:1.2,fl:.03,c:[.36,.24,.19]})}
if(tm-d2.crow>300&&(S.chase||S.seen&&!S.ch2&&hypot(rider.x-pl.x,rider.z-pl.z)<10)){d2.crow=tm;d2.cfly=tm;if(!quiet)A.n(.22,.05,1700,700,'bandpass')}}
if(scn==='out'){
/* bubbles where she went under */
const q=S.si;if(q&&!(q.m>1)){if(q.k<.3&&d2.sk>=.3)d2.sunk=tm;d2.sk=q.k;if(tm-d2.sunk<6&&dN('sbub',.2,.45))dP({k:'bub',x:q.x+dRr(-.4,.4),y:.046,z:q.z+dRr(-.4,.4),L:dRr(.5,.9),pop:1})}
/* sparks off his fire */
if(!(S.nm!==1&&!S.cf||(S.sw||0)<.05&&cam.x>-6)&&hypot(cam.x-HEZ[0],cam.z-HEZ[1])<30&&dN('hspk',.12,.45))dP({k:'spk',x:HEZ[0]+dRr(-.15,.15),y:.5,z:HEZ[1]+dRr(-.15,.15),vx:dRr(-.25,.25),vy:dRr(.7,1.4),vz:dRr(-.25,.25),L:dRr(.8,1.6)})}}
/* the saloon doors keep swinging for a few beats after you come through */
function salDoors(){const t=tm-d2.door,a=t<7&&!calm?.85*exp(-t*.75)*cos(t*5):0;for(const s of[-1,1])draw(MS.cube,'wood',mul(T(s*.92,.7,6.93),RY(-s*a*(s>0?1:.82)),T(-s*.44,0,0),Sc(.88,1.2,.05)),[.42,.23,.15])}
/* the portrait in the lobby. It hangs a little more crooked each night */
function lobPic(){const a=.03+(S.slept?.07:0)+(S.ch2?.07:0),M=mul(T(-5.95,2.2,3.7),RX(a),T(0,-.7,0));draw(MS.cube,'wood',mul(M,Sc(.06,.72,.56)),[.24,.14,.09]);draw(MS.cube,'white',mul(M,T(.05,.048,0),Sc(.03,.624,.464)),[.12,.1,.09])}
function crow2(c,a,up){const B=mul(T(c[0],c[1]+up,c[2]),RY(a*.25));draw(MS.ball,'white',mul(B,T(0,.07,0),RX(-.3),Sc(.085,.075,.15)),[.03,.03,.035]);draw(MS.cube,'white',mul(B,T(0,.05,-.14),RX(.5),Sc(.05,.012,.11)),[.03,.03,.035]);const Hd=mul(T(c[0],c[1]+up+.16,c[2]),RY(a),T(0,0,.05));draw(MS.ball,'white',mul(Hd,Sc(.05)),[.035,.035,.04]);draw(MS.cube,'white',mul(Hd,T(0,-.005,.055),Sc(.014,.014,.05)),[.2,.17,.1]);
if(up>0)for(const e of[-1,1])draw(MS.cube,'white',mul(B,T(e*.1,.1,0),RZ(e*sin(tm*17)*.9),Sc(.2,.012,.12)),[.03,.03,.035])}
function amb2Draw(li){
if(scn==='sal'){bugDraw(d2.bar);
for(const[x,z]of dRING)draw(ringR,'white',mul(T(x,1.141,z),Sc(.044)),[.25,.13,.08]);
draw(MS.cube,'white',mul(T(.95,1.141,-4.3),RY(.4),Sc(.2,.016,.13)),[.6,.56,.48]);draw(MS.cube,'white',mul(T(.99,1.155,-4.27),RY(.9),Sc(.11,.014,.1)),[.66,.62,.53]);
if(d2.key&&tm-d2.key.t<.9){const x=6.6-(-26+d2.key.i+.5)*.0228;draw(MS.cube,'white',mul(T(x,.7135,6.26),Sc(.019,.003,.13)),[.22,.19,.15])}}
if(scn==='lob'){/* the pendulum */const P=mul(T(-5.425,1.3,-2),RX(calm?0:.2*sin(tm*3.1)));draw(MS.limb,'white',mul(P,Sc(.012,.5,.012)),[.55,.42,.2]);draw(MS.ball,'white',mul(P,T(0,-.52,0),Sc(.02,.05,.05)),[.82,.64,.3],.12);
/* a page of the ledger lifts when you let the night in */const t=tm-d2.page,a=t<2.4?.5*sin(min(1,t/.5)*PI/2)*(1-clamp((t-.8)/1.5)):0;if(a>.01)draw(MS.cube,'white',mul(T(-2.3,1.218,-2.55),RZ(a),T(.125,0,0),Sc(.24,.003,.34)),[.86,.82,.68],.35)}
if(scn==='dep'){bugDraw(d2.plate);const h=d2.shell,x=h?(d2.shE=h.x+h.d*.34*(1-(1-min(1,h.t/2.2))**2)):d2.shX||-1.66;draw(MS.cube,'white',mul(T(x,.757,-1.52),RX(PI/2),T(0,-.022,0),RY(h?x*80:1),Sc(.013,.045,.013)),[.72,.55,.25],.08)}
if(scn==='my'&&tm-d2.moth<6){const u=tm-d2.moth,k=sin(min(1,u/.5)*PI/2)*clamp((6-u)*2);const M=T(.4+.38*sin(tm*3.1)*k+.1*sin(tm*7.3),1.62+.32*sin(tm*2.3),-2.925);for(const e of[-1,1])draw(cubeR,'white',mul(M,RY(e*(.25+.6*abs(sin(tm*38)))),T(e*.02,0,0),Sc(.036,.03,.003)),[.74,.71,.6],.4)}
if(scn==='town'){
if(d2.win)draw(cubeR,'white',mul(T(13.415,3.86,-3),Sc(.02,1.27,.9)),[.03,.022,.022]);
/* the sign. Somebody keeps painting a new number, and the newest one hasn't dried */
for(const e of[-1,1]){const L=.055+.025*sin(tm*.07);draw(limbR,'white',mul(T(-e*.83,3.915,17-e*.105),Sc(.014,L,.004)),[.78,.2,.13],.25)}
if(cam.x>4&&cam.z>6){/* dry grass between the graves, leaning with the wind */for(let i=0;i<9;i++){const x=14.5+i*.92,z=i%2?15.15:17.52,l=calm?0:.16*sin(tm*1.1+x*1.7)+.07*sin(tm*2.9+i);for(let j=0;j<4;j++)draw(MS.cube,'white',mul(T(x+j*.035,0,z+(j%2)*.04),RZ(l+j*.22-.33),RX(.12*j-.15),Sc(.009,.11+.035*j,.009)),[.52,.44,.24],.12)}
const f=tm-d2.cfly;if(tm-d2.crow>300)crow2(dCROW2,atan2(pl.x-dCROW2[0],pl.z-dCROW2[2]),0);else if(f<2.2)crow2([dCROW2[0]+f*2.2,dCROW2[1],dCROW2[2]+f*1.4],.6,.02+f*f*1.3)}}
if(scn==='out'){/* a dragonfly through the gnats */if(dTL.gn){const g=dTL.gn,u=(tm*.085)%1;if(u<.3){const v=u/.3,x=g[0]+lerp(-2.4,2.4,v),z=g[1]+.6*sin(v*9),y=.5+.07*sin(tm*8),M=mul(T(x,y,z),RY(PI/2+.6*cos(v*9)));draw(MS.cube,'white',mul(M,Sc(.008,.008,.075)),[.1,.3,.34],.2);for(const e of[-1,1])draw(MS.cube,'white',mul(M,T(0,.006,.012),RZ(e*(.2+sin(tm*70)*.5)),T(e*.03,0,0),Sc(.06,.002,.014)),[.55,.6,.6],.25)}}}
/* the flies that stay near him */
{const n=MP[4];if(n&&!n.hide&&(scn==='sal'||scn==='cab'&&S.nc||scn==='out'&&(S.chase||S.tail))){const h=bodyM(n).hd;for(let i=0;i<2;i++){const a=tm*(2.3+i*.7)+i*3;draw(MS.cube,'white',mul(T(h[12]+cos(a)*.24,h[13]+.12+.07*sin(tm*3.1+i*2),h[14]+sin(a*1.2)*.24),RY(a),Sc(.008,.005,.012)),[.03,.03,.03])}}}}
function amb2Glow(B,gk){
for(const q of dTL.p)if(q.k==='spk'){const u=q.t/q.L,b=(1-u)*(.7+.3*sin(tm*30+q.x*50));B([q.x+sin(q.t*5+q.z*9)*.05,q.y,q.z],.045,[b,b*.5,b*.1])}
if(scn==='town'){
/* the rails catch the red light */
if(cam.z>10)for(let i=0;i<10;i++){const x=clamp(floor(cam.x/1.5)*1.5+(i-5)*1.5,-29,1);for(const e of[-1,1]){const b=gk(i*3+e*7+50+x);if(b>.02)B([x,.2,22+e*.6],.05+.07*b,[b,b*.5,b*.4])}}
/* mist around the bottoms of the stones */
if(cam.x>4&&cam.z>5)for(let i=0;i<8;i++)draw(haloM,'halo',mul(T(14.8+((i*37)%8)+sin(tm*.07+i)*.6,.14+.03*(i%3),13.1+((i*53)%6)+cos(tm*.05+i*2)*.5),RX(PI/2),Sc(3.6)),[.034,.03,.032],1)}
/* where a hand wiped the barber's mirror */
if(scn==='bsh'){draw(haloM,'halo',mul(T(-.8,1.95,-3.99),RZ(.45),Sc(1,.2,1)),[.16,.17,.16],1);draw(haloM,'halo',mul(T(-.45,1.78,-3.99),RZ(.6),Sc(.5,.12,1)),[.11,.12,.11],1)}}
function render(){"""
rep("vx:dRr(-.05,.05),vy:.12,vz:dRr(-.05,.05),L:1.3,s:.13,b:.1})}\nfunction ambDraw(li){","vx:dRr(-.05,.05),vy:.12,vz:dRr(-.05,.05),L:1.3,s:.13,b:.1});amb2Step(dt,play,quiet)}\nfunction ambDraw(li){")
rep("/* everything that glows goes on last, with the fog off so the dark around each one stays dark */","amb2Draw(li);\n/* everything that glows goes on last, with the fog off so the dark around each one stays dark */")
rep("gl.depthMask(true);gl.disable(gl.BLEND);gl.uniform1f(U.fd,fd0)}\nfunction render(){","amb2Glow(B,gk);gl.depthMask(true);gl.disable(gl.BLEND);gl.uniform1f(U.fd,fd0)}"+AMB2)
# your prints fill with water in the mud
rep("for(const f of dTL.fp){const k=clamp((9-(tm-f.t))/2);if(k>0)draw(MS.cube,'white',mul(T(f.x,.007,f.z),RY(f.a),Sc(.08*k,.004,.19*k)),[.25,.15,.12])}",
    "for(const f of dTL.fp){const wet=scn==='out'&&f.x<-13.5,k=clamp(((wet?15:9)-(tm-f.t))/2);if(k>0)draw(MS.cube,'white',mul(T(f.x,.007,f.z),RY(f.a),Sc(.08*k,.004,.19*k)),wet?[.1,.14,.12]:[.25,.15,.12],wet?.3*clamp((tm-f.t-1)/3):0)}")
# the saloon doors: off the wall, drawn swinging
rep("w.box(s*1.05,0,6.95,.15,2.6,.15,[.25,.15,.1]);w.box(s*.48,.7,6.93,.88,1.2,.05,[.42,.23,.15],2)}","w.box(s*1.05,0,6.95,.15,2.6,.15,[.25,.15,.1])}")
rep("for(const[t,m]of SC.sal.g)draw(m,t);if(BMON)BMX.prop('piano')","for(const[t,m]of SC.sal.g)draw(m,t);salDoors();if(BMON)BMX.prop('piano')")
# the lobby portrait that hangs crooked
rep("for(const[z,k]of[[-.2,1],[3.7,.8]]){w.box(-5.95,1.5,z,.06,.9*k,.7*k,d);","for(const[z,k]of[[-.2,1]]){w.box(-5.95,1.5,z,.06,.9*k,.7*k,d);")
rep("all();if(scn==='cab'){","all();if(scn==='lob')lobPic();if(scn==='cab'){")
# the graveyard gate moves a little by itself
rep("const M=mul(T(13.5,0,13.98),RY(yardOpen()?1.35:0));","const M=mul(T(13.5,0,13.98),RY((yardOpen()?1.35:0)+(calm?0:.035*sin(tm*.9)+.014*sin(tm*2.3))));")
rep("async function sleep(){cut(1);const bed={x:-2.15,y:.92,z:-2.35};","async function sleep(){cut(1);d2.bed=tm+1.9;const bed={x:-2.15,y:.92,z:-2.35};")
open(p,'w').write(s);print('p159 ok',len(s))
