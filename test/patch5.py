p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# ---- leftovers
r("g.gape*.05*(1-s)","g.gape*.05*(1-s)");r("(.004+mo*.014+g.gape*.17)","(.004+mo*.014+min(.115,g.gape*.17))")
r("xf(bodyM(p).hd,[-.006,-.05,.175])","xf(bodyM(p).hd,[-.03,-.215,.15])")
r("const toTitle=()=>{GL=null;","const toTitle=()=>{cap('');GL=null;ROU=null;")
r("#demo .st button{font-size:24px;padding:0}","#demo .st button{font-size:24px;padding:0;background:#24100f}")
# the player has no body anywhere, mirror included
r("person(osc);person(you);if(!rider.hide)","person(osc);if(!rider.hide)")
# ---- textures
r("tex('rug',64,64,","""for(const k of[0,1])tex('crk'+k,64,64,(x,w,h)=>{const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#26322f');g.addColorStop(.5,'#10181a');g.addColorStop(1,'#1f2a28');x.fillStyle=g;x.fillRect(0,0,w,h);for(let i=0;i<30;i++){x.fillStyle=`rgba(${random()<.5?'120,90,50':'0,0,0'},${R(.05,.3)})`;x.fillRect(R(0,60),R(0,60),R(2,12),R(1,8))}for(const[a,b,n]of k?[[24,22,11],[46,47,9]]:[[24,22,7]])for(let i=0;i<n;i++){let X=a,Y=b,d=i/n*2*PI+R(-.2,.2);x.strokeStyle=`rgba(200,214,205,${R(.45,.9)})`;x.lineWidth=1;x.beginPath();x.moveTo(X,Y);for(let j=0;j<4;j++){d+=R(-.4,.4);X+=cos(d)*R(5,14);Y+=sin(d)*R(5,14);x.lineTo(X,Y)}x.stroke()}},false);
tex('fur',64,64,(x,w,h)=>{fill(x,'#8d8378',w,h);for(let i=0;i<900;i++){x.strokeStyle=random()<.6?`rgba(10,6,6,${R(.2,.7)})`:`rgba(230,215,190,${R(.1,.4)})`;x.lineWidth=1;const X=R(0,64),Y=R(-6,60);x.beginPath();x.moveTo(X,Y);x.lineTo(X+R(-3,3),Y+R(5,13));x.stroke()}});
tex('rug',64,64,""")
# ---- upstairs hall, and your room
r("const FL=(x,z)=>","""SC.hall=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),d=[.24,.14,.1],pc=[.66,.42,.3];w.quad([-1.3,0,3],[1.3,0,3],[1.3,0,-7],[-1.3,0,-7],[.38,.25,.17],3,10);w.quad([-1.3,2.7,-7],[1.3,2.7,-7],[1.3,2.7,3],[-1.3,2.7,3],[.2,.14,.11],3,10);
roomWalls(G,[[-1.3,-7,1.3,-7],[1.3,-7,1.3,3],[1.3,3,-1.3,3],[-1.3,3,-1.3,-7]],2.7,pc);G('rug').quad([-.55,.012,2.6],[.55,.012,2.6],[.55,.012,-6.6],[-.55,.012,-6.6],[.7,.62,.62],1,7);
const door=(m,k)=>at(m,()=>{w.box(0,0,.02,1.15,2.3,.07,d);w.box(0,.03,.06,.92,2.17,.05,k,1.4);W.box(.34,1.05,.1,.06,.06,.06,[.85,.66,.3])});
door(mul(T(-1.3,0,-2),RY(PI/2)),[.44,.23,.14]);door(mul(T(1.3,0,-4.6),RY(-PI/2)),[.3,.17,.12]);door(mul(T(1.3,0,.4),RY(-PI/2)),[.3,.17,.12]);door(T(0,0,-7),[.34,.1,.09]);W.quad([-.46,.012,-6.9],[.46,.012,-6.9],[.46,.05,-6.9],[-.46,.05,-6.9],[3,1.6,.7]);
W.quad([-.6,0,2.98],[.6,0,2.98],[.6,2.2,2.98],[-.6,2.2,2.98],[.02,.012,.01]);for(const s of[-1,1])w.box(s*.66,0,2.96,.12,2.3,.08,d);w.box(0,2.2,2.96,1.44,.12,.08,d);
for(const z of[-5.4,-.8]){w.box(-1.26,1.62,z,.06,.24,.1,d);w.box(-1.2,1.6,z,.12,.03,.05,d)}for(const z of[-3.3,1.6])w.box(1.27,1.4,z,.04,.55,.42,[.42,.32,.22],1);
col(-3,-1.3,-9,5);col(1.3,3,-9,5);col(-3,3,-9,-7);col(-3,3,3,5)});
/* yours: a bed, a washroom with a dead mirror, and a curtain */
SC.my=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),d=[.24,.14,.1],pc=[.46,.44,.52],t=[.72,.8,.76];w.quad([-3,0,3],[3,0,3],[3,0,-3],[-3,0,-3],[.36,.25,.18],6,6);w.quad([-3,2.7,-3],[3,2.7,-3],[3,2.7,3],[-3,2.7,3],[.22,.17,.15],6,6);
roomWalls(G,[[-3,-3,3,-3],[-3,3,-3,-3],[3,-3,3,-1.95],[3,-.85,3,3],[3,-1.95,3,-.85,2.2],[3,3,2.05,3],[.95,3,-3,3],[2.05,3,.95,3,2.2]],2.7,pc);
/* washroom */
G('check').quad([3,0,0],[5.7,0,0],[5.7,0,-3],[3,0,-3],[.75,.78,.74],5,6);w.quad([3,2.7,-3],[5.7,2.7,-3],[5.7,2.7,0],[3,2.7,0],[.5,.52,.5],4,4);const tl=(x0,z0,x1,z1)=>{const l=hypot(x1-x0,z1-z0);G('tile').quad([x0,0,z0],[x1,0,z1],[x1,2.7,z1],[x0,2.7,z0],t,l,2.7)};tl(3,-3,5.7,-3);tl(5.7,-3,5.7,0);tl(5.7,0,3,0);
G('tile').quad([3.03,0,-3],[3.03,0,-1.95],[3.03,2.7,-1.95],[3.03,2.7,-3],t,1,2.7);G('tile').quad([3.03,0,-.85],[3.03,0,0],[3.03,2.7,0],[3.03,2.7,-.85],t,.85,2.7);
for(const z of[-2,-.8])w.box(3,0,z,.16,2.26,.1,d);w.box(3,2.2,-1.4,.16,.1,1.3,d);
at(T(3.72,0,-2.72),()=>{W.lathe([[.14,0],[.09,.1],[.08,.66],[.2,.72]],9,[.78,.8,.76]);W.lathe([[.2,.72],[.27,.86],[.24,.86],[.13,.77],[.001,.765]],11,[.86,.88,.83]);W.box(0,.86,-.2,.04,.12,.04,[.55,.5,.4]);W.box(.16,.87,.06,.02,.015,.16,[.6,.2,.16])});w.box(3.72,1.18,-2.98,.84,.98,.05,[.4,.28,.18]);
W.box(5.24,0,-1.5,.84,.58,2.7,[.8,.82,.78]);W.quad([4.9,.585,-.25],[5.6,.585,-.25],[5.6,.585,-2.75],[4.9,.585,-2.75],[.1,.11,.11]);w.box(4.72,2.16,-1.5,.035,.035,3,[.5,.5,.48]);
/* bed, window, dresser */
w.box(-2.15,.12,-1.75,1.45,.28,2.4,d,1);w.box(-2.15,0,-2.95,1.55,1.3,.09,[.32,.19,.13],1);w.box(-2.15,0,-.53,1.55,.7,.09,[.32,.19,.13],1);G('cloth').box(-2.15,.4,-1.75,1.38,.2,2.35,[.7,.66,.58],2);G('cloth').box(-2.15,.58,-1.4,1.44,.07,1.6,[.24,.3,.36],2);G('cloth').box(-2.15,.6,-2.6,.9,.16,.4,[.82,.79,.7],1);
w.box(.4,.95,-2.98,1.3,1.4,.07,d);G('dusk').quad([-.15,1.05,-2.93],[.95,1.05,-2.93],[.95,2.25,-2.93],[-.15,2.25,-2.93],[.8,.7,.8]);w.box(.4,1.05,-2.91,.05,1.2,.04,d);w.box(.4,1.62,-2.91,1.1,.05,.04,d);G('rug').quad([-1,.012,1.6],[1.6,.012,1.6],[1.6,.012,-.9],[-1,.012,-.9],[.6,.7,.9],1,1);
w.box(-2.7,0,1.5,.55,.95,1.2,[.32,.19,.13],1);w.box(-1.1,0,-2.7,.45,.6,.45,[.32,.19,.13],1);at(T(-1.1,.6,-2.7),()=>W.lathe([[.08,0],[.05,.04],[.03,.18],[.09,.2],[.06,.36]],8,[.7,.6,.35]));
for(const x of[.9,2.1])w.box(x,0,3,.1,2.26,.16,d);w.box(1.5,2.2,3,1.3,.1,.16,d);W.quad([2.3,0,3.5],[.7,0,3.5],[.7,2.6,3.5],[2.3,2.6,3.5],[.012,.008,.01]);
col(-4,-3,-4,4);col(-4,6.7,-4,-3);col(-4,.95,3,4);col(2.05,6,3,4);col(.95,2.05,3,4);col(2.92,3.08,-3,-1.95);col(2.92,3.08,-.85,3);col(5.7,7,-4,1);col(3,6,0,1);col(4.78,5.7,-3,0);col(3.44,4,-3,-2.45);col(-2.95,-1.4,-3,-.45);col(-3,-2.4,.9,2.1);col(-1.35,-.85,-3,-2.45)});
const curt=mk(g=>{const n=26;for(let i=0;i<n;i++){const a=i/n,b=(i+1)/n,x=t=>sin(t*n*.9)*.055;g.quad([x(a),.2,-a],[x(b),.2,-b],[x(b),2.12,-b],[x(a),2.12,-a],i%4===1?[.78,.76,.68]:[.9,.89,.82],.3,2)}}),
ydoor=mk(g=>{g.box(.53,.02,0,1.04,2.15,.06,[.44,.24,.15],1.4)}),knob=mk(g=>g.box(.93,1.03,-.05,.06,.06,.06,[.85,.66,.3])),glass=mk(g=>g.quad([-.36,0,0],[.36,0,0],[.36,.86,0],[-.36,.86,0])),
penny=mk(g=>g.lathe([[.001,.004],[.028,.005],[.03,0]],9));const PN=Array.from({length:13},(_,i)=>[-.93+(i%2)*.09+R(-.02,.02),-2.52+i*.085+R(-.015,.015),R(0,6)]);
/* ---- the rougarou: a man stretched into something else. Drawn from scratch ---- */
const FUR=[.23,.17,.15],SKN=[.2,.12,.11];
const RH=mk(g=>{at(Sc(.92,1,1),()=>{at(T(0,.02,-.02),()=>g.soft([[.001,.2],[.11,.17],[.165,.06],[.16,-.05],[.09,-.15],[.001,-.17]],12,ONE,2));at(mul(T(0,-.035,.06),RX(PI/2+.1)),()=>g.soft([[.135,0],[.112,.08],[.078,.19],[.064,.29],[.05,.335],[.001,.35]],11,ONE,2))});for(const q of[-1,1])at(mul(T(q*.1,.13,-.05),RZ(-q*.34),RX(-.25)),()=>g.lathe([[.05,0],[.043,.1],[.001,.27]],5,[.8,.7,.68]))}),
RN=mk(g=>g.box(0,-.055,.385,.062,.045,.045,[.05,.03,.035])),
RJ=mk(g=>at(RX(PI/2),()=>g.soft([[.1,0],[.082,.1],[.055,.22],[.035,.31],[.001,.33]],9,ONE,2))),
RT=mk(g=>{for(const q of[-1,1])for(let i=0;i<7;i++){const z=.13+i*.036,l=i===5?.085:.034+.012*(i%2);at(mul(T(q*(.083-i*.007),-.075,z),RX(PI)),()=>g.lathe([[.0115,0],[.007,l*.5],[.001,l]],4,[.92,.84,.62]))}for(const q of[-1,1])g.lathe([[.001,0]],3)}),
RB=mk(g=>{for(const q of[-1,1])for(let i=0;i<7;i++){const l=i===6?.07:.028+.01*(i%2);at(T(q*(.07-i*.007),.018,.06+i*.036),()=>g.lathe([[.01,0],[.006,l*.5],[.001,l]],4,[.9,.8,.58]))}}),
CLW=mk(g=>g.lathe([[.012,0],[.008,-.05],[.001,-.11]],5,[.16,.13,.12]));
let ROU=null;
function claw(H,sp=1,cu=.5){draw(MS.tube,'fur',mul(H,T(0,.02,0),Sc(.1,.13,.085)),FUR);for(let i=0;i<4;i++){const F1=mul(H,T(-.045+i*.03,-.1,.0),RZ((i-1.5)*.14*sp),RX(-cu*.5));draw(MS.tube,'white',mul(F1,Sc(.026,.105,.026)),SKN);const F2=mul(F1,T(0,-.1,0),RX(-cu));draw(MS.tube,'white',mul(F2,Sc(.022,.09,.022)),SKN);draw(CLW,'white',mul(F2,T(0,-.085,0),RX(-cu*.4)))}const F=mul(H,T(-.05,-.03,.02),RZ(-.75*sp),RX(-cu*.6));draw(MS.tube,'white',mul(F,Sc(.026,.1,.026)),SKN);draw(CLW,'white',mul(F,T(0,-.095,0)))}
function rougarou(q){const r=mul(T(q.x,q.y||0,q.z),RY(q.yaw)),t=mul(r,T(0,1.12,0),RX(q.lean||.35));draw(MS.chest,'fur',mul(t,Sc(1.35,1.45,1.15)),FUR);draw(MS.ball,'fur',mul(t,T(0,.66,-.12),Sc(.34,.24,.24)),FUR);
for(const s of[-1,1]){const A=mul(r,T(s*.14,1.12,0),RX(-.25));draw(MS.tube,'fur',mul(A,Sc(.2,.56,.2)),FUR);draw(MS.tube,'fur',mul(A,T(0,-.55,0),RX(.55),Sc(.13,.6,.13)),FUR);const[u,e,o]=s>0?q.L:q.R,B=mul(t,T(s*.31,.66,0),RZ(s*o),RX(-u)),E=mul(B,T(0,-.42,0),RX(-e));draw(MS.tube,'fur',mul(B,Sc(.17,.44,.17)),FUR);draw(MS.tube,'fur',mul(E,Sc(.12,.44,.12)),FUR);claw(mul(E,T(0,-.43,0)),1.2,q.cu??.35)}
const h=mul(t,T(0,.78,.13),RX(-(q.lean||.35)+(q.hp||0)),RY(q.hy||0),RZ(q.hr||0),Sc(1.3));draw(RH,'fur',h,FUR.map(v=>v*1.1));draw(RN,'white',h);draw(RT,'white',h,ONE,.12);const j=mul(h,T(0,-.085,.05),RX(.12+(q.jaw||0)*.85));draw(RJ,'fur',j,FUR);draw(RB,'white',j,ONE,.12);draw(MS.ball,'white',mul(h,T(0,-.09,.16),RX(.06+(q.jaw||0)*.45),Sc(.062,.012,.15)),[.42,.09,.08]);
for(const s of[-1,1]){const e=xf(h,[s*.072,.05,.128]);draw(MS.ball,'white',mul(T(...e),Sc(.028)),[.95,.72,.25],.9);const d=norm(sub([cam.x,cam.y,cam.z],e));draw(MS.ball,'white',mul(T(...e.map((v,i)=>v+d[i]*.021)),Sc(.0105)),[.02,.01,.01],1)}q.head=xf(h,[0,-.05,.2])}
/* the hand that comes around the door */
function doorHand(k){const H=mul(T(lerp(.72,1.07,k),1.5+.05*k,2.9),RY(PI),RZ(PI/2-.25),RX(-.15));draw(MS.tube,'fur',mul(H,T(0,.44,0),Sc(.12,.46,.12)),FUR);claw(H,1.5,.75*k)}
const FL=(x,z)=>""")
# ---- the receptionist
r("const osc=mkP({name:'Oscar Laboux'","const rec=mkP({name:'Receptionist',f:F('#d3ab90','#5b5148',{old:3,longh:1,gaunt:.75,rx:.104,frown:.6,lip:'#6d2a22',nose:.9}),coat:[.2,.24,.25],pants:[.14,.16,.17],shirt:[.72,.7,.62],bun:[.36,.32,.28],w:.86,h:.95,x:-1.6,z:-3.35,yaw:0,stare:1,hide:1});VO.Receptionist=265;\nconst osc=mkP({name:'Oscar Laboux'")
r("[osc,you])])p.hide","[osc,rec])])p.hide");r("[...Object.values(PE),osc,you])if(p)","[...Object.values(PE),osc,rec])if(p)")
# ---- state
r("clue:S.clue,q:S.q,door:0}","clue:S.clue,q:S.q,door:0,pen:S.pen,br:S.br,cu:S.cu,slept:S.slept}")
r("ch2:0,met:0,hc:0,","ch2:0,met:0,hc:0,pen:0,br:0,cu:0,slept:0,cur:0,yd:0,nt:0,tk:0,ck:0,")
r("man:['To be continued',","rug:['Taken','You opened the door.'],man:['To be continued',")
r("lob:()=>!S.met||S.hc?[5,2.2,2.3]:null,","lob:()=>!S.met||S.hc?[5,2.2,2.3]:null,hall:()=>!S.met||S.slept?[0,2,-6.6]:S.hc&&S.pen?[-.95,2.05,-2]:null,my:()=>S.slept?null:!S.br?[3.72,2.35,-2.5]:!S.cu?[4.5,2.35,-1.4]:[-2.15,1.5,-1.4],")
r("await fade(1,.45);scn=to;","await fade(1,.45);scn=to;Object.assign(rec,{J:null,hide:!(to==='lob'&&S.hc),x:-1.6,z:-3.35,yaw:0});")
r("rider.hide=1;Object.assign(pl,{x:0,z:-9,yaw:.0});hud();cap(","rider.hide=1;if(S.pen&&!S.slept){Object.assign(pl,{x:.9,z:1.6,yaw:PI});scn='my';S.cur=S.cu?1:0;hud();cap(todo(),0,5);return}Object.assign(pl,{x:0,z:-9,yaw:.0});hud();cap(S.hc&&!S.slept?'It\\'s late. You\\'ve got a room at the hotel.':")
r("cap('He wants to know what Oscar is. He\\'s waiting upstairs.',0,5)}","cap('It\\'s late. You\\'ve got a room at the hotel.',0,5)}")
r("async function meet(){","""/* ============ the night at the hotel ============ */
const todo=()=>!S.br?'Brush your teeth.':!S.cu?'Check the bathroom curtain.':'Go to sleep for the night.';
async function pennies(){S.pen=1;cut(1);const c={x:-.18,y:1.5,z:-2};await camTo(1,{...c,yaw:-PI/2,pitch:-1.0,fov:46});await wait(.5);await say('','Huh. 13 pennies. Wonder what that\\'s for.');
Object.assign(rec,{J:null,hide:0,x:.55,z:-.75,yaw:PI,pose:'stand'});A.step(.3);await wait(.35);A.step(.35);A.t(70,.8,.3,'sawtooth',55);rec.yaw=atan2(c.x-rec.x,c.z-rec.z);await camTo(.45,{...aim(cam,headPos(rec)),fov:48});await say(rec.name,'Don\\'t touch those.');await say(rec.name,'He can only count to 12.');
walkP(rec,[[.45,.8],[0,3.4]],1.25).then(()=>rec.hide=1);await tween(2.4,()=>track(rec,.12)());await camTo(.5,{x:-.1,y:1.62,z:-1.7,yaw:-PI/2,pitch:-.15,fov:62});save();cut(0);cap('Your room. Step over them.',0,4)}
async function brush(){cut(1);$('#g').classList.remove('cut');const p={x:3.72,y:1.55,z:-1.95};await camTo(.7,{...p,...aim(p,[3.72,1.6,-2.95]),fov:46});
for(let i=0;i<9;i++){A.n(.13,.22,i%2?3200:2300,i%2?2100:3300,'bandpass');const y=i%2?.012:-.012;await tween(.24,t=>{cam.x=3.72+(calm?0:y*sin(t*PI))});if(i===6){A.t(2400,.12,.25,'square',900);A.n(.12,.5,6000,1500,'highpass');S.ck=1;await wait(.9)}}
A.n(.4,.2,900,500);S.br=1;save();await wait(.3);await say('','Something tells me to check the bathroom curtain.');cam.pitch=0;await back(.4);cut(0);cap(todo(),0,4)}
const rings=()=>{for(let i=0;i<7;i++)A.t(R(2100,2900),.05,.07,'square',1800,i*.07)};
async function curtain(){cut(1);const p={x:3.75,y:1.55,z:-1.4};A.drone(.3,1);await camTo(.8,{...p,...aim(p,[4.75,1.3,-1.4]),fov:58});await wait(.9);rings();await tween(.45,t=>S.cur=t);A.drone(.03,.3);await wait(1.1);S.cu=1;save();await say('','Huh. Must have been my imagination.');await back(.4);cut(0);cap(todo(),0,4)}
/* tink, tink, tink. Twelve, then he loses his place */
async function counting(){const me=run;S.tk=1;while(S.tk&&run===me){for(let i=0;i<12&&S.tk&&run===me;i++){S.tn=i+1;A.t(3100+R(-120,120),.11,.13,'triangle',2700);A.t(5200,.05,.06,'sine',4800);A.n(.018,.18,7000,3500,'highpass');await wait(i===11?.7:R(.4,.5))}if(!S.tk)break;S.tn=0;A.t(64,.9,.26,'sawtooth',46);A.n(.7,.14,320,140);await wait(1.35)}}
async function sleep(){cut(1);const bed={x:-2.15,y:.92,z:-2.35};await camTo(1.6,{...bed,yaw:.1,pitch:.5,fov:60});await camTo(1,{pitch:1.25});await fade(1,1.6);S.nt=1;S.cur=0;S.quiet=1;A.drone(0,1);await wait(2.4);
Object.assign(cam,{...bed,yaw:.1,pitch:1.2});await fade(0,2.4);await wait(.9);const c=aim(cam,[4.72,1.25,-1.4]);await camTo(1.7,{...c,fov:44});await wait(1.3);
/* you left it open */
A.drone(.28,2);for(let i=0;i<5;i++)A.t(R(2100,2700),.06,.05,'square',1900,i*.42);await tween(2.6,t=>S.cur=t,t=>t);await wait(1.6);A.drone(.05,.4);
counting();await wait(1.4);await camTo(1.3,{...aim(cam,[1.5,.7,3]),fov:46});await until0(()=>S.tn===0,16);await wait(2.2);
const k=await say('','Something is out in the hall. It\\'s counting.',['Open the door','Stay in bed']);if(k===0)opened();else stayed()}
const until0=async(f,m)=>{for(let i=0;i<m*10&&!f();i++)await wait(.1)};
async function opened(){const me=run;await camTo(1.2,{y:1.55,pitch:-.05});let st=0;await camTo(2.4,{x:1.42,z:1.75,y:1.6,...{yaw:0},pitch:-.08,fov:56});await until0(()=>S.tn>=5&&S.tn<11,9);A.n(.12,.35,700,200);S.tk=0;await wait(1.5);
/* a crack, and nothing moving */
for(let i=0;i<5;i++)A.t(R(170,260),.22,.06,'sawtooth',R(140,300),i*.2);await tween(1.3,t=>S.yd=.2*t);ROU={x:1.32,z:4.05,yaw:PI,lean:.3,R:[.5,.6,.2],L:[.5,.6,.2],jaw:0,hp:.1,hide:1};await wait(1.1);
A.n(.1,.9,900,90);A.t(90,.25,.7,'square',40);shake=calm?0:.012;S.dh=.01;await tween(.12,t=>S.dh=max(.01,t));await wait(.55);A.n(.3,1,2600,100);A.t(70,.4,.9,'square',30);S.dh=0;ROU.hide=0;ROU.hy=0;A.wail();shake=calm?0:.03;const c={...cam};
await tween(.16,t=>{S.yd=lerp(.2,1.75,t);ROU.z=lerp(4.05,3.45,t);ROU.jaw=t*.7});await tween(.3,t=>{ROU.jaw=.7+.4*t;ROU.lean=lerp(.3,.5,t);ROU.z=lerp(3.45,2.95,t);ROU.R=[lerp(.5,1.5,t),lerp(.6,.25,t),lerp(.2,-.12,t)];ROU.L=[lerp(.5,1.5,t),lerp(.6,.25,t),lerp(.2,-.12,t)];ROU.cu=.2;if(ROU.head){const a=aim(cam,ROU.head);cam.yaw+=angd(cam.yaw,a.yaw)*.4;cam.pitch+=(a.pitch-cam.pitch)*.4}});
await tween(.5,t=>{ROU.hr=calm?0:sin(tm*40)*.05;ROU.z=lerp(2.95,2.5,t);const h=ROU.head||[1.4,1.6,2.5],a=aim(cam,h);cam.yaw+=angd(cam.yaw,a.yaw)*.4;cam.pitch+=(a.pitch-cam.pitch)*.4;cam.fov=lerp(56,46,t)},t=>t);
shake=0;$('#fade').style.opacity=1;A.gulp();A.drone(0,.05);await wait(1.7);if(run===me)over('rug')}
async function stayed(){await camTo(1,{...aim(cam,[-2.15,2.7,-1.9]),fov:60});await until0(()=>S.tn===12,9);await fade(1,2.2);await wait(2.6);S.tk=0;await wait(1.6);S.nt=0;S.quiet=0;S.slept=1;S.cur=1;save();Object.assign(cam,{x:-1.05,z:-.9,y:1.62,yaw:.7,pitch:0,fov:62});await fade(0,1.8);cut(0);cap('Morning.',0,3)}
async function meet(){""")
# ---- what you can use up there
r("async()=>{cut(1);$('#g').classList.remove('cut');await say('','Abel Finch.","async()=>{cut(1);$('#g').classList.remove('cut');await say('','Abel Finch.")
r("room:[{x:-2,z:2.95,r:1.5,l:()=>'Go downstairs',f:()=>go('lob',4.95,3.3,-PI/2)}","""hall:[{x:0,z:2.9,r:1.7,l:()=>'Go downstairs',f:()=>go('lob',4.95,3.3,-PI/2)},{x:0,z:-6.9,r:1.9,l:()=>!S.met||S.slept?'Go in':'Try the door',f:()=>{if(!S.met||S.slept)return go('room',-2,2.2,PI-.5).then(()=>{if(!S.met)meet()});A.door();note(S.hc?'Locked. The lantern\\'s still lit in there.':'Locked.')}},
{x:-1.25,z:-2,r:1.7,l:()=>S.hc?'Go in your room':'Try the door',on:()=>!S.hc||S.pen,f:()=>S.hc?(S.cur=S.cu?1:0,go('my',1.5,2.1,PI,S.slept?'':todo())):(A.door(),note('Locked.'))},{x:-.9,z:-2.05,y:0,r:1.3,l:()=>'Look at the pennies',on:()=>S.slept,f:()=>note('Still thirteen. The floor around them is all scratched up.')},{x:1.25,z:-4.6,r:1.4,l:()=>'Try the door',f:()=>{A.door();note('Locked.')}},{x:1.25,z:.4,r:1.4,l:()=>'Try the door',f:()=>{A.door();note('Locked.')}}],
my:[{x:1.5,z:2.95,r:1.5,l:()=>'Go out',f:()=>go('hall',-.2,-2,PI/2)},{x:3.72,z:-2.8,r:1.5,l:()=>S.br?'Look in the mirror':'Brush your teeth',f:()=>S.br?note('It doesn\\'t show anything. It\\'s just broken glass.'):brush()},{x:4.75,z:-1.4,r:1.5,l:()=>'Check the curtain',on:()=>S.br&&!S.cu,f:curtain},{x:-1.6,z:-1.5,r:1.9,l:()=>'Go to sleep',on:()=>S.cu&&!S.slept,f:sleep}],
room:[{x:-2,z:2.95,r:1.5,l:()=>'Leave',f:()=>go('hall',0,-5.9,0)}""")
r("lob:[{x:0,z:4.9,r:1.6,","lob:[{x:-1.6,z:-3,r:2.4,l:()=>'Talk to her',on:()=>S.hc&&!rec.hide,f:async()=>{cut(1);await faceUp(rec,.4,1.15);await say(rec.name,S.slept?'Sleep well?':'First door on the left. It\\'s paid for.');await back(.35);cut(0)}},{x:0,z:4.9,r:1.6,")
r("pl.x>4.1&&pl.z<-3.5)go('room',-2,2.2,PI-.5).then(()=>{if(!S.met)meet()})}","pl.x>4.1&&pl.z<-3.5)go('hall',0,2.1,PI);else if(scn==='hall'&&S.hc&&!S.pen&&hypot(pl.x+.9,pl.z+2)<1.75)pennies()}")
r("'Nobody at the desk. He said upstairs. Stairs are on the right.'","'Nobody at the desk. He said upstairs. Stairs are on the right.'")
r("f:()=>{if(S.ch2)return go('lob',0,4.2,PI,S.met?'':","f:()=>{if(S.ch2)return go('lob',0,4.2,PI,S.hc&&!S.slept?'Your room is upstairs.':S.met?'':")
r("{x:-.6,z:-2.4,r:1.7,l:()=>'Ring the bell',","{x:-.6,z:-2.4,r:1.7,l:()=>'Ring the bell',on:()=>rec.hide,")
# ---- draw them
r("all();if(scn==='room')person(rider);","""all();if(scn==='room')person(rider);if(scn==='lob'||scn==='hall')person(rec);
if(scn==='hall'&&S.hc)for(const[x,z,a]of PN)draw(penny,'white',mul(T(x,.012,z),RY(a)),[.85,.42,.2],.12);
if(scn==='my'){draw(curt,'cloth',mul(T(4.72,0,-.06),Sc(1+S.cur*.8,1,lerp(2.86,.55,S.cur))),[.95,.95,.92]);draw(glass,'crk'+S.ck,T(3.72,1.24,-2.945),ONE,.12);const D=mul(T(.97,0,3),RY(S.yd*1));draw(ydoor,'wood',D);draw(knob,'white',D);
if(S.nt&&S.yd<.05){draw(MS.cube,'white',mul(T(1.5,.008,2.955),Sc(1,.022,.01)),[.95,.55,.24],1);if(S.tk)for(const q of[-.17,.2])draw(MS.cube,'white',mul(T(1.45+q+(calm?0:sin(tm*.9+q)*.05),.008,2.948),Sc(.13,.024,.01)),[.02,.01,.01],1)}
if(S.dh)doorHand(S.dh);if(ROU&&!ROU.hide)rougarou(ROU)}""")
r("bsh:[[.62,.7,.66],","hall:[[.42,.31,.24],[.28,.2,.16],[.05,.03,.025],.05],my:S.nt?[[.1,.115,.17],[.06,.065,.1],[.015,.015,.03],.05]:[[.5,.44,.4],[.32,.27,.25],[.06,.05,.05],.03],bsh:[[.62,.7,.66],")
r("if(scn==='room')li.push([-.2,","if(scn==='hall')li.push([-1,1.75,-5.4,3.6,1.1*fl,.72*fl,.36*fl],[-1,1.75,-.8,3.8,1.2*fl,.8*fl,.4*fl],[0,.3,-6.3,2,.8,.4,.16]);\nif(scn==='my')S.nt?li.push([.4,1.7,-2.3,4.5,.3,.2,.34],[4.3,1.9,-1,2.6,.1,.13,.15],[1.5,.15,2.7,1.4,.5*(S.yd<.05),.27*(S.yd<.05),.1],...(ROU&&!ROU.hide?[[cam.x,cam.y+.25,cam.z,2.7,1.15,.95,.75]]:S.dh?[[1.2,1.7,2,1.8,.7,.6,.5]]:[])):li.push([-1.1,1.2,-2.4,4.2,1.3*fl,1*fl,.55*fl],[4,2.2,-1.5,3.4,1,1.05,.92],[1.2,2,1.4,3.4,.6,.48,.3]);\nif(scn==='room')li.push([-.2,")
r("if(!town&&!S.seat&&S.fill>.02)li[2]=","if(!town&&!S.seat&&!S.nt&&S.fill>.02)li[2]=")
r("function start(){GL=null;","function start(){GL=null;ROU=null;")
s=s.replace("scn==='sal'||scn==='bsh')for(const p of scn==='sal'?Object.values(PE):[osc])","scn==='sal'||scn==='bsh'||scn==='hall')for(const p of scn==='sal'?Object.values(PE):scn==='hall'?[rec]:[osc])",1)
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
