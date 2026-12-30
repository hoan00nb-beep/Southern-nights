import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
r("cel:0,c1:0,wall:0,dq:{},dl:1","fin:0,dg:0,pile:0,dt0:-9,sh:0,cel:0,c1:0,wall:0,dq:{},dl:1")
r("od:S.od,doc:S.doc,","od:S.od,fin:S.fin,doc:S.doc,")
r("hunt:['To be continued','You led the judge his monster.']","end:['The end','He thanked you for your service.']")
r("e=f==='hunt';","e=f==='end';")
r("S.ch2?'Back to the hotel job':e?'Ride in again':'Start over'","e?'Play the last night again':S.ch2?'Back to the hotel job':'Start over'")
# after Nobody, the night keeps going
r("n.h=1.1;n.tip=0;await wait(1.6);over('hunt')}","n.h=1.1;n.tip=0;n.y=0;await wait(1.6);Object.assign(j,{hide:1,still:0,gape:0,mo:0,smile:.1,hs:1.14,lean:0,y:0});Object.assign(pl,{x:0,z:9,yaw:PI,pitch:0});Object.assign(cam,{x:0,z:9,y:1.62,yaw:PI,pitch:0,fov:62,sx:0,sy:0,roll:0});S.quiet=0;await fade(0,1.6);cut(0)}")
r("if(S.chase){chase(dt);return}if(S.ch2){","if(S.chase){chase(dt);return}if(S.ch2){if(!S.fin&&S.od&&S.conf&&S.cutr){lastNight();return}")
r("const wl=S.winL??1" if "const wl=S.winL??1" in s else "wl=S.winL??1,li=[]","wl=S.fin?.05*(S.wo??1):S.winL??1,hw=S.fin?1:wl,li=[]")
r("(S.ch2?1.8:.85)*wl,(S.ch2?1.35:.66)*wl,(S.ch2?.65:.32)*wl","(S.ch2?1.8:.85)*hw,(S.ch2?1.35:.66)*hw,(S.ch2?.65:.32)*hw")
r("wi.box(X,3.85,.07,.9,1.28,.04,[1,1,1],0)}","(o.hot?G('winH'):wi).box(X,3.85,.07,.9,1.28,.04,[1,1,1],0)}")
r("up:[-3.2,0,3.2],posts:6","up:[-3.2,0,3.2],hot:1,posts:6")
r("t==='winD'?draw","t==='winH'?draw(m,'win',ID,[hw,hw,hw],.92):t==='winD'?draw")
r("if(!S.hotel&&S.winL>.5)","if((!S.hotel||S.fin)&&S.winL>.5)")
# music
r("cab:'under',out:'woods'}[scn]","cab:'under',pit:'under',out:'woods'}[S.fin&&scn==='sal'?'cel':scn]")
r("if(S.quiet)v=n=0;","if(S.fin){n=0;v*=.55}if(S.quiet)v=n=0;")
r("if(scn!=='sal'||S.quiet||!A.c","if(scn!=='sal'||S.fin||S.quiet||!A.c")
# empty town
r("save();hud();await fade(0,.6);cut(0);if(t)cap(t,0,4)}","if(S.fin){for(const k in PE)PE[k].hide=1;osc.hide=rec.hide=kell.hide=1;t=GONE[to]||''}save();hud();await fade(0,.6);cut(0);if(t)cap(t,0,4)}")
r("for(const u of USE[scn]){if(u.on&&!u.on())continue;","for(const u of USE[scn]){if(u.on&&!u.on())continue;if(S.fin&&scn!=='room'&&/^(Talk|Play|Sit|Wake|Get)/.test(u.l()))continue;")
r("const out=S.debt&&!S.conf?","if(S.fin)return scn==='room'?'':scn==='hall'?'Time to check out.':scn==='lob'?'It\\'s always upstairs.':'He said he\\'d send for me.';\nconst out=S.debt&&!S.conf?")
r(":'Nobody\\'s asking for me right now. That feels worse.',up=",":!S.debt?'That little man in the saloon keeps mumbling in his sleep.':'Nobody\\'s asking for me right now. That feels worse.',up=")
r("if(S.od){const i=await say(rider.name,'I\\'ll send for you.'","if(S.fin){ending(named,nm);return}\nif(S.od){const i=await say(rider.name,'I\\'ll send for you.'")
r("l:()=>S.hc?'Tell him':'Talk to him',on:()=>S.met,f:report","l:()=>S.hc&&!S.fin?'Tell him':'Talk to him',on:()=>S.met,f:report")
# Oscar gets a grave of his own. The empty one was never his
r("GO=[22.75,14.95,.9,.02,","GO=[22.55,16.6,.9,.02,")
r("mul(T(21.95,.0,14.95),Sc(.74,.2,.46))","mul(T(21.6,.0,16.6),Sc(.78,.17,.42))")
r("{x:22.75,z:14.95,y:.5,r:2,l:()=>'Read the stone'","{x:22.55,z:16.6,y:.5,r:1.9,l:()=>'Read the stone'")
r("on:()=>yardOpen()&&S.ros!==2,","on:yardOpen,")
r("await say('','There was already a hole dug.');","await say('','There\\'s a hole already dug. Something about it stops you. You dig another one.');")
r("Object.assign(cam,{x:20.75,y:1.5,z:15.1,fov:48,sy:-.16});Object.assign(cam,aim(cam,[22.7,.4,14.95]));","Object.assign(cam,{x:20.3,y:1.5,z:15.9,fov:48,sy:-.16});Object.assign(cam,aim(cam,[22.4,.4,16.6]));")
r("You didn\\'t put that there. Somebody had the stone ready.'","You didn\\'t put that there.'")
# drawing
r("function yardDraw(){","function yardDraw(){if(S.dg)dragDraw();")
r("else if(scn==='out'){gl.uniform3f(U.a1,.36,","else if(scn==='pit'){gl.uniform3f(U.a1,.3,.2,.2);gl.uniform3f(U.a2,.16,.1,.1);gl.uniform3fv(U.md,norm([.3,.9,-.3]));gl.uniform3f(U.mc,.3,.2,.17);gl.uniform3f(U.fc,.2,.1,.09);gl.uniform1f(U.fd,.02);li.push([.75,2.25,.55,5,1.9*fl,1.4*fl,.75*fl],[-.4,1.5,.3,2.4,.4,.28,.2])}\nelse if(scn==='out'){gl.uniform3f(U.a1,.36,")
r("else if(scn==='out'){gl.uniform1f(U.sky,0);","else if(scn==='pit'){gl.uniform1f(U.sky,1);gl.depthMask(false);draw(skyM,'sky',T(cam.x,0,cam.z));gl.depthMask(true);gl.uniform1f(U.sky,0);for(const[t,m]of SC.pit.g)draw(m,t);person(rider);pitDraw()}\nelse if(scn==='out'){gl.uniform1f(U.sky,0);")
r("const oscT=mk(","/* six feet down, looking up */\nSC.pit=scene((G,sign,col)=>{const d=G('dirt'),k=[.5,.34,.28],X=.62,Z=1.25,h=1.75;d.quad([-X,0,Z],[X,0,Z],[X,0,-Z],[-X,0,-Z],k,1,2);for(const[a,b,c,e]of[[-X,-Z,X,-Z],[X,-Z,X,Z],[X,Z,-X,Z],[-X,Z,-X,-Z]])d.quad([a,0,b],[c,0,e],[c,h,e],[a,h,b],k,hypot(c-a,e-b)*.8,1.3);\nfor(const[a,b,c,e]of[[-9,-9,9,-Z],[-9,Z,9,9],[-9,-Z,-X,Z],[X,-Z,9,Z]])d.quad([a,h,e],[c,h,e],[c,h,b],[a,h,b],[.6,.42,.36],(c-a)/3,(e-b)/3);const w=G('wood');weeds(w,-.8,.9,7,3);weeds(w,.9,-.5,6,8);for(let i=0;i<5;i++)at(mul(T(-.6+i*.29,h-.12-(i%3)*.2,Z-.02),RX(-1.9+(i%2)*.5),RZ(i-2)),()=>w.lathe([[.016,0],[.003,.24]],3,[.3,.2,.15]))});\nconst oscT=mk(")
r("/* your own hands, for a minute */",r"""/* ============ the last night. Everybody you named is gone, and it's just you and him ============ */
const GONE={sal:'The drinks are still cold. There\'s nobody here.',bsh:'The chair\'s still turning.',doc:'The lamp\'s still warm.',lob:'Nobody at the desk. The ledger\'s open.'};
async function lastNight(){cut(1);S.quiet=1;S.fin=1;S.wo=20;save();await wait(.8);for(const v of[14,9,3,1]){S.wo=v;A.n(.09,.3,1400,300);await wait(v===3?.9:.42)}A.t(58,2.4,.2,'sine',44);await wait(.8);await camTo(1.5,{...aim(cam,[13.4,4.6,-3]),fov:36});await wait(1.3);await back(.7);S.quiet=0;cut(0);cap('Every light in town went out but one.',0,5)}
const SHV=mk(g=>{g.lathe([[.016,0],[.018,1.15]],5,[.42,.28,.18]);g.box(0,1.12,0,.15,.04,.035,[.36,.24,.16]);g.box(0,-.27,0,.2,.29,.022,[.36,.35,.36])});
const CLD=Array.from({length:30},()=>[R(-.32,.32),R(-.25,.25),R(-.42,.42),R(-.75,.6),R(0,.22),R(.035,.085),R(0,6)]),LID=Array.from({length:150},(_,i)=>{const a=i*2.39996,q=1-sqrt(i/150);return[a,q,R(.055,.1),R(0,6),R(.8,1.15)]});
const limbTo=(a,b,w,c)=>{const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=hypot(...d);draw(MS.limb,'cloth',mul(T(...a),RY(atan2(d[0],d[2])),RX(-PI/2-asin2(d[1]/l)),Sc(w,l,w)),c)};
const asin2=v=>atan2(v,sqrt(max(0,1-v*v)));
function dragDraw(){const h=rider.handL||[rider.x-.5,.7,rider.z],P=[.13,.1,.1],B=[.09,.06,.05],k=[cam.x+.55,.5,cam.z-.12],f=[h[0]-.12,h[1]-.02,h[2]];limbTo([cam.x+.1,.2,cam.z-.1],k,.16,P);limbTo(k,f,.125,P);draw(MS.cube,'white',mul(T(f[0]+.02,f[1]-.02,f[2]),RZ(.5),Sc(.12,.27,.1)),B);
const u=sin(tm*5)*.02;limbTo([cam.x+.1,.2,cam.z+.13],[cam.x+.72,.27+u,cam.z+.2],.16,P);limbTo([cam.x+.72,.27+u,cam.z+.2],[cam.x+1.18,.09,cam.z+.27],.125,P);draw(MS.cube,'white',mul(T(cam.x+1.22,.03,cam.z+.27),Sc(.1,.25,.1)),B)}
function pitDraw(){if(S.sh)draw(SHV,'white',mul(T(rider.x,rider.y,rider.z),RY(rider.yaw),T(0,lerp(.72,1.0,S.sw||0),lerp(.34,.5,S.sw||0)),RZ(.35-.2*(S.sw||0)),RX(lerp(-.35,-1.5,S.sw||0))));
const t=tm-S.dt0;if(t<.75)for(const[a,b,c,d,o,q,z]of CLD){const u=clamp((t-o)/.5);if(u<=0||u>=1)continue;draw(MS.cube,'dirt',mul(T(lerp(a*.6,a*1.2,u),lerp(3.0+b,.35,u*u),lerp(1.0,d,u)),RY(z+u*4),RX(z+u*5),Sc(q)),[.5,.33,.26])}
if(S.pile>0){const f=[sin(cam.yaw)*cos(cam.pitch),sin(cam.pitch),cos(cam.yaw)*cos(cam.pitch)],rt=[-cos(cam.yaw),0,sin(cam.yaw)],up=cross(rt,f);for(const[a,q,z,w,l]of LID){if(1-q>S.pile)continue;const x=cos(a)*q*.36,y=sin(a)*q*.5,P=[0,1,2].map(i=>[cam.x,cam.y,cam.z][i]+f[i]*.3+rt[i]*x+up[i]*y);draw(MS.cube,'dirt',mul(T(...P),RY(w),RX(w*1.7),T(0,-z/2,0),Sc(z,z*.8,z)),[.3*l,.19*l,.15*l],.25)}}}
async function ending(named,nm){const p=rider,q=(t,o)=>say(p.name,t,o);A.drone(.2,1);await q('That\'s everybody.');await q('I wanted to thank you for your service.');await q('You never once asked me what the names were for.');
const i=await q('There\'s only one left in the ledger.',['What happens now?',...nm]);if(i===1)return named();
S.quiet=1;const s0=p.smile;await tween(2.2,t=>{p.smile=lerp(s0,1.25,t);p.mo=.35*t;track(p,.2)()});await wait(.9);
/* he gets up. He keeps getting up */
A.s('settle',.9,.8);p.look=null;await tween(1.6,t=>{p.pose='stand';p.y=lerp(-.1,.04,t);p.lean=.12*t;track(p,.2)()});await wait(.5);const a=[p.x,p.z],d=hypot(cam.x-p.x,cam.z-p.z),k=max(0,1-.95/d);await walkP(p,[[lerp(a[0],cam.x,k),lerp(a[1],cam.z,k)]],1.1,track(p,.2));A.drone(.45,.6);
await tween(.75,t=>{p.aL=[lerp(.3,1.62,t),lerp(.6,.12,t),-.12,0,.2,0,0];p.lean=lerp(.12,.34,t);track(p,.2)();cam.fov=lerp(cam.fov,58,.1)});A.crack();$('#fade').style.opacity=1;A.n(.4,.9,300,60);A.drone(0,.1);await wait(2.2);
/* by the ankle, through the gate */
scn='town';S.dg=1;Object.assign(p,{J:null,hide:0,x:14.4,z:14.85,y:0,yaw:PI/2,pose:'stand',lean:.1,hp:0,hy:0,hr:0,mo:0,smile:1,walk:0,hold:'lantern',aR:[.45,.5,.15],aL:[-.62,.12,.1,0,0,0,1]});
const by=()=>{const h=headPos(p);Object.assign(cam,{x:p.x-2.05,z:p.z+.1+sin(tm*1.7)*.05,y:.46+sin(tm*3.1)*.025,roll:sin(tm*1.3)*.07,yaw:PI/2+sin(tm*.9)*.06,pitch:.24,fov:64,sx:0,sy:0})};by();let n=0;const scr=tween(6.4,()=>{by();if((n+=dtNow)>.62){n=0;A.n(.5,.3,520,150);A.step(.4)}},t=>t);fade(0,1.1);await walkP(p,[[16.5,15.2],[19.2,15.95],[20.55,15.35]],1.05);await scr;
p.aL=null;S.dg=0;Object.assign(cam,{x:19.6,z:16.0,y:.5,roll:0});await wait(.3);const y0=p.yaw,y1=atan2(cam.x-p.x,cam.z-p.z);await tween(1.5,t=>{p.yaw=y0+angd(y0,y1)*t;const h=aim(cam,headPos(p));cam.yaw+=angd(cam.yaw,h.yaw)*.15;cam.pitch+=(h.pitch-cam.pitch)*.15;cam.fov=lerp(64,50,t);p.lean=.1+.18*t});await wait(.5);await q('I had it dug the day you rode in.');
/* in you go */
p.aL=[1.5,.3,-.1,0,.2,0,0];await wait(.25);A.n(.3,.6,900,200);await tween(.42,t=>{cam.roll=1.5*t;cam.pitch=lerp(cam.pitch,1.2,t*.5);cam.x+=.05;dark=1-t});$('#fade').style.opacity=1;A.n(.35,1,190,50);A.t(48,.5,.5,'sine',34);rumble(300,1,.4);await wait(2);
scn='pit';dark=1;S.pile=0;S.sh=1;S.sw=0;Object.assign(p,{J:null,x:.05,y:1.75,z:1.62,yaw:PI,pose:'stand',lean:.2,hp:.35,hr:0,hy:0,smile:1.3,mo:.3,hold:null,aR:[.7,.7,-.1,0,0,0,1],aL:[1.05,.6,-.2,0,0,0,1],look:null,stare:1});Object.assign(cam,{x:0,y:.32,z:-.78,yaw:0,pitch:.95,roll:.05,fov:62,sx:0,sy:0});await fade(0,1.8);await wait(1.5);
for(let j=0;j<8;j++){A.n(.28,.45,2400,700,'bandpass');await tween(.7,t=>{S.sw=-.35*sin(t*PI);p.lean=.2+.12*sin(t*PI)});S.dt0=tm;await tween(.45,t=>{S.sw=t;p.lean=.2+.1*t});tween(.5,t=>S.sw=1-t);await wait(.12);const m=1-j/9;A.n(.4,.75,900*m+120,110);A.t(70,.18,.22,'sine',46);rumble(110,.7,.2);const a=S.pile,b=min(1,(j+1)/7.4);await tween(.22,t=>{S.pile=lerp(a,b,t);cam.pitch=.95+.02*sin(t*PI)});p.hr=.1*sin(j*2.1);p.smile=lerp(1.3,1.5,j/7);await wait(j<2?1:.62)}
await fade(1,.5);for(let j=0;j<3;j++){A.n(.4,.35-j*.09,170,60);await wait(1)}for(let j=0;j<4;j++){A.s('beat',1-j*.2,1-j*.06);await wait(.95+j*.3)}await wait(1.4);over('end')}
/* your own hands, for a minute */""")
r("if(s<0){p.hand=xf(H,[0,-.2,0]);","if(s>0)p.handL=xf(H,[0,-.09,0]);if(s<0){p.hand=xf(H,[0,-.2,0]);")
r("['Say his name','Upstairs with","['The last night','Everybody\\'s gone but you and the judge.',{...DONE,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1,debt:1,board:1,cab:1,conf:1}],\n['Say his name','Upstairs with")
r("deaths and to-be-continued endings","deaths and a buried ending")
open(p,'w').write(s);open('/tmp/a.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
print(len(re.search(r'claude:search" content="([^"]*)',s)[1]))
