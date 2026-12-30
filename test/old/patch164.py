# v1.17 (Noah, 29 Dec: "back to the details and watching scenes"): the judge's drink at the bar, the bottle off the razor,
# and a third batch of small details.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# A. he brings the glass to his mouth instead of across his throat
rep("const a1=[...p.aR],lip=()=>reach(p,xf(bodyM(p).hd,[-.03,-.215,.15]));await tween(1.35,t=>{p.lean=.17*(1-t);const b=lip();p.aR=a1.map((v,i)=>lerp(v,b[i],t));p.hp=lerp(.42,.1,t);track(p,.1)()});",
"const a1=arm8(p.aR).slice(),lip=()=>{const r=rch(p,xf(bodyM(p).hd,[-.02,-.13,.18]),-1,.4);return[r[0],r[1],r[2],r[3],0,-.2,.8,0]};await tween(1.35,t=>{p.lean=.17*(1-t);const b=lip();p.aR=a1.map((v,i)=>lerp(v,b[i],t));p.hp=lerp(.42,.1,t);track(p,.1)()});")
rep("p.hp=lerp(.1,-.42,t);GL.f=1-t;","p.hp=lerp(.1,-.24,t);GL.f=1-t;")
# B. the empty bottle lands clear of the razor
rep("S.ybg=[12.05,.045,15.1,2.2];","S.ybg=[12.9,.045,13.95,2.2];")
# C. hooks
rep("function amb2Step(dt,play,quiet){","function amb2Step(dt,play,quiet){try{amb3Step(dt,play,quiet)}catch(e){if(!dTL.err2)dTL.err2=String(e)}")
rep("function amb2Draw(li){","function amb2Draw(li){amb3Draw(li);")
rep("function amb2Glow(B,gk){","function amb2Glow(B,gk){amb3Glow(B,gk);")
rep("(calm?0:abs(sin(pl.bob))*.04),yaw:pl.yaw,pitch:pl.pitch","(calm?0:abs(sin(pl.bob))*.04-stairDip()),yaw:pl.yaw,pitch:pl.pitch")
rep(":li.push([-1.1,1.2,-2.4,4.2,1.3*fl,1*fl,.55*fl],[4,2.2,-1.5",":li.push([-1.1,1.2,-2.4,4.2,...[1.3,1,.55].map(v=>v*fl*gutK())],[4,2.2,-1.5")
rep("draw(curt,'cloth',mul(T(4.72,0,-.06),","draw(curt,'cloth',mul(T(4.72,2.16,-.06),RZ(calm?0:.017*sin(tm*.8)+.008*sin(tm*1.9)-.012),T(0,-2.16,0),")
rep("draw(DCUP,'leath',mul(T(.2,.91,-10.02),Sc(1)),ONE)","draw(DCUP,'leath',mul(T(.2,.91,-10.02),cupJ()),ONE)")
rep("async function brush(){cut(1);","async function brush(){cut(1);d3.tap=tm+.5;")
# D. the third batch
# E. the sky's streaks used to stop dead at a line right over the Swallow. They wrap now
rep("x.beginPath();x.ellipse(R(0,w),y,R(30,150),R(1,6),0,0,7);x.fill()}\nconst m=x.createRadialGradient(512,122,14,512,122,90)","const X=R(0,w),a=R(30,150),b=R(1,6);for(const e of[-w,0,w]){x.beginPath();x.ellipse(X+e,y,a,b,0,0,7);x.fill()}}\nconst m=x.createRadialGradient(512,122,14,512,122,90)")
rep("/* the saloon doors keep swinging for a few beats","""/* ============ small details, third batch ============ */
const d3={scn:'',tap:-99,gut:-99,dip:-99,pz:0,rat:null,cup:-99,cr:0,sip:null,abG:0},
gutK=()=>{const t=tm-d3.gut;return t<0||t>2.8||calm?1:1-.6*sin(t/2.8*PI)*(.75+.25*sin(tm*31))},
stairDip=()=>{const t=tm-d3.dip;return t<0||t>.7?0:.055*sin(min(1,t*3.2)*PI)*exp(-t*2)},
cupJ=()=>{const t=tm-d3.cup;if(t<0||t>.75||calm)return ID;const k=sin(t/.75*PI);return mul(T(.012*k*sin(tm*61),.006*k*abs(sin(tm*47)),.012*k*cos(tm*53)),RZ(.07*k*sin(tm*57)))},
/* your shadow: legs, coat, neck, head, with nothing on top of anything else */
SHDM=rkM(g=>{const P=[[0,.07],[.46,.17],[.5,.25],[.79,.27],[.83,.07],[.85,.07],[.88,.12],[.96,.11],[1,.05]];for(let i=0;i<P.length-1;i++){const[a,w]=P[i],[b,v]=P[i+1];g.quad([-w,0,a],[w,0,a],[v,0,b],[-v,0,b],ONE,1,1)}},2),
/* four claws across the front of a stone */
CLWK=rkM(g=>{for(let i=0;i<4;i++){const x0=-.17+i*.06,y0=.5-.03*(i%2),h=.24+.05*((i*2)%3),dx=.05+.012*i,q=(w,z,c,a,b)=>{const P=[[x0-w*.3,y0-a],[x0+dx*.5-w,y0-h*.5],[x0+dx-w*.2,y0-h+b],[x0+dx+w*.2,y0-h+b],[x0+dx*.5+w,y0-h*.5],[x0+w*.3,y0-a]].map(p=>[p[0],p[1],z]);g.quad(P[1],P[4],P[5],P[0],c,1,1);g.quad(P[2],P[3],P[4],P[1],c,1,1)};q(.011,.076,[.74,.7,.64],0,0);q(.0045,.078,[.15,.13,.13],.015,.015)}},6),
/* a cobweb in a corner */
WEBM=mk(g=>{const N=5,L=i=>.62+.13*((i*3)%3),A=i=>-PI/2*(i/(N-1)),ln=(p,q,w)=>{const dx=q[0]-p[0],dy=q[1]-p[1],l=hypot(dx,dy)||1,nx=-dy/l*w,ny=dx/l*w;g.quad([p[0]-nx,p[1]-ny,0],[q[0]-nx,q[1]-ny,0],[q[0]+nx,q[1]+ny,0],[p[0]+nx,p[1]+ny,0],ONE,1,1)};for(let i=0;i<N;i++){ln([0,0],[cos(A(i))*L(i),sin(A(i))*L(i)],.0035);if(i)for(const k of[.3,.52,.74,.95]){const a=[cos(A(i-1))*L(i-1)*k,sin(A(i-1))*L(i-1)*k],b=[cos(A(i))*L(i)*k,sin(A(i))*L(i)*k],m=[(a[0]+b[0])/2*.9,(a[1]+b[1])/2*.9];ln(a,m,.0025);ln(m,b,.0025)}}}),
WEBS=[[-4.56,2.22,6.9,.3],[4.56,2.22,6.9,PI-.3],[-4.56,2.22,-7.9,-.3],[4.56,2.22,-7.9,PI+.3],[-1.46,2.22,4.42,-.3],[1.64,2.22,-4.92,.25]];
function amb3Step(dt,play,quiet){if(d3.scn!==scn){d3.scn=scn;d3.rat=null;d3.pz=pl.z;d3.cr=0;if(d3.sip){MP[0].aR=null;MP[0].hp=d3.sip.h;d3.sip=null}}
if(scn==='sal'){/* Abel has a drink in front of him, and now and then he takes a sip */const p=MP[0],q=d3.sip;
if(q){q.t+=dt;if(!play||quiet||p.hide||p.aR&&!p.aR._s){if(p.aR&&p.aR._s)p.aR=null;p.hp=q.h;d3.sip=null}
else{const t=q.t,k=t<1?t:t<2.3?1:max(0,1-(t-2.3)/1),tp=t<1?0:t<1.6?(t-1)/.6:t<1.95?1:max(0,1-(t-1.95)/.35),a=arm8(sipArm(p,k,q.f)).slice();a._s=1;p.aR=a;q.k=tp;p.hp=q.h-.16*ease(clamp(tp));if(t>3.3){p.aR=null;p.hp=q.h;d3.sip=null}}}
else if(play&&!quiet&&!p.hide&&p.pose==='stand'&&p.aR==null&&!p.hold&&hypot(p.x-pl.x,p.z-pl.z)>1.1&&p.hand&&dN('sip',16,34))d3.sip={t:0,f:[...p.hand],h:p.hp||0,k:0}}
if(scn==='cel'&&play&&!quiet&&S.ld&&!kell.hide&&dN('cup',9,19)){d3.cup=tm;for(let i=0;i<6;i++)A.t(dRr(1500,2100),.03,.012,'square',1200,i*.11)}
if(scn==='und'&&play&&!quiet){/* flies, down in the hole */const d=hypot(pl.x-2.35,pl.z+1.75);if(d<3.4&&dN('ubz',1.1,1.6))A.t(dRr(182,205),1.2,.013*(1-d/3.6),'sawtooth',dRr(188,214))}
if(scn==='lob'){/* one board on the stairs gives */const b=.35;if(play&&pl.x>4.1&&(d3.pz-b)*(pl.z-b)<0&&tm-d3.dip>1.2){d3.dip=tm;A.n(.22,.09,280,120,'lowpass');A.t(150,.16,.02,'sawtooth',96)}d3.pz=pl.z}
if(scn==='my'&&play&&!quiet&&!S.nt&&S.yd<.05&&dN('gut',50,105)){/* somebody goes by in the hall, and the lamp leans */d3.gut=tm;for(let i=0;i<5;i++)A.n(.09,.055-.018*abs(i-2)*.6,190,80,'lowpass',i*.52)}
if(scn==='bsh'){/* he wrings his hands before he ever says he's nervous */const o=osc,on=S.slept&&!S.ros&&!o.hide&&o.pose==='stand'&&mode==='cut'&&dl&&!o.hold&&!o.brm&&(o.aR==null||o.aR._w)&&(o.aL==null||o.aL._w);
if(on){const w=calm?0:sin(tm*2.6),R_=arm8(PO.clasp).slice(),L_=arm8(PO.clasp).slice();R_[1]+=.05*w;L_[1]-=.05*w;R_[3]+=.16*w;L_[3]+=.16*w;R_[5]+=.2*w;L_[5]-=.2*w;R_._w=L_._w=1;o.aR=R_;o.aL=L_}else{if(o.aR&&o.aR._w)o.aR=null;if(o.aL&&o.aL._w)o.aL=null}}
if(scn==='mor'){/* a rat along the foot of the shelves, always away from your light */const q=d3.rat,lit=MO.lit>0||S.lh>0;
if(!q&&play&&lit&&dN('rat',9,22)){const e=pl.x>=0?1:-1,f=cos(pl.yaw)>=0?1:-1,z=pl.z+f*2.1;if(z>-6.2&&z<2.6){d3.rat={e,z,f,t:0};A.t(2700,.05,.018,'sine',3300);A.t(2500,.06,.014,'sine',3000,.12)}}
if(q){q.t+=dt;q.z+=q.f*dt*(2.5+.8*sin(q.t*9));if(q.z<-6.6||q.z>2.95||q.t>4)d3.rat=null}}
/* dust where the rougarou comes down on all fours */
if(ROU&&!ROU.hide&&ROU.cr!=null){if(d3.cr<.6&&ROU.cr>=.9&&d3.lnd!==ROU){d3.lnd=ROU;for(let i=0;i<6;i++){const a=i*1.05;dP({k:'puff',x:ROU.x+cos(a)*.3,y:.08,z:ROU.z+sin(a)*.3,vx:cos(a)*.35,vy:.1,vz:sin(a)*.35,L:1.3+i*.08,s:.2,b:.06})}}if(ROU.cr<.5)d3.lnd=null;d3.cr=ROU.cr}}
function amb3Draw(li){
if(scn==='sal'){const p=MP[0];if(!p.hide&&p.pose==='stand'&&p.z<-3){const q=d3.sip,on=q&&p.grip&&q.t>.12&&q.t<3.2,M=on?mul(T(...gp(p,.046)),RY(p.yaw),RX(-1.05*(q.k||0)),T(0,-.03,0),Sc(1.25)):null;if(M){draw(glassM,'white',M,ONE,.2);draw(drinkM,'white',mul(M,T(0,.019,0),Sc(1,.03,1)),ONE,.35)}}}
if(scn==='mor'){for(const[x,y,z,a]of WEBS)draw(WEBM,'white',mul(T(x,y,z),RY(a+(calm?0:.05*sin(tm*.9+x))),RX(calm?0:.07*sin(tm*1.3+z)+.1*max(0,1-hypot(pl.x-x,pl.z-z)/2.5)*sin(tm*5))),[.47,.47,.5]);
const q=d3.rat;if(q){const x=q.e*4.1,M=mul(T(x,.045+.008*abs(sin(q.t*22)),q.z),RY(q.f>0?0:PI),Sc(1.45)),k=[.13,.1,.09];draw(MS.ball,'fur',mul(M,Sc(.045,.04,.09)),[.44,.35,.29]);draw(MS.ball,'fur',mul(M,T(0,.006,.1),Sc(.028,.027,.045)),[.44,.35,.29]);for(const e of[-1,1])draw(MS.ball,'white',mul(M,T(e*.02,.034,.088),Sc(.013,.015,.006)),[.42,.28,.26]);for(let i=0;i<4;i++)draw(MS.cube,'white',mul(M,T(.012*sin(q.t*16+i*1.1),-.012,-.1-i*.045),Sc(.008-.0012*i,.008,.05)),[.4,.27,.25]);for(const e of[-1,1])draw(MS.cube,'white',mul(M,T(e*.03,-.045,.05*sin(q.t*26+e)),Sc(.012,.02,.02)),k)}}
if(scn==='my'){draw(MS.cube,'white',mul(T(3.72,.958,-2.885),Sc(.022,.018,.07)),[.55,.5,.4]);const t=tm-d3.tap;if(t>0&&t<3.6){/* it runs brown for a second */const c=clamp((t-.9)/.9),w=.011+.002*sin(tm*40);draw(MS.cube,'white',mul(T(3.72,.79,-2.86),Sc(w,.17*min(1,t*6),w)),[lerp(.36,.72,c),lerp(.22,.84,c),lerp(.1,.84,c)],.15);}}
if(ROU&&!ROU.hide&&!ROU.off&&WB&&WB.wh&&ROU.jaw>.12){/* a strand of drool */for(const[x,z,l]of[[.035,.19,.12],[-.03,.15,.07]]){const a=xf(WB.wh,[x,-.12-.1*ROU.jaw,z]),L=l*(1+.35*sin(tm*1.4+x*60));draw(MS.limb,'white',mul(T(...a),RZ(calm?0:.12*sin(tm*2.1)),Sc(.005,L,.005)),[.74,.76,.68],.25);draw(MS.ball,'white',mul(T(a[0],a[1]-L,a[2]),Sc(.008)),[.8,.82,.74],.3)}}
if(scn==='town'){
/* where his claws have been, since that first night */
if(S.slept&&cam.x>7&&cam.z>8){for(let i=0;i<4;i++){const y=.9+.04*(i%2),h=[.3,.4,.36,.27][i];for(const e of[-1,1]){const M=mul(T(13.5+e*.034,y,12.86+i*.062),RX(.3+.03*i));draw(cubeR,'white',mul(M,Sc(.004,h,.016)),[.4,.29,.21]);draw(cubeR,'white',mul(M,T(e*.0015,.02,0),Sc(.004,h-.05,.008)),[.08,.04,.03])}}
draw(CLWK,'white',mul(T(18.5,0,18.4),RY(-PI/2-.1),RX(-.1),RZ(-.06)))}
/* your shadow, stretching away from whatever's lit behind you */
if(mode==='play'&&!S.yg&&!S.fin){let b=null,bk=0;for(const l of li){if(!(l[4]>l[6])||l[1]>3)continue;const d=hypot(pl.x-l[0],pl.z-l[2]),k=clamp(1-d/(l[3]*1.35))*min(1,l[4]);if(d>.6&&k>bk){bk=k;b=[l,d]}}
if(b&&bk>.05){const[l,d]=b,a=atan2(pl.x-l[0],pl.z-l[2]),L=clamp(d*.75,1.3,4.2);gl.enable(gl.BLEND);gl.blendColor(0,0,0,min(.5,.75*bk));gl.blendFunc(gl.CONSTANT_ALPHA,gl.ONE_MINUS_CONSTANT_ALPHA);gl.depthMask(false);draw(SHDM,'white',mul(T(pl.x,.014,pl.z),RY(a),Sc(1,1,L)),[.03,.015,.015]);gl.depthMask(true);gl.disable(gl.BLEND)}}}}
function amb3Glow(B,gk){
if(scn==='town'){
/* thin clouds going over, and more stars the later it gets */
for(let i=0;i<8;i++){const a=i*.83+tm*(.0035+.0012*(i%3)),r=52,y=15+((i*5)%4)*6.5;draw(haloM,'halo',mul(T(cam.x+sin(a)*r,y,cam.z+cos(a)*r),RY(a+PI),RZ(.03*((i%3)-1)),Sc(40+9*(i%3),2.2+.9*(i%3),1)),[.17,.055,.045],1)}
const n=S.fin?46:S.ev>=7?34:S.od?22:S.slept?12:0;for(let i=0;i<n;i++){const a=i*2.39996,y=17+((i*.6180339)%1)*26,b=.4+(calm?0:.22*sin(tm*(.8+(i%5)*.35)+i*2));B([cam.x+sin(a)*53,y,cam.z+cos(a)*53],.5+.35*((i*7)%3)/2,[b,b*.9,b*.82])}}
if(scn==='out'&&cabOK()){/* smoke off the cabin */const d=hypot(cam.x+2.2,cam.z-OZ-4.4),f=clamp((34-d)/12);if(f>0)for(let i=0;i<9;i++){const u=(tm*.075+i/9)%1,b=.11*f*sin(min(1,u*6)*PI/2)*(1-u);B([-2.2+u*u*1.7+.12*sin(tm*.6+i*2),5.25+u*3.4,OZ+4.4+.1*cos(tm*.5+i)],.5+1.3*u,[b,b*.95,b*.95])}}
if(scn==='cab')for(let i=0;i<14;i++){/* dust hanging in the lamplight */const h=(i*.6180339)%1,a=i*2.4+tm*.07*(i%2?1:-1),r=.22+.5*h,b=.3*(.55+.45*sin(tm*.7+i*1.9));B([-1.9+cos(a)*r,1.0+((i*.7548777+tm*.013)%1)*.9,1.1+sin(a)*r],.028,[b*1.3,b,b*.6])}}
/* the saloon doors keep swinging for a few beats""")
open(p,'w').write(s);print('p164 ok',len(s))
