# the details test copy: v99 -> /home/claude/gamedet/index.html. The main game is not touched.
s=open('/home/claude/game/index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
AMB=r"""
/* ============ small details (a test copy). None of them touch the story, and they use their own dice so the story's dice roll the same ============ */
let dS=20260101;const dR=()=>(dS=(dS*1103515245+12345)&0x7fffffff)/0x7fffffff,dRr=(a,b)=>a+dR()*(b-a);
const dTL={p:[],fp:[],t:{},px:0,pz:0,sp:0,still:0,acc:0,scn:'',crow:{seen:0,armed:0,gone:-1e9},tw:null,sw:null,gn:null,wisp:null},
/* true once every a to b seconds */
dN=(k,a,b)=>{const t=dTL.t;if(t[k]===undefined)t[k]=tm+dRr(a,b)*.6;if(tm>=t[k]){t[k]=tm+dRr(a,b);return true}return false},
dP=o=>{if(dTL.p.length<110)dTL.p.push({t:0,vx:0,vy:0,vz:0,...o})},
dSHELF=[...Array(16)].map((_,i)=>[-3.2+((i*37)%16)*.48,1.3+((i*53)%7)*.22,-6.52]),dBARG=[[-2.4,-4.4],[1.9,-4.5],[2.15,-4.4],[2.02,-4.6]],
dDOCB=[1.25,1.72,2.19].flatMap(y=>[...Array(9)].map((_,i)=>[-1.05+i*.29,y+.22,-3.2])),dCROW=[-8.8,2.52,13.4],dWELL=[6.8,7.5];
function ambStep(dt){if(mode!=='play'&&mode!=='cut')return;
const mv=hypot(pl.x-dTL.px,pl.z-dTL.pz);dTL.sp=lerp(dTL.sp,mv/max(dt,.001),.2);dTL.px=pl.x;dTL.pz=pl.z;dTL.still=dTL.sp<.15?dTL.still+dt:0;
if(dTL.scn!==scn){dTL.scn=scn;dTL.p.length=0;dTL.fp.length=0;dTL.tw=dTL.sw=dTL.gn=dTL.wisp=null;dTL.acc=0}
const play=mode==='play',quiet=S.quiet>0,fwx=sin(pl.yaw),fwz=cos(pl.yaw),woods=scn==='out'&&pl.x>-12,bog=scn==='out'&&pl.x<-13;
for(const q of dTL.p){q.t+=dt;q.x+=q.vx*dt;q.y+=q.vy*dt;q.z+=q.vz*dt;if(q.g)q.vy-=q.g*dt;if(q.sw&&q.y>(q.fl||0)+.02){q.x+=sin(tm*q.sw+q.ph)*dt*.3;q.z+=cos(tm*q.sw*1.3+q.ph)*dt*.3}if(q.fl!==undefined&&q.y<q.fl){q.y=q.fl;q.vx=q.vz=q.vy=0}
if(q.t>=q.L&&q.pop){ripple(q.x,q.z,.32);A.t(dRr(520,820),.05,.012,'sine',1150)}}
dTL.p=dTL.p.filter(q=>q.t<q.L);
/* your own footprints, outdoors */
if(play&&(scn==='town'||scn==='out')){dTL.acc+=mv;if(dTL.acc>.66&&mv<1){dTL.acc=0;dTL.side=-(dTL.side||1);dTL.fp.push({x:pl.x+fwz*.1*dTL.side,z:pl.z-fwx*.1*dTL.side,a:pl.yaw,t:tm});if(dTL.fp.length>16)dTL.fp.shift()}}
if(scn==='town'){
/* a twist of dust that crosses the street and dies */
if(play&&!calm&&!dTL.sw&&dN('swirl',16,34)){const d=dRr(4,9),o=dRr(-4,4);dTL.sw={x:pl.x+fwx*d+fwz*o,z:pl.z+fwz*d-fwx*o,t:0,vx:dRr(-.7,.7),vz:dRr(-.7,.7)}}
if(dTL.sw){const w=dTL.sw;w.t+=dt;w.x+=w.vx*dt;w.z+=w.vz*dt;if(w.t>4.5)dTL.sw=null}
/* a tumbleweed, once in a while */
if(play&&!dTL.tw&&dN('tumble',80,150)){const sd=dR()<.5?-1:1;dTL.tw={x:pl.x+fwx*11+fwz*10*sd,z:pl.z+fwz*11-fwx*10*sd,vx:-fwz*2.3*sd,vz:fwx*2.3*sd,t:0}}
if(dTL.tw){const w=dTL.tw;w.t+=dt;w.x+=w.vx*dt;w.z+=w.vz*dt;if(w.t>9)dTL.tw=null}
/* the crow in the dead tree. It watches you until you look away */
{const c=dTL.crow,a=aim(cam,dCROW),off=abs(angd(cam.yaw,a.yaw)),d=hypot(pl.x-dCROW[0],pl.z-dCROW[2]);if(tm-c.gone>240){if(d<17&&off<.35){c.seen+=dt;if(c.seen>1.5)c.armed=1}if(c.armed&&off>1.15){c.gone=tm;c.seen=0;c.armed=0;if(!quiet)A.n(.25,.05,1800,700,'bandpass')}}}
if(play&&!quiet){if(dN('train',170,320)){A.t(311,2.6,.016,'sine',311);A.t(370,2.6,.012,'sine',370);A.t(311,1.3,.01,'sine',300,3)}
if(S.slept&&!(ROU&&!ROU.hide)&&dN('howl',160,300)){A.t(290,2.8,.018,'sine',430);A.t(430,1.7,.014,'sine',300,2.3)}
if(hypot(pl.x-dWELL[0],pl.z-dWELL[1])<2&&dN('well',4,7)){A.t(900,.07,.03,'sine',500);A.t(700,.1,.012,'sine',420,.36)}}}
if((scn==='town'||scn==='out')&&play&&!quiet&&dN('wind',18,42)){const d=dRr(2.5,4.2);A.n(d,.05,dRr(260,340),160,'bandpass');A.n(d*.7,.03,520,300,'bandpass',d*.25)}
if(woods){
/* leaves coming down, and the ones you kick up */
if(dTL.p.filter(q=>q.k==='leaf').length<10&&dN('leaf',.5,1.5))dP({k:'leaf',x:pl.x+dRr(-7,7),y:dRr(3,5),z:pl.z+dRr(-7,7),vy:-dRr(.35,.6),L:14,fl:.02,sw:dRr(1,2),ph:dR()*6,c:[.34+dR()*.12,.2,.1]});
if(play&&dTL.sp>3.4&&dN('kick',.22,.4))for(let i=0;i<2;i++)dP({k:'leaf',x:pl.x+dRr(-.2,.2),y:.05,z:pl.z+dRr(-.2,.2),vx:dRr(-.8,.8),vy:dRr(1,1.6),vz:dRr(-.8,.8),g:4,L:5,fl:.02,sw:1.5,ph:dR()*6,c:[.3,.19,.1]});
/* an owl that answers when you stop */
if(play&&!quiet&&dTL.still>3&&dN('owl',22,42)){A.t(340,.35,.03,'sine',322);A.t(332,.55,.03,'sine',300,.52)}}
if(bog){
/* bubbles in the swamp water, and a frog that goes in ahead of you */
if(dN('bub',.7,2.2)){const x=pl.x+dRr(-6,6),z=pl.z+dRr(-6,6);if(swD(x,z)>.12)dP({k:'bub',x,y:.046,z,L:dRr(.6,1.1),pop:1})}
if(play&&!quiet){const x=pl.x+fwx*3.6,z=pl.z+fwz*3.6;if(swD(x,z)>.1&&swD(pl.x,pl.z)<.05&&dN('frog',9,20)){ripple(x,z,.8);A.n(.13,.1,520,200,'lowpass')}
if(!(S.si&&S.si.s)&&dN('croak',2.5,7)){A.t(150,.12,.02,'square',110);A.t(150,.12,.014,'square',110,.19)}}
/* gnats over the nearest shallows */
if(dN('gnat',1,1.5)){dTL.gn=null;for(let d=2;d<8;d+=.7){const x=pl.x+fwx*d,z=pl.z+fwz*d,w=swD(x,z);if(w>.04&&w<.45){dTL.gn=[x,z];break}}}
/* a pale light a long way off that goes out when you look straight at it */
if(!dTL.wisp&&dN('wisp',35,80)){const a=pl.yaw+(dR()<.5?-1:1)*dRr(.5,1.2);dTL.wisp={p:[pl.x+sin(a)*26,1.3,pl.z+cos(a)*26],t:0,out:0}}
if(dTL.wisp){const w=dTL.wisp;w.t+=dt;if(abs(angd(cam.yaw,aim(cam,w.p).yaw))<.13)w.out=max(w.out,.01);if(w.out){w.out+=dt*1.6;if(w.out>1)dTL.wisp=null}else if(w.t>30)w.out=.01}}
if(scn==='sal'){
/* sawdust at your feet, and a piano string that settles */
if(play&&dTL.sp>.8&&dN('saw',.16,.3))for(let i=0;i<2;i++)dP({k:'saw',x:pl.x+dRr(-.15,.15),y:.03,z:pl.z+dRr(-.15,.15),vx:dRr(-.35,.35),vy:dRr(.35,.7),vz:dRr(-.35,.35),g:3.4,L:.7,fl:.012,c:[.6,.46,.28]});
if(play&&!quiet&&dN('piano',60,130))A.t([98,110,130.8][floor(dR()*3)],2.6,.022,'triangle')}
if(scn==='mor'){
/* your breath, down there, and the ceiling dripping */
if(dN('breath',3.2,4.3))for(let i=0;i<3;i++)dP({k:'puff',x:cam.x+sin(cam.yaw)*.35,y:cam.y-.13,z:cam.z+cos(cam.yaw)*.35,vx:sin(cam.yaw)*.22+dRr(-.04,.04),vy:.05,vz:cos(cam.yaw)*.22+dRr(-.04,.04),L:1.5+i*.25,s:.1+i*.03,b:.085});
if(play&&dN('drip',3,8))A.t(1500,.05,.02,'sine',800)}
if(scn==='lob'&&play&&!quiet&&dN('creak',35,70)){A.n(.3,.08,260,120,'lowpass');A.n(.2,.06,300,100,'lowpass',.55)}
if(scn==='hall'&&play&&!quiet&&dN('cough',50,95))for(let i=0;i<2;i++)A.n(.09,.06,700,300,'bandpass',i*.23);
/* dust off Oscar's broom, on the stroke */
if(scn==='bsh'&&osc.brm&&osc.bre&&!osc.hide){const e=osc.bre,o=dTL.br||e,v=hypot(e[0]-o[0],e[2]-o[2])/max(dt,.001);dTL.br=[...e];if(v>.45&&v<6&&e[1]<.3&&dN('broom',.07,.13)){for(let i=0;i<2;i++)dP({k:'saw',x:e[0]+dRr(-.06,.06),y:.03,z:e[2]+dRr(-.06,.06),vx:(e[0]-o[0])/max(dt,.001)*.25+dRr(-.15,.15),vy:dRr(.15,.4),vz:(e[2]-o[2])/max(dt,.001)*.25+dRr(-.15,.15),g:1.1,L:dRr(.7,1.2),fl:.012,c:[.5,.44,.36]});if(dR()<.5)dP({k:'puff',x:e[0],y:.08,z:e[2],vx:dRr(-.05,.05),vy:.07,vz:dRr(-.05,.05),L:1.3,s:.14,b:.035})}}
/* steam off his muzzle */
if(ROU&&!ROU.hide&&ROU.head&&dN('rbr',1.5,2.3))dP({k:'puff',x:ROU.head[0],y:ROU.head[1],z:ROU.head[2],vx:dRr(-.05,.05),vy:.12,vz:dRr(-.05,.05),L:1.3,s:.13,b:.1})}
function ambDraw(li){if(mode==='menu'||mode==='title')return;const warm=l=>l[1]>=1.5&&l[4]>l[5]&&l[5]>l[6];
for(const q of dTL.p){const u=q.t/q.L;if(q.k==='leaf')draw(MS.cube,'white',mul(T(q.x,q.y,q.z),RY(q.ph+(q.y>q.fl+.01?q.t*2:0)),RX(q.y>q.fl+.01?sin(q.t*3+q.ph)*1.2:0),Sc(.055,.004,.036)),q.c);
else if(q.k==='saw')draw(MS.cube,'white',mul(T(q.x,q.y,q.z),Sc(.014*(1-u*.5))),q.c);
else if(q.k==='bub'){const r=.018+.032*u;draw(MS.ball,'white',mul(T(q.x,.046,q.z),Sc(r,r*.62,r)),[.42,.5,.42],.15)}}
for(const f of dTL.fp){const k=clamp((9-(tm-f.t))/2);if(k>0)draw(MS.cube,'white',mul(T(f.x,.007,f.z),RY(f.a),Sc(.08*k,.004,.19*k)),[.25,.15,.12])}
if(scn==='town'){
if(dTL.sw){const w=dTL.sw,k=min(1,w.t,(4.5-w.t)*1.2);for(let i=0;i<11;i++){const a=tm*4.4+i*.71,r=.1+.035*i;draw(MS.cube,'white',mul(T(w.x+cos(a)*r,.04+i*.085,w.z+sin(a)*r),RY(a),Sc(.034*k)),[.74,.56,.44],.25)}}
if(dTL.tw){const w=dTL.tw,M=mul(T(w.x,.27+abs(sin(w.t*3.1))*.11,w.z),RY(atan2(w.vx,w.vz)),RX(w.t*7));draw(MS.ball,'fur',mul(M,Sc(.25)),[.5,.4,.26]);for(let i=0;i<7;i++)draw(MS.cube,'white',mul(M,RY(i*.9),RX(i*1.3),Sc(.012,.6,.012)),[.36,.27,.17])}
if(tm-dTL.crow.gone>240){const c=dCROW,a=atan2(pl.x-c[0],pl.z-c[2]),B=mul(T(...c),RY(a*.25));draw(MS.ball,'white',mul(B,T(0,.07,0),RX(-.3),Sc(.085,.075,.15)),[.03,.03,.035]);draw(MS.cube,'white',mul(B,T(0,.05,-.14),RX(.5),Sc(.05,.012,.11)),[.03,.03,.035]);const Hd=mul(T(c[0],c[1]+.16,c[2]),RY(a),T(0,0,.05));draw(MS.ball,'white',mul(Hd,Sc(.05)),[.035,.035,.04]);draw(MS.cube,'white',mul(Hd,T(0,-.005,.055),Sc(.014,.014,.05)),[.2,.17,.1])}}
if(scn==='out'&&dTL.gn){const g=dTL.gn;for(let i=0;i<12;i++)draw(MS.cube,'white',mul(T(g[0]+sin(tm*2.3+i*1.7)*.28+sin(tm*5+i)*.05,.55+.2*sin(tm*1.9+i*2.3),g[1]+cos(tm*2.7+i*1.1)*.28),Sc(.008)),[.04,.04,.03])}
/* moths at anything warm and lit */
for(const l of li){if(!warm(l)||hypot(l[0]-cam.x,l[2]-cam.z)>13)continue;for(let i=0;i<2;i++){const a=tm*(2.6+i)+i*2.1+l[0];draw(MS.cube,'white',mul(T(l[0]+cos(a)*.2,l[1]+.05+.08*sin(tm*5+i*3),l[2]+sin(a*1.3)*.2),RY(a),RZ(sin(tm*38+i)*.9),Sc(.03,.003,.016)),[.7,.66,.56],.25)}}
/* everything that glows goes on last, with the fog off so the dark around each one stays dark */
const pr=gl.getParameter(gl.CURRENT_PROGRAM),fd0=gl.getUniform(pr,U.fd);gl.uniform1f(U.fd,0);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.depthMask(false);
const B=(e,z,c)=>{const a=aim(cam,e);draw(haloM,'halo',mul(T(...e),RY(a.yaw+PI),RX(a.pitch),Sc(z)),c,1)},gk=i=>max(0,sin(cam.x*2.6+cam.z*3.1+cam.yaw*4.3+i*2.4))**30;
for(const q of dTL.p)if(q.k==='puff'){const u=q.t/q.L,b=q.b*sin(min(1,u*4)*PI/2)*(1-u);B([q.x,q.y,q.z],q.s*(1+u*2.2),[b,b,b*1.05])}
if(scn==='sal'){dSHELF.forEach((p,i)=>{const b=gk(i);if(b>.02)B(p,.1+.16*b,[b,b*.93,b*.75])});dBARG.forEach((p,i)=>{const b=gk(i+20);if(b>.02)B([p[0],1.2,p[1]],.09+.12*b,[b,b*.95,b*.8])});
for(let i=0;i<3;i++)draw(haloM,'halo',mul(T(-1+i*2.6+sin(tm*.05+i*2)*1.2,2.05+i*.07,-.6+cos(tm*.04+i)*1.5),RX(PI/2),Sc(6)),[.03,.028,.026],1);
for(let i=0;i<candles.length;i+=2){const c=candles[i],u=(tm*.3+i*.37)%1;B([c[0],c[1]+.25+u*.45,c[2]],.05+.08*u,[.05*(1-u),.05*(1-u),.05*(1-u)])}}
else for(const l of li){if(!warm(l)||scn==='town'||scn==='out')continue;for(let i=0;i<2;i++){const u=(tm*.28+i*.5+l[0])%1;B([l[0]+sin(tm+i)*.015,l[1]+.16+u*.5,l[2]],.05+.08*u,[.045*(1-u),.045*(1-u),.045*(1-u)])}}
if(scn==='doc')dDOCB.forEach((p,i)=>{const b=max(0,1-abs(pl.x*1.4+cam.yaw*.8-p[0]-((i/9|0)-1)*.25)*5);if(b>.02)B(p,.05+.07*b,[b*.8,b*.8,b*.7])});
if(scn==='town'&&S.pny>0)for(let i=0;i<min(13,S.pny);i+=3){const b=gk(i+40);if(b>.02)B([18.1+((i*7)%5-2)*.05,.07,17.5+((i*3)%5-2)*.05],.05+.06*b,[b,b*.75,b*.4])}
if(scn==='out'){
/* fireflies that blink together, and go dark when he's close */
if(cam.x>-12&&!((S.chase||S.tail||S.clr)&&!MP[4].hide)){const bl=max(0,sin(tm*1.5))**3;if(bl>.02){const cx=floor(cam.x/6),cz=floor(cam.z/6);for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++){const h=abs(sin((cx+i)*12.9898+(cz+j)*78.233)*43758.5453)%1;if(h>.45)continue;const x=(cx+i+h*2)*6,z=(cz+j+(h*7%1))*6,y=.7+h*2.4+.15*sin(tm+h*9);B([x+sin(tm*.5+h*20)*.4,y,z+cos(tm*.4+h*30)*.4],.09,[.5*bl,.62*bl,.2*bl])}}}
if(dTL.wisp){const w=dTL.wisp,b=min(1,w.t/3)*(1-(w.out||0))*(.75+.25*sin(tm*2.2));B([w.p[0],w.p[1]+.25*sin(tm*.7),w.p[2]],.7,[.32*b,.4*b,.36*b])}}
gl.depthMask(true);gl.disable(gl.BLEND);gl.uniform1f(U.fd,fd0)}
function render(){"""
rep("\nfunction render(){",AMB)
rep("if(S.show)showDraw()}","try{ambDraw(li)}catch(e){if(!dTL.err){dTL.err=String(e);console.log('amb',e)}}if(S.show)showDraw()}")
rep("dtNow=dt;tm+=dt;sleepTick(dt);","dtNow=dt;tm+=dt;sleepTick(dt);try{ambStep(dt)}catch(e){if(!dTL.err2){dTL.err2=String(e);console.log('ambS',e)}}")
# everybody breathes a little when they stand
rep("+J.sh*.035,0),RZ(s*o),RX(-u)))","+(J.sh+(calm||p.dead||p.wolf?0:.2*sin(tm*1.25+p.x*3+p.z*2)))*.035,0),RZ(s*o),RX(-u)))")
rep(",M=(p0,p1)=>{const f=norm(sub(p1,p0)),x=norm(cross([.01,0,1],f))",",bre_=p.bre=e,M=(p0,p1)=>{const f=norm(sub(p1,p0)),x=norm(cross([.01,0,1],f))")
rep("<title>Southern Nights</title>","<title>Southern Nights (details test)</title>")
open('/home/claude/gamedet/index.html','w').write(s);print('details copy',len(s))
