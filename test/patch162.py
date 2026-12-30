# v1.15 (Noah, 29 Dec, "GRAVEYARD SCENE WITH OSCAR: changes"): you creep up on the rougarou from stone to stone while he counts,
# a dotted ring picks out his hand (white) or his throat (red, only when he looks up), the hand bleeds black on the ground,
# Oscar scrapes it into an empty tonic bottle, and in the "I quit" ending he opens a small cut and tips the bottle in.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)

# 1. one small old stone in the path between the rows, so there is something to get behind on the way in
rep("const yard=(G,sign,col,fence)=>{","const YM=[19.9,17.5];\nconst yard=(G,sign,col,fence)=>{")
rep("/* one that's already been dug */\nW.quad([21.35,.035,15.35]",
"/* a small old one in the path between the rows. Something to get behind */\nat(mul(T(YM[0],0,YM[1]),RY(-PI/2+.07),RX(-.09),RZ(.05)),()=>stone(W,.6,[.4,.38,.36]));weeds(w,YM[0]+.3,YM[1]+.42,4,7);weeds(w,YM[0]-.25,YM[1]-.45,3,11);col(YM[0]-.12,YM[0]+.12,YM[1]-.32,YM[1]+.32);\n/* one that's already been dug */\nW.quad([21.35,.035,15.35]")

# 2. what counts as hidden, where the razor can go, and the little sign that says which you are
rep("function yardDraw(){", r"""/* ============ creeping up on him. A stone between you and him is the only thing that counts ============ */
const YEYE=[17.5,17.5],YR=1.5,YD={k:0,kt:0,c:0,s:-1},YSTN=[...GR.filter(g=>g[6]!=='dog').map(g=>[g[0]-.14,g[0]+.14,g[1]-.34,g[1]+.34]),[YM[0]-.14,YM[0]+.14,YM[1]-.34,YM[1]+.34],[22.05,22.55,18.45,18.95]];
const ySeg=(ax,az,bx,bz,r)=>{let t0=0,t1=1;for(const[q,d,lo,hi]of[[ax,bx-ax,r[0],r[1]],[az,bz-az,r[2],r[3]]]){if(abs(d)<1e-6){if(q<lo||q>hi)return 0;continue}let a=(lo-q)/d,b=(hi-q)/d;if(a>b){const c=a;a=b;b=c}t0=max(t0,a);t1=min(t1,b);if(t0>t1)return 0}return 1},
yHid=(x=pl.x,z=pl.z)=>YSTN.some(r=>ySeg(YEYE[0],YEYE[1],x,z,r)),
yPts=()=>ROU&&WB&&WB.hand&&WB.wh?{hand:WB.hand,throat:xf(WB.wh,[0,-.21,.03])}:null;
/* whichever one you're looking at. His throat is only there when his head is up */
function yLock(){const P=yPts();if(!P)return 0;const f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],ang=q=>{const d=[q[0]-cam.x,q[1]-cam.y,q[2]-cam.z],l=hypot(d[0],d[1],d[2])||1;return acos(clamp((d[0]*f[0]+d[1]*f[1]+d[2]*f[2])/l,-1,1))},
aH=hypot(P.hand[0]-pl.x,P.hand[2]-pl.z)<YR?ang(P.hand):9,aT=S.yl&&S.ya>.6&&hypot(P.throat[0]-pl.x,P.throat[2]-pl.z)<YR+.2?ang(P.throat):9;return min(aH,aT)>.95?0:aH<=aT?1:2}
const YST=document.createElement('div');YST.id='yst';YST.hidden=true;$('#g').appendChild(YST);{const st=document.createElement('style');st.textContent='#yst{position:absolute;left:50%;top:14px;transform:translateX(-50%);font-size:19px;letter-spacing:.05em;padding:3px 12px 5px;background:#0b0506b8;text-shadow:0 2px 0 #000;pointer-events:none;white-space:nowrap;z-index:2}#yst.open{color:#ff9a7c}@media (max-width:600px){#yst{top:64px}}';document.head.appendChild(st)}
function yHud(){const k=mode==='play'&&S.yg&&scn==='town'?(yHid()?1:2):0;if(k===YD.s)return;YD.s=k;YST.hidden=!k;YST.textContent=k===1?'Out of sight':'In the open';YST.className=k===2?'open':''}
function yardDraw(){""")

# 3. blood: black from his hand and it only drips; a pool where it lands; the bottle while Oscar fills it; the bottle he drops at the gate
rep("if(S.bl>0&&S.bl<1)for(const[a,b,c,q]of BLD){const t=S.bl*.9;draw(MS.cube,'white',mul(T((S.blp?S.blp[0]:17.75)+a*t*(S.blp?-.5:1),(S.blp?S.blp[1]:.75)+b*t*(S.blp?.45:1)-4.9*t*t,(S.blp?S.blp[2]:17.5)+c*t),RY(a*9+t*8),RX(t*9),Sc(q)),[.42,.01,.01],.15)}",
"if(S.bl>0&&S.bl<1){const B0=S.blp||[17.75,.75,17.5],w=!S.blp||S.blw,n=S.bln||BLD.length;for(let i=0;i<n;i++){const[a,b,c,q]=BLD[i],t=S.bl*.9;if(S.blk){const g=min(1,t*3),y=max(.02,B0[1]+b*.25*t-4.9*t*t),ld=y<.021;draw(MS.cube,'white',mul(T(B0[0]+(a-.85)*.16*g,y,B0[2]+c*.14*g),RY(a*9),RX(ld?0:t*9),Sc(q*1.5,ld?.004:q*1.5,q*1.5)),[.02,.012,.025],.1)}else draw(MS.cube,'white',mul(T(B0[0]+a*t*(w?1:-.5),B0[1]+b*t*(w?1:.45)-4.9*t*t,B0[2]+c*t),RY(a*9+t*8),RX(t*9),Sc(q)),[.42,.01,.01],.15)}}\n"
"if(S.ypl){const[x,z,k]=S.ypl,e=ease(clamp(k));if(e>.01){draw(MS.ball,'white',mul(T(x,.016,z),Sc(.19*e,.011,.14*e)),[.022,.014,.028],.14);for(const[a,b,r]of[[.2,.05,.05],[-.13,.13,.035],[.07,-.16,.04]])draw(MS.ball,'white',mul(T(x+a*e,.016,z+b*e),Sc(r*e,.009,r*e)),[.022,.014,.028],.14)}}\n"
"if(S.ybt){const[x,y,z,f]=S.ybt;draw(BOTM,'white',mul(T(x,y,z),RY(.6),Sc(.78)),[lerp(.5,.2,f),lerp(.95,.36,f),lerp(.62,.27,f)],.25)}if(S.ybg)draw(BOTM,'white',mul(T(S.ybg[0],S.ybg[1],S.ybg[2]),RY(S.ybg[3]),RZ(PI/2),Sc(.78)),[.3,.5,.36],.2);")

rep("const crouch=t=>Object.assign(ROU,{y:lerp(0,-.3,t),","const crouch=t=>Object.assign(ROU,{cr:t,y:lerp(0,-.3,t),")

# 4. what Oscar says the cure is (Noah's draft line), and the hint when the creeping starts
rep(r"await say(osc.name,'I locked the door. I tied my own hands. I still end up out here.');await say(osc.name,'Maw-maw said all it takes is one drop of blood. I held that razor all morning, old man. I couldn\'t do it.');await say(osc.name,'And I can\'t ask nobody to. If anybody says it was me before a year and a day, it gets in them too.');",
r"await say(osc.name,'I can\'t believe you\'re gone\u2026');await say(osc.name,'I couldn\'t keep you safe\u2026 from myself\u2026');await say(osc.name,'My maw-maw said you got to make the beast bleed. Just a little. And the beast runs out with it.');await say(osc.name,'If only I could tell someone\u2026 then they could get the blood I need.');")
rep(r"await say(osc.name,'Oh. Oh, no.');",r"await say(osc.name,'Ghhh, ahuhh, ahhhhh');")
# the button scene (his edits in the list)
rep(r"I\'m going to go sit with Beau tonight.');await say(osc.name,'That\'s my dog. I buried him out in the graveyard.');",r"I\'m going to go sit with my dog Beau tonight.');await say(osc.name,'He\'s buried out in the graveyard.');")
# the gate, in the "I quit" ending (his edits in the list)
rep(r"await O('I\'m not Oscar.');",r"await O('I\'m Oscar Laboux.');")
rep(r"await O('It was nice and quiet in there.');",r"await O('I appreciated the quiet.');")
rep(r"yardGo();cap('He has to count them all. I can move while he\'s counting. Not when he looks up.',0,6)}",
r"yardGo();cap('He has to count them all. I can move while he\'s counting. When he looks up, I need a stone between us.',0,7)}")
rep("const yardGo=()=>{Object.assign(S,{yg:1,yn:0,yt:.7,yl:0,yw:0});cut(0);S.quiet=1};","const yardGo=()=>{Object.assign(S,{yg:1,yn:0,yt:.7,yl:0,yw:0,ya:0,ypl:null,ybt:null});YD.k=0;YD.c=0;cut(0);S.quiet=1};")
rep(r"yardGo();fade(0,1);cap('I can move while he\'s counting. Not when he looks up.',0,6)}",r"yardGo();fade(0,1);cap('I can move while he\'s counting. When he looks up, I need a stone between us.',0,6)}")

# 5. the counting. He can't come for you while he counts. When he looks up it only matters whether he can see you
a=s.index("function yardTick(dt){");b=s.index("async function heard(){")
s=s[:a]+r"""function yardTick(dt){const q=ROU;if(!q)return;S.yt-=dt;const hid=yHid(),P=yPts(),h=P?P.hand:[17.62,.13,17.72],close=hypot(h[0]-pl.x,h[2]-pl.z)<YR+.15;
if(close&&!YD.c){YD.c=1;cap('You just need a drop of blood.',0,4)}
if(!S.yl){q.R[0]=1.25+.16*max(0,sin(S.yt/.4*PI));q.hr=.05*sin(tm*1.3);q.hy=lerp(q.hy,.12*sin(tm*.8),.1);if(S.yt<=0){if(S.yn<12){S.yn++;S.yt=.4;tink()}else{S.yl=1;S.yn=0;S.yt=R(2.1,3);S.yw=0;A.t(64,.9,.32,'sawtooth',46);A.n(.7,.2,320,140);rumble(250,.5,.2);S.ya=0}}}
else{S.ya=min(1,S.ya+dt*3.2);crouch(1-.62*S.ya);q.hy=lerp(q.hy,-.1+.25*sin(tm*1.9),.12);q.jaw=.25*S.ya;
/* out in the open he has you. Right under his nose it takes him a moment longer: he looks out across the yard first */
if(S.ya>=1&&!hid)S.yw+=dt;else S.yw=max(0,S.yw-dt*.5);if(S.yw>(close?.85:.3)){heard();return}
if(S.yt<=0){S.yl=0;S.yt=.5;tween(.5,t=>{if(ROU&&S.yg)crouch(lerp(.38,1,t))});q.jaw=0}}}
const yEnd=()=>{S.yg=0;YD.k=0;for(const k of['yn','yt','yl','yw','ya','px','pz'])delete S[k];yHud()};
"""+s[b:]

# 6. he comes at you wherever you are, not just down the middle
rep("async function heard(){const me=run;S.yg=0;cut(1);const q=ROU,x0=q.x,c={...cam};A.s('growl',1.5);A.wail();shake=calm?0:.03;await tween(.55,t=>{crouch(max(0,.4-t));q.x=lerp(x0,pl.x-1.05,t*t);q.jaw=.4+.9*t;",
"async function heard(){const me=run;yEnd();cut(1);const q=ROU,x0=q.x,z0=q.z,y0=q.yaw,c={...cam},gx=cam.x-x0,gz=cam.z-z0,gd=hypot(gx,gz)||1,tx=cam.x-gx/gd*1.05,tz=cam.z-gz/gd*1.05,ty=atan2(gx,gz);A.s('growl',1.5);A.wail();shake=calm?0:.03;await tween(.55,t=>{crouch(max(0,.4-t));q.x=lerp(x0,tx,t*t);q.z=lerp(z0,tz,t*t);q.yaw=y0+angd(y0,ty)*min(1,t*2.5);q.jaw=.4+.9*t;")
rep("yard:['Taken','He heard you move.']","yard:['Taken','He saw you.']")

# 7. the razor goes where the ring is. No menu
a=s.index("async function cutHim(){");b=s.index("const OSC0={mc:null")
s=s[:a]+r"""async function yCut(k){const up=S.yl&&S.ya>.5;yEnd();cut(1);S.quiet=1;const q=ROU,P=yPts(),tg=P?[...(k?P.throat:P.hand)]:k?[17.45,up?1.35:.8,17.5]:[17.62,up?.57:.13,17.72];if(!up)q.jaw=0;
{const C={x:18.72,y:1.2,z:17.62};await camTo(.3,{...C,...aim(C,k?q.head||[17.6,.9,17.5]:[tg[0],tg[1]+.14,tg[2]]),fov:52})}A.hit('slit',1.1);
S.blp=tg;S.blk=k?0:1;S.blw=k?1:0;S.bln=0;tween(.8,t=>S.bl=max(.01,t),t=>t).then(()=>{S.bl=0;S.blk=0;S.blw=0;S.blp=null});
if(k===0){/* it lands under his hand, black, and stays there */S.ypl=[tg[0]+.03,tg[2],0];tween(.9,t=>{if(S.ypl)S.ypl[2]=t});tween(.3,t=>{q.hr=.16*sin(t*PI)});await wait(1);freed()}else killed()}
"""+s[b:]

rep("const outOfYard=async()=>{ROU=null;osc.hide=1;S.yo=0;S.pny=0;","const outOfYard=async()=>{ROU=null;osc.hide=1;S.yo=0;S.pny=0;S.ypl=null;S.ybt=null;")
rep("async function freed(){const q=ROU;A.wail();rumble(900,1,.6);await tween(1.5,t=>{crouch(1-t*1.15);","async function freed(){const q=ROU,c0=q.cr??1;A.wail();rumble(900,1,.6);await tween(1.5,t=>{crouch(lerp(c0,-.15,t));")
rep("{const L0=q.lean??.6;await tween(1.2,t=>{const u=ease(clamp(t*2.2));crouch(lerp(.6,.12,u));","{const L0=q.lean??.6,K0=min(.6,q.cr??.6);await tween(1.2,t=>{const u=ease(clamp(t*2.2));crouch(lerp(K0,.12,u));")

# 8. Oscar gets down and scrapes it into an empty tonic bottle
rep(r"await say(osc.name,'Don\'t look at me.');",r"await say(osc.name,'It\'s finally over\u2026');")
rep(r"await say(osc.name,'Seven years I never kept Lent. My maw-maw told me what would happen, and I laughed at her.');await say(osc.name,'Then something bit me, out by the tracks. A hundred and one nights. I kept count on the wall.');",
r"await say(osc.name,'Seven years skipping Lent. Should have listened to my maw-maw.');await say(osc.name,'Then something bit me out by the tracks\u2026');")
rep(r"await say(osc.name,'It\'s quiet. It hasn\'t been quiet in there since the summer.');await say(osc.name,'Maw-maw said there\'s one way it gets back in. If I ever open up my own hand.');await say(osc.name,'After that it doesn\'t leave.');",
r"await say(osc.name,'It\'s quiet. It\'s finally quiet.');await yScrape();")
rep("async function freed(){", r"""/* what ran out of him is still lying there, and the ground wants it */
async function yScrape(){if(!S.ypl)return;const me=run,o=osc,P=[S.ypl[0],S.ypl[1]],B=[P[0]-.04,.1,P[1]-.2],c0={...cam},AR=(pt,cu=.45)=>[...rch(o,pt,-1,.3),0,-.15,cu,0],AL=(pt,cu=.7)=>[...rch(o,pt,1,.3),0,0,cu,0],a0=arm8(o.aR||[.2,.3,.1]).slice(),b0=arm8(o.aL||[.2,.3,.1]).slice(),mix=(a,b,t)=>a.map((v,i)=>lerp(v,b[i]??0,t));
Object.assign(cam,{x:18.38,y:.6,z:18.42,fov:48,sy:-.08});Object.assign(cam,aim(cam,[17.42,.3,17.62]));
await tween(1.1,t=>{o.lean=lerp(.2,.92,t);o.hp=lerp(0,.4,t);o.aL=mix(b0,AL([B[0],.17,B[2]]),t);o.aR=mix(a0,AR([P[0]+.08,.07,P[1]]),t)});
S.ybt=[B[0],B[1],B[2],0];A.n(.04,.22,2600,1200,'highpass');
let on=1,ph=0;const work=(async()=>{while(on&&S.ypl&&run===me)await tween(.25,()=>{if(!on||!S.ypl)return;const p0=ph;ph+=dtNow*6.5;const u=.5-.5*cos(ph);o.aR=AR([P[0]+.1-.13*u,.06+.025*sin(ph),P[1]-.15*u],.5);o.aL=AL([B[0],.17,B[2]]);if(floor(ph/6.283)!==floor(p0/6.283))A.n(.2,.2,1500,500,'bandpass');S.ypl[2]=max(.5,S.ypl[2]-dtNow*.1);S.ybt[3]=min(.5,S.ybt[3]+dtNow*.1)},t=>t)})();
await say(o.name,'Quick, before the blood soaks up.');
{const k1=S.ypl[2],f1=S.ybt[3];await tween(1.7,t=>{S.ypl[2]=k1*(1-t);S.ybt[3]=lerp(f1,1,t)},t=>t)}
on=0;await work;S.ypl=null;await say('','He scrapes it up, dirt and all, into an empty tonic bottle.');
/* the cork, and then it goes in his coat */A.t(210,.07,.22,'sine',120);await wait(.3);
{const a1=arm8(o.aR).slice(),b1=arm8(o.aL).slice();await tween(1.0,t=>{o.lean=lerp(.92,.2,t);o.hp=lerp(.4,0,t);const g=o.handL;S.ybt=[lerp(B[0],g?g[0]:B[0],t),lerp(B[1],(g?g[1]:.5)+.02,t),lerp(B[2],g?g[2]:B[2],t),1];o.aL=mix(b1,PO.chest,t);o.aR=mix(a1,a0,t)})}
S.ybt=null;S.bb=1;o.aR=a0;o.aL=b0;Object.assign(cam,c0);Object.assign(cam,aim(cam,headPos(o)))}
async function freed(){""")

# 9. which one the ring is on, and the button
rep("if(S.yg){if(ROU&&pl.x<19.05)near={l:()=>'Use the razor',f:cutHim};const a=$('#act');",
"if(S.yg){const k=yLock();if(k!==YD.k){YD.k=k;YD.kt=tm}if(k)near={l:()=>k===1?'Cut his hand':'Cut his throat',f:()=>yCut(k-1)};const a=$('#act');")
rep("function runHud(){","function runHud(){yHud();")

# 10. room to move: the whole east end of the yard, slow, and not through him
rep("wd>.02?3.1-1.7*min(1,wd/.6):S.yg?.52:","wd>.02?3.1-1.7*min(1,wd/.6):S.yg?.55:")
rep("if(S.yg){pl.x=clamp(pl.x,18.45,22.1);pl.z=clamp(pl.z,17.25,17.75)}",
"if(S.yg){pl.x=clamp(pl.x,17.95,22.6);pl.z=clamp(pl.z,15.35,19);const dx=pl.x-17.05,dz=pl.z-17.5,d=hypot(dx,dz)||1;if(d<1.3){pl.x=17.05+dx/d*1.3;pl.z=17.5+dz/d*1.3}}")

# 11. the dotted ring. White on his hand, red on his throat
rep("function amb2Glow(B,gk){", r"""function amb2Glow(B,gk){
if(scn==='town'&&S.yg&&YD.k&&mode==='play'){const P=yPts();if(P){const c=YD.k===1?P.hand:P.throat,K=YD.k===1?[1,1,.95]:[1.25,.1,.06],D=hypot(c[0]-cam.x,c[1]-cam.y,c[2]-cam.z),r=[-cos(cam.yaw),0,sin(cam.yaw)],f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],u=cross(r,f),e=ease(clamp((tm-YD.kt)*4)),R0=D*(.075+.09*(1-e));gl.disable(gl.DEPTH_TEST);for(let i=0;i<14;i++){const a=i/14*2*PI+tm*1.1,x=cos(a)*R0,y=sin(a)*R0;B([c[0]+r[0]*x+u[0]*y,c[1]+r[1]*x+u[1]*y,c[2]+r[2]*x+u[2]*y],D*.042,K)}gl.enable(gl.DEPTH_TEST)}}""")

# 12. the tonic bottle in Oscar's hand at the gate, and what comes out of it
rep("function amb2Draw(li){", r"""function amb2Draw(li){
{const o=osc;if(o.btl&&o.grip&&!o.hide){const g=o.grip,M=mul(T(g[0],g[1]+.02,g[2]),RY(o.yaw),RZ(-2.2*(o.bt||0)),Sc(.78));draw(BOTM,'white',M,[.2,.36,.27],.3);if(o.pour){const m=xf(M,[0,.16,0]),h=o.handL||[m[0],m[1]-.2,m[2]];for(let i=0;i<9;i++){const u=(i/9+tm*2.4)%1;draw(MS.cube,'white',mul(T(lerp(m[0],h[0],u)+.006*sin(i*7),lerp(m[1],h[1],u*u),lerp(m[2],h[2],u)+.006*cos(i*5)),RY(i),Sc(.012,.026,.012)),[.02,.012,.025],.1)}}}}""")

# 13. the "I quit" ending: a small cut, and then the bottle
rep(r"await wait(.4);await O('I\'m the rougarou.');await wait(.4);A.n(.14,1,7200,2200,'highpass');A.n(.2,.4,900,300);await tween(.16,t=>{osc.aR=OZR.map((v,i)=>i===2?v+.42*t:i===0?v+.06*t:v)});S.blp=osc.handL?[...osc.handL]:[12.0,1.2,14.6];void tween(.8,t=>S.bl=max(.01,t),t=>t).then(()=>S.bl=0);await wait(.9);S.rzr=0;osc.hold=null;S.rzg=[11.85,.03,15.05];A.s('glass',.3,.7);",
r"""await wait(.4);
/* a small cut, and then what he scraped up in the graveyard goes back in */
A.n(.1,.7,7200,2200,'highpass');await tween(.2,t=>{osc.aR=OZR.map((v,i)=>i===2?v+.2*t:i===0?v+.03*t:v)});S.blp=osc.handL?[...osc.handL]:[12.0,1.2,14.6];S.blk=0;S.blw=0;S.bln=5;void tween(.8,t=>S.bl=max(.01,t),t=>t).then(()=>{S.bl=0;S.bln=0});await wait(.8);
S.rzr=0;osc.hold=null;S.rzg=[11.85,.03,15.05];A.n(.05,.35,3400,1700,'highpass');
{const r1=arm8(osc.aR).slice(),ovr=()=>{const h=osc.handL||[12.0,1.2,14.6];return[...rch(osc,[h[0]+.02,h[1]+.13,h[2]-.03],-1,.18),0,-.2,.85,0]};
await tween(.55,t=>{osc.aR=r1.map((v,i)=>lerp(v,PO.chest[i],t))});osc.btl=1;osc.bt=0;A.n(.04,.2,2400,1100,'highpass');await wait(.25);
await tween(.8,t=>{const b=ovr();osc.aR=PO.chest.map((v,i)=>lerp(v,b[i],t))});await wait(.4);await O('Let\'s get loud.');await wait(.35);
/* he tips it in */
A.t(120,1.2,.12,'sawtooth',70);await tween(.7,t=>{osc.aR=ovr();osc.bt=t});osc.pour=1;await tween(1.3,()=>{osc.aR=ovr()});osc.pour=0;await wait(.25);osc.btl=0;osc.bt=0;S.ybg=[12.05,.045,15.1,2.2];A.s('glass',.3,.7)}""")

# 14. his rule: something important gets an achievement
rep(r"['ros2',0,'Put Down','Cut the rougarou\'s throat.',()=>S.ros===2],",r"['ros2',0,'Put Down','Cut the rougarou\'s throat.',()=>S.ros===2],"+"\n"+r"['bb',0,'Hair Tonic','Saw where Oscar put what ran out of him.',()=>S.bb],")
open(p,'w').write(s);print('p162 ok',len(s))
