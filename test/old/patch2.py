p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90])
    s=s.replace(a,b)
r("if(MG)mgFit()if(mode","if(MG)mgFit();if(mode")
# ---------- new textures and scenes ----------
r("function signTex(","""tex('tile',64,64,(x,w,h)=>{fill(x,'#e4e6de',w,h);x.strokeStyle='#7d8882';x.lineWidth=2;for(let i=0;i<=4;i++){x.beginPath();x.moveTo(i*16,0);x.lineTo(i*16,64);x.moveTo(0,i*16);x.lineTo(64,i*16);x.stroke()}for(let i=0;i<9;i++){x.fillStyle=`rgba(70,40,20,${R(.05,.22)})`;x.fillRect(R(0,60),R(0,60),R(2,7),R(5,26))}spk(x,w,h,160,.2)});
tex('check',64,64,(x,w,h)=>{for(let i=0;i<2;i++)for(let j=0;j<2;j++){x.fillStyle=(i+j)%2?'#d8d6c8':'#2c3432';x.fillRect(i*32,j*32,32,32)}for(let i=0;i<20;i++){x.fillStyle=`rgba(80,50,30,${R(.04,.2)})`;x.fillRect(R(0,60),R(0,60),R(3,20),R(1,4))}spk(x,w,h,220,.25)});
tex('rug',64,64,(x,w,h)=>{fill(x,'#7d2a22',w,h);x.strokeStyle='#d2a860';x.lineWidth=2;x.strokeRect(5,5,54,54);x.strokeRect(10,10,44,44);for(let i=0;i<4;i++)for(let j=0;j<4;j++){x.fillStyle=(i+j)%2?'#1f2c33':'#d2a860';x.beginPath();x.moveTo(18+i*9,14+j*9);x.lineTo(22+i*9,18+j*9);x.lineTo(18+i*9,22+j*9);x.lineTo(14+i*9,18+j*9);x.fill()}spk(x,w,h,260,.35)});
function signTex(""")
r("const candles=[];","""/* shared: walls of a simple room, with a list of [x0,z0,x1,z1] runs */
const roomWalls=(G,runs,H,k,t='paper',w1=[.32,.2,.14])=>{for(const[x0,z0,x1,z1,y0=0]of runs){const l=hypot(x1-x0,z1-z0),d=max(1.1,y0);G(t).quad([x0,d,z0],[x1,d,z1],[x1,H,z1],[x0,H,z0],k,l*.7,(H-d)*.7);if(!y0)G('wood').quad([x0,0,z0],[x1,0,z1],[x1,1.1,z1],[x0,1.1,z0],w1,l,1)}};
SC.lob=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),b=[.36,.22,.14],d=[.24,.14,.09];w.quad([-6,0,5],[6,0,5],[6,0,-5],[-6,0,-5],[.4,.27,.18],9,10);w.quad([-6,3.6,-5],[4,3.6,-5],[4,3.6,5],[-6,3.6,5],[.3,.22,.16],8,8);w.quad([4,6.4,-5],[6,6.4,-5],[6,6.4,5],[4,6.4,5],[.12,.09,.07],2,8);w.quad([4,3.6,5],[4,3.6,-5],[4,6.4,-5],[4,6.4,5],[.2,.15,.1],8,3);
roomWalls(G,[[-6,-5,4,-5],[6,5,-6,5],[-6,5,-6,-5]],3.6,[.72,.56,.3]);roomWalls(G,[[6,-5,6,5],[4,-5,6,-5]],6.4,[.72,.56,.3]);W.quad([4.35,3.25,-4.95],[5.65,3.25,-4.95],[5.65,5.4,-4.95],[4.35,5.4,-4.95],[.015,.01,.01]);
G('rug').quad([-2,.01,3.6],[2,.01,3.6],[2,.01,-.6],[-2,.01,-.6],[1,1,1],1,1);
/* desk, keys, ledger, bell */
w.box(-1.6,0,-2.6,4.4,1.1,.7,b,1);w.box(-1.6,1.1,-2.6,4.6,.08,.9,[.46,.28,.17],1);col(-3.9,.7,-3,-2.2);w.box(-1.6,1.3,-4.9,3,1.4,.12,d,1);for(let i=0;i<18;i++){const x=-2.85+(i%6)*.5,y=1.5+floor(i/6)*.42;W.box(x,y+.14,-4.82,.05,.05,.04,[.7,.55,.25]);if(i!==9)W.box(x,y,-4.8,.035,.14,.02,[.75,.6,.3])}
W.box(-2.3,1.18,-2.55,.5,.035,.36,[.8,.75,.6]);W.box(-2.3,1.2,-2.55,.02,.025,.36,[.2,.1,.08]);at(T(-.6,1.18,-2.45),()=>W.lathe([[.085,0],[.08,.05],[.03,.09],[.001,.1]],8,[.8,.62,.28]));
/* stairs climb north along the east wall */
for(let i=0;i<16;i++)w.box(5,0,1.8-i*.4,1.95,.2+i*.2,.4,i%2?[.36,.22,.15]:[.33,.2,.135]);for(let i=0;i<16;i+=2)w.box(4.05,.2+i*.2,1.8-i*.4,.07,.95,.07,d);at(mul(T(4.05,2.68,-1.2),RX(Math.atan(.5))),()=>w.box(0,0,0,.1,.1,7.1,b));col(3.95,4.12,-5,2);
/* sofa, clock, dead plant, portraits */
W.box(-5.3,0,1.6,.9,.45,2.2,[.34,.14,.13]);W.box(-5.75,.45,1.6,.25,.6,2.2,[.3,.12,.11]);col(-6,-4.8,.5,2.7);w.box(-5.7,0,-2,.5,2.2,.6,d,1);W.box(-5.43,1.55,-2,.02,.42,.42,[.85,.8,.66]);W.box(-5.41,1.74,-2,.02,.03,.17,[.05,.04,.04]);W.box(-5.41,1.76,-2,.02,.17,.03,[.05,.04,.04]);col(-6,-5.4,-2.35,-1.65);
at(T(2.9,0,-4.3),()=>{W.lathe([[.2,0],[.28,.45],[.001,.44]],8,[.5,.32,.22]);for(let i=0;i<6;i++)at(mul(T(0,.4,0),RY(i),RX(.35+i*.07)),()=>w.box(0,0,0,.03,.95,.03,[.25,.2,.13]))});col(2.6,3.2,-4.6,-4);
for(const[z,k]of[[-.2,1],[3.7,.8]]){w.box(-5.95,1.5,z,.06,.9*k,.7*k,d);W.box(-5.9,1.56,z,.03,.78*k,.58*k,[.12,.1,.09])}
w.box(-.05,0,4.95,1.6,2.5,.1,b);w.box(-.05,.1,4.9,1.2,2.3,.08,[.42,.22,.14],1.4);W.box(.42,1.15,4.84,.07,.07,.06,[.8,.62,.28]);
for(let i=0;i<8;i++)at(mul(T(0,2.95,.6),RY(i*PI/4)),()=>{W.box(0,0,.45,.36,.04,.05,[.5,.4,.2]);W.box(0,.02,.45,.05,.12,.05,[.85,.8,.65])});W.box(0,2.95,.6,.03,.65,.03,[.2,.16,.1]);
col(-7,-6,-6,6);col(6,7,-6,6);col(-7,7,-6,-5);col(-7,7,5,6)});
SC.room=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),d=[.24,.14,.1];w.quad([-3.5,0,3],[3.5,0,3],[3.5,0,-3],[-3.5,0,-3],[.36,.24,.17],6,6);w.quad([-3.5,2.9,-3],[3.5,2.9,-3],[3.5,2.9,3],[-3.5,2.9,3],[.24,.17,.13],6,6);roomWalls(G,[[-3.5,-3,3.5,-3],[3.5,-3,3.5,3],[3.5,3,-3.5,3],[-3.5,3,-3.5,-3]],2.9,[.6,.3,.26]);
/* window on the red sky */
w.box(-.2,.95,-2.97,1.5,1.5,.08,d);G('sky').quad([-.85,1.05,-2.92],[.45,1.05,-2.92],[.45,2.35,-2.92],[-.85,2.35,-2.92],[1.7,1.5,1.4],.16,.55);w.box(-.2,1.05,-2.9,.05,1.3,.04,d);w.box(-.2,1.66,-2.9,1.3,.05,.04,d);for(const s of[-1,1])G('cloth').box(-.2+s*.82,.75,-2.86,.34,1.8,.08,[.3,.2,.16],2);
/* bed */
w.box(-2.4,.12,-1.6,1.6,.28,2.6,d,1);w.box(-2.4,0,-2.93,1.7,1.35,.1,[.3,.18,.12],1);w.box(-2.4,0,-.3,1.7,.75,.1,[.3,.18,.12],1);G('cloth').box(-2.4,.4,-1.6,1.5,.2,2.5,[.72,.66,.55],2);G('cloth').box(-2.4,.58,-1.25,1.56,.07,1.75,[.35,.2,.2],2);G('cloth').box(-2.4,.6,-2.55,1,.16,.42,[.82,.78,.68],1);col(-3.3,-1.55,-3,-.2);
G('rug').quad([-.9,.01,1.5],[1.1,.01,1.5],[1.1,.01,-1.3],[-.9,.01,-1.3],[.8,.8,.9],1,1);
/* washstand, chair he sits in, pictures facing the wall */
w.box(3.1,0,1.2,.7,.85,1.1,[.3,.18,.12],1);at(T(3.05,.85,1.2),()=>W.lathe([[.12,0],[.26,.12],[.2,.09],[.001,.04]],9,[.8,.8,.74]));col(2.7,3.5,.6,1.8);w.box(2.1,0,-1.8,.7,.62,.7,[.28,.16,.11],1);w.box(2.32,.62,-2.02,.12,.9,.12,d);w.box(1.85,.62,-2.1,.1,.9,.1,d);w.box(2.1,1.1,-2.12,.66,.45,.06,[.3,.17,.12]);col(1.7,2.55,-2.2,-1.4);
for(const[x,y]of[[-2.9,1.75],[-1.9,1.85]])w.box(x,y,-2.95,.55,.65,.05,[.42,.32,.22],1);for(const z of[-.4,2.3])w.box(3.46,1.6,z,.05,.6,.5,[.42,.32,.22],1);
w.box(-2,0,2.96,1.25,2.4,.08,d);w.box(-2,.05,2.92,1,2.25,.06,[.4,.2,.14],1.4);W.box(-1.62,1.1,2.87,.06,.06,.06,[.8,.62,.28]);col(-4.5,-3.5,-4,4);col(3.5,4.5,-4,4);col(-4,4,-4,-3);col(-4,4,3,4)});
SC.bsh=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),t=[.78,.86,.82],d=[.3,.2,.15];G('check').quad([-4,0,4],[4,0,4],[4,0,-4],[-4,0,-4],[.85,.85,.8],7,7);w.quad([-4,3.1,-4],[4,3.1,-4],[4,3.1,4],[-4,3.1,4],[.55,.55,.5],8,8);
const wl=(x0,z0,x1,z1,y0=0,y1=3.1)=>{const l=hypot(x1-x0,z1-z0);if(y0<1.6)G('tile').quad([x0,y0,z0],[x1,y0,z1],[x1,min(1.6,y1),z1],[x0,min(1.6,y1),z0],t,l,min(1.6,y1)-y0);if(y1>1.6)G('paper').quad([x0,max(1.6,y0),z0],[x1,max(1.6,y0),z1],[x1,y1,z1],[x0,y1,z0],[.5,.62,.6],l*.7,(y1-max(1.6,y0))*.7)};
/* north wall has a hole where the mirror is */
wl(-4,-4,-1.7,-4);wl(1.7,-4,4,-4);wl(-1.7,-4,1.7,-4,0,1.02);wl(-1.7,-4,1.7,-4,2.5,3.1);wl(4,-4,4,4);wl(4,4,-4,4);wl(-4,4,-4,-4);
for(const s of[-1,1])w.box(s*1.74,.98,-3.97,.12,1.58,.06,[.5,.36,.2]);w.box(0,2.48,-3.97,3.6,.12,.06,[.5,.36,.2]);w.box(0,.94,-3.9,3.7,.08,.24,[.5,.36,.2],1);w.box(0,0,-3.85,3.4,.9,.3,d,1);col(-1.9,1.9,-4,-3.6);
for(const[x,k,h]of[[-1.4,[.35,.6,.5],.24],[-1.2,[.7,.5,.25],.18],[1.25,[.8,.8,.75],.16],[1.45,[.5,.15,.12],.26]])at(T(x,1.02,-3.88),()=>W.lathe([[.045,0],[.045,h*.7],[.018,h*.8],[.018,h],[.001,h]],7,k));at(T(.95,1.02,-3.88),()=>{W.lathe([[.06,0],[.06,.16],[.001,.02]],8,[.55,.75,.75]);for(let i=0;i<5;i++)W.box(-.03+i*.015,.05,0,.008,.22,.03,[.1,.08,.07])});
/* the chair */
at(T(0,0,-2.3),()=>{W.lathe([[.38,0],[.34,.07],[.09,.1],[.09,.42],[.3,.46]],10,[.62,.62,.6]);W.box(0,.46,0,.62,.12,.6,[.45,.1,.09]);W.box(0,.55,.32,.58,.5,.1,[.45,.1,.09]);for(const s of[-1,1])W.box(s*.34,.72,.02,.09,.06,.52,[.75,.75,.72]);W.box(0,.18,-.5,.5,.05,.28,[.62,.62,.6])});col(-.42,.42,-2.75,-1.92);
/* waiting bench, window, door, floor hair */
w.box(-3.6,0,.6,.6,.46,2.6,d,1);w.box(-3.9,.46,.6,.08,.55,2.6,d,1);col(-4,-3.3,-.75,1.95);const wi=G('win');for(const x of[-2.4,2.6]){w.box(x,.95,3.97,1.5,1.6,.06,d);G('sky').quad([x+.65,1.03,3.92],[x-.65,1.03,3.92],[x-.65,2.47,3.92],[x+.65,2.47,3.92],[1.5,1.3,1.2],.14,.5);w.box(x,1.03,3.9,.05,1.44,.04,d);w.box(x,1.72,3.9,1.3,.05,.04,d)}
w.box(.2,0,3.96,1.25,2.45,.08,d);w.box(.2,.05,3.92,1,2.3,.06,[.42,.22,.15],1.4);W.box(-.18,1.15,3.87,.06,.06,.06,[.8,.62,.28]);for(let i=0;i<26;i++)at(mul(T(sin(i*2.4)*.35*sqrt(i/3),.012,-1.9+cos(i*2.4)*.3*sqrt(i/3)),RY(i*1.7)),()=>W.box(0,0,0,.13,.008,.02,[.16,.1,.07]));
w.box(3.8,0,-1,.4,1.7,1.4,d,1);for(let i=0;i<9;i++)W.box(3.66,.5+floor(i/3)*.4,-1.4+(i%3)*.4,.12,.22,.14,[[.5,.3,.2],[.7,.68,.6],[.3,.45,.4]][i%3]);col(3.6,4,-1.7,-.3);W.box(0,2.72,-2.2,.05,.4,.05,[.3,.3,.28]);
col(-5,-4,-5,5);col(4,5,-5,5);col(-5,5,-5,-4);col(-5,5,4,5)});
const FL=(x,z)=>scn==='lob'&&x>4.1?clamp((2-z)*.5,0,3.2):0;
const candles=[];""")
# ---------- mirror matrix ----------
r("function draw(m,t,M=ID,k=ONE,em=0){","let mir=null;\nfunction draw(m,t,M=ID,k=ONE,em=0){if(mir)M=mul(mir,M);")
# ---------- people ----------
r("nob:F(","osc:F('#d9ac8c','#4a3322',{stash:1,rx:.124,rz:.14,gaunt:.05,taper:.35,sd:.5,sock:16,brow:-.9,chin:.2,nose:1.1,old:1}),you:F('#c2906e','#33211a',{stub:1,gaunt:.5}),nob:F(")
r("for(let i=0;i<4;i++)draw(MS.limb,'white',mul(H,T(0,-.07","if(p.wrap&&s>0)draw(MS.limb,'cloth',mul(H,T(0,.03,0),Sc(.075,.12,.1)),[.95,.92,.85]);if(p.fingers)for(let i=0;i<4;i++)draw(MS.limb,'white',mul(H,T(0,-.07",1) if False else r("if(p.fingers)for(let i=0;i<4;i++)","if(p.wrap&&s>0)draw(MS.limb,'cloth',mul(H,T(0,.03,0),Sc(.078,.12,.1)),[.95,.92,.85]);if(p.fingers)for(let i=0;i<4;i++)")
r("if(p.hold==='gun')draw(","if(p.hold==='snip')for(const q of[-.12,.12])draw(MS.limb,'white',mul(H,T(0,-.06,0),RZ(q*(calm?1:1+sin(tm*9))),Sc(.012,.2,.02)),[.8,.8,.78]);if(p.hold==='gun')draw(")
r("if(p.hat)draw(MS[p.hat]","if(p.drape)draw(MS.skirt,'cloth',mul(t,T(0,.52,.06),Sc(1.35,1.05,1.7)),[.86,.86,.82]);if(p.hat)draw(MS[p.hat]")
r("const val=h=>{let s=0","""/* what each customer knows. [brush-off, Social 3, Social 5, clue] */
const KN=[
{short:'Abel',home:[3.25,-3.3,PI,'stand'],k:'dig',t:['Don\\'t know you, mister. I\\'m only having the one.','Barber\\'s an odd one, but he\\'s nice. Cut my hair for free the day we buried my brother.','Don\\'t go telling it. I saw Oscar out by the graveyard one night, on his knees, digging with his bare hands.']},
{short:'Mrs. Pell',home:[-6.35,5.45,2.1,'sit'],k:'count',t:['We haven\\'t been introduced.','My grandmother was bayou people. She\\'d have had a word for what\\'s wrong with this town.','A rugaroo can\\'t count past twelve, dear. Put thirteen of anything in front of one and he\\'ll start over till sunup.']},
{short:'Cobb',home:[4.7,5.75,2.7,'stand'],k:'hand',t:['You\\'re standing in my light.','Barber\\'s got his hand wrapped up. Tells everybody it was the razor.','Razor cuts run straight. I saw that hand unwrapped. Something bit him.']},
{short:'Hale',home:[1.95,6.35,PI,'stand'],k:'letter',t:['You writing a book?','Barber locked himself in Tuesday. Man\\'s got a right to be scared of something.','That preacher asked for Oscar Laboux by name. In a letter. A week before he ever got to town.']},
{short:'Nobody',home:[-7.45,-1.6,-PI/2,'stand'],k:'name',t:['Hello. Which one of us are you talking to?','He asks everybody the same question. It doesn\\'t much matter what you tell him.','There never was a rugaroo in Mercy. He just needs somebody to say the name. Then he\\'s allowed.']}];
const MP=MK.map((d,i)=>PE['m'+i]=mkP({...d,...KN[i],left:d.wal,sus:0,hands:0}));
function goHome(m){const[x,z,yaw,pose]=m.home;Object.assign(m,{x,z,yaw,pose,y:0,walk:0,stare:0,look:null,hold:null,aR:null,hy:0,hp:0,hide:0})}
async function chat(m){cut(1);const y0=m.yaw;m.stare=1;await tween(.35,t=>m.yaw=y0+angd(y0,atan2(pl.x-m.x,pl.z-m.z))*t);await faceUp(m,.45,1.1);const s=S.social,tier=s>=5?2:s>=3?1:0;m.known=1;await say(m.name,m.t[tier]);if(tier===2&&!S.clue[m.k]){S.clue[m.k]=1;A.bell();save()}
m.yaw=y0;m.stare=0;await back(.35);cut(0);cap(tier===0?'They don\\'t trust you. Social 3 might loosen them up.':tier===1?'They\\'re holding something back. Social 5 would get it.':'You\\'ll remember that.',0,3.6)}
const osc=mkP({name:'Oscar Laboux',f:FC.osc,coat:[.82,.82,.77],pants:[.22,.2,.2],shirt:[.6,.6,.56],stare:1,wrap:1,x:.9,z:-1.2,yaw:.4}),you=mkP({name:'You',f:FC.you,coat:[.3,.2,.15],hat:'hat',hatc:[.24,.17,.12]});VO['Oscar Laboux']=190;
const val=h=>{let s=0""")
# move/collision with people, floor height
r("if(scn==='sal'){if(S.door!==2)","if(scn==='sal'||scn==='bsh')for(const p of scn==='sal'?Object.values(PE):[osc]){if(p.hide||p===S.mark)continue;const dx=pl.x-p.x,dz=pl.z-p.z,q=hypot(dx,dz);if(q<.55&&q>.001){pl.x=p.x+dx/q*.55;pl.z=p.z+dz/q*.55}}\nif(scn==='sal'){if(S.door!==2)")
r("}else{pl.x=clamp(pl.x,-13,13);","}else if(scn==='town'){pl.x=clamp(pl.x,-13,13);")
r("y:1.62+(calm?0:abs(sin(pl.bob))*.04),yaw:pl.yaw","y:1.62+FL(pl.x,pl.z)+(calm?0:abs(sin(pl.bob))*.04),yaw:pl.yaw")
r("scn==='sal'?2.3:3.1","scn==='town'?3.1:2.3")
# ---------- state, save ----------
r("rich:0,mark:null,","rich:0,ch2:0,met:0,hc:0,clue:{},q:{},mark:null,")
r("job:['To be continued','You took the job.'],","man:['To be continued','You told him Oscar was only a man.'],lou:['To be continued','You said the name.'],")
r("const tween=(d,f","""let run2=null;try{run2=JSON.parse(localStorage.dlsRun||'null')}catch(e){}
function save(){if(!S.ch2)return;run2={money:S.money,sleight:S.sleight,social:S.social,owed:S.owed,met:S.met,hc:S.hc,clue:S.clue,q:S.q,door:0};try{localStorage.dlsRun=JSON.stringify(run2)}catch(e){}}
const tween=(d,f""")
r("function hud(){const h=$('#hud');h.hidden=scn!=='sal'||mode==='over'||mode==='title';h.innerHTML=`<b>$${S.money}</b> of $100<br>","function hud(){const h=$('#hud');h.hidden=(scn!=='sal'&&!S.ch2)||mode==='over'||mode==='title';h.innerHTML=`<b>$${S.money}</b>${S.ch2?'':' of $100'}<br>")
r("e=f==='job'||f==='door'","e=['man','lou','door'].includes(f)")
r("$('#again').textContent=e?'Ride in again':'Start over';","$('#again').textContent=S.ch2?'Back to the hotel job':e?'Ride in again':'Start over';")
r("$('#again').onclick=()=>{if(A.c)A.wg.gain.value=.12;start()}","$('#again').onclick=()=>{if(A.c)A.wg.gain.value=.12;S.ch2?resume():start()};$('#cont').onclick=()=>{A.init();if(A.c)A.wg.gain.value=.12;resume()}")
r("const n=nf();el('#prog',n);el('#wipe',n);","const n=nf();el('#prog',n);el('#wipe',n||run2);el('#cont',run2);")
r("'New player, clear endings';wt=0}","'New player, clear everything';wt=0}")
r("found={};try{localStorage.removeItem('dlsFates2')}","found={};run2=null;try{localStorage.removeItem('dlsFates2');localStorage.removeItem('dlsRun')}")
r("el('#title',0);el('#over',0);mode='play'","for(const m of MP){goHome(m);m.left=m.wal;m.sus=0;m.known=0}Object.assign(osc,{x:.9,z:-1.2,yaw:.4,hold:null,aR:null,look:null});Object.assign(you,{pose:'stand',drape:0,hat:'hat'});el('#title',0);el('#over',0);mode='play'")
# ---------- the job, then chapter two ----------
r("await wait(.5);A.crack();await tween(.9,t=>{rider.smile=lerp(1,1.45,t);rider.mo=t;cam.fov=lerp(32,26,t);track(rider,.2)()});await wait(.45);$('#fade').style.opacity=1;A.drone(0,.1);await wait(1.4);over('job')}","""await say(rider.name,'Good.');await say(rider.name,'Meet me at the hotel. Upstairs. It\\'s open now.');A.crack();await tween(.9,t=>{rider.smile=lerp(1,1.45,t);rider.mo=t;cam.fov=lerp(32,26,t);track(rider,.2)()});await wait(.4);$('#fade').style.opacity=1;A.drone(0,.1);A.n(.5,.4,300,50);await wait(1.6);
Object.assign(S,{ch2:1,arrow:null,quiet:0,mark:null});rider.hide=1;Object.assign(cam,{x:pl.x,z:pl.z,y:1.62,yaw:PI,pitch:-.1,fov:62,sx:0,sy:0,roll:0});save();await fade(0,1.2);cut(0);cap('He\\'s gone. The front doors are swinging again.',0,5)}
/* ============ chapter two ============ */
const ARR={town:()=>!S.met?[11.2,2.9,-3]:!S.hc?[-11,2.9,-3]:[11.2,2.9,-3],lob:()=>!S.met||S.hc?[5,2.2,2.3]:null,bsh:()=>S.hc?null:[0,2.05,-2.3],room:()=>null,sal:()=>S.door===2?[-7.8,2.1,-5.1]:null};
async function go(to,x,z,yaw,t){cut(1);A.door();await fade(1,.45);scn=to;S.quiet=0;Object.assign(cam,{x,z,y:1.62+FL(x,z),yaw,pitch:0,roll:0,fov:62,sx:0,sy:0});if(A.c)A.wg.gain.value=to==='town'?.12:.025;A.drone(to==='room'?.2:to==='town'?0:.06);rider.hide=to!=='room';if(to==='room')Object.assign(rider,{x:2.1,y:-.1,z:-1.72,yaw:-.75,pose:'sit',gape:0,mo:0,smile:.1,hs:1.14,hy:0,hp:.1,hr:0,lean:0,walk:0,hold:'lantern',aR:[1,1.1,.1],aL:null,stare:1});save();hud();await fade(0,.6);cut(0);if(t)cap(t,0,4)}
function resume(){const d=run2;start();if(!d)return;Object.assign(S,d,{ch2:1,seen:1,rich:1,clue:{...d.clue},q:{...d.q}});rider.hide=1;Object.assign(pl,{x:0,z:-9,yaw:.0});hud();cap(!S.met?'He said the hotel. Upstairs.':!S.hc?'Get a haircut. Ask Oscar Laboux questions.':'Go upstairs and tell him what Oscar is.',0,5)}
async function meet(){cut(1);S.lit=.12;await wait(.9);await camTo(.9,{...aim(cam,headPos(rider)),fov:44,sy:-.2});tween(2,t=>S.lit=lerp(.12,1,t));A.t(1200,1.6,.04,'sine',1230);A.drone(.3);await wait(1.8);tween(3,t=>rider.smile=lerp(.1,.5,t));
await say(rider.name,'You came. Shut the door.');A.n(.12,.5,300,80);await wait(.5);const h=headPos(rider),q={x:1.0,y:1.5,z:-.45};pl.x=.9;pl.z=0;await camTo(1.3,{...q,...aim(q,h),fov:46});
await say(rider.name,'I\\'m looking for a man. His name is Oscar Laboux.');await say(rider.name,'He\\'s suspected of being a rugaroo.');const o=['What\\'s a rugaroo?','What did he do?','What do you want from me?'];
while(1){const i=await say(rider.name,'You have a question.',o),k=o[i];if(/rugaroo/.test(k)){tween(4,t=>rider.smile=lerp(.5,1,t));await say(rider.name,'A man, most days. Some nights he\\'s something with a mouth on it. It wears a friendly face, and it eats whoever lets it in.');await say(rider.name,'Can you imagine.');rider.smile=.5}else if(/do\\?/.test(k))await say(rider.name,'Nothing anybody can prove. That\\'s what you\\'re for.');else break;o.splice(i,1)}
await say(rider.name,'He works at the barber shop. Get a haircut. Ask him questions. Listen to how he answers.');await say(rider.name,'Then come back up here and tell me what he is.');S.met=1;S.lit=1;save();Object.assign(cam,{sy:0});await back(.6);cut(0);cap('The barber is open now.',0,5)}
async function report(){cut(1);await camTo(.5,{...aim(cam,headPos(rider)),fov:42,sy:-.24});if(!S.hc){await say(rider.name,'You still have all that hair.');await back(.4);cut(0);return}
const n=Object.keys(S.q).length;await say(rider.name,n>4?'You had a good long talk. I could hear you from here.':'Short haircut.');const i=await say(rider.name,'Well? What is he?',['He\\'s just a man','He\\'s the rugaroo','I need more time']);if(i===2){await say(rider.name,'Take it. I don\\'t sleep.');await back(.4);cut(0);return}
await wait(.6);tween(2.4,t=>rider.smile=lerp(.1,1,t));if(i===0){await say(rider.name,'Just a man.');await say(rider.name,'Then he won\\'t mind if I come by.')}else{await say(rider.name,'Thank you.');await say(rider.name,'That\\'s all I ever need. Somebody to say it.')}
A.crack();await tween(1,t=>{rider.smile=lerp(1,1.45,t);rider.mo=t;S.lit=lerp(1,.35,t);track(rider,.2)()});await wait(.4);$('#fade').style.opacity=1;A.drone(0,.1);A.gulp();await wait(1.6);over(i?'lou':'man')}
/* Oscar. Just a normal guy. */
const QS=[
{k:'letter',q:'Somebody asked for you by name.',a:['Tall fella? White face?','He came to my daddy\\'s shop in Houma when I was nine. Asked if my daddy was a rugaroo. Everybody figured somebody ought to say yes.','My daddy was a barber, mister. That\\'s all he ever was.']},
{k:'dig',q:'Abel saw you digging by the graveyard.',a:['...That was my dog. Beau. Fourteen years old.','I don\\'t own a shovel. I wasn\\'t going to leave him lying out there.']},
{k:'count',q:'Count those combs for me.',a:['The combs? All right. One, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve...','Thirteen. Fourteen, with the one in my hand. Why, are you missing one?']},
{k:'hand',q:'What bit you?',a:['Who told you it was a bite?','It was Mrs. Pell\\'s cat. I say it was the razor. Nobody wants a shave from a man who lost to a cat.']},
{k:'name',q:'What if I tell him your name?',a:['Then I guess I\\'d sweep up, and turn the lamps down, and wait.','I\\'d take it kindly if you didn\\'t.']},
{q:'How long have you had this shop?',a:['Nine years in March. Came up from Houma with two razors and a bad mule. Mule\\'s doing better than I am.']},
{q:'Why was the door locked?',a:['You see that man walk into town? So did I. I got under the sink and stayed there.','I\\'m not proud of it.']},
{q:'You ever hear of a rugaroo?',a:['That\\'s an old story to scare kids into church. Hold still, please.'],b:['My maw-maw used to say it. Break Lent seven years running and you turn.','Well, I gave up on Lent a while back. Only thing I ever turned was forty.']},
{q:'What do you do at night?',a:['Sweep. Eat beans. Read the same four books. I might be the dullest man you ever paid.']}];
const snip=()=>{for(let i=0;i<3;i++)A.n(.04,.22,5200,2600,'highpass',i*.17)};
async function haircut(){cut(1);$('#g').classList.remove('cut');await fade(1,.4);Object.assign(you,{x:0,z:-2.28,yaw:PI,pose:'sit',y:-.02,hat:null,drape:1,walk:0});Object.assign(osc,{x:.42,z:-1.6,yaw:PI+.2,hold:'snip',aR:[1.35,.9,-.15],aL:[1.1,1,.1]});const c={x:0,y:1.2,z:-2.3};S.seat=1;Object.assign(cam,{...c,...aim(c,[.2,1.42,-6.2]),fov:27,sy:-.42,sx:0,roll:0});osc.look=[0,1.25,-5.7];await fade(0,.6);snip();
if(!S.hc&&!S.sit1){S.sit1=1;await say(osc.name,'Just a trim? You\\'ve got nice thick hair. Tip your chin down for me.')}else await say(osc.name,'Back again? There\\'s not much left to cut.');let n=0;
while(1){const L=QS.map((q,i)=>[q,i]).filter(([q,i])=>!S.q[i]&&(!q.k||S.clue[q.k])).slice(0,4),done=n>=2||S.hc||Object.keys(S.q).length>2;const o=L.map(([q])=>q.q);if(done||!L.length)o.push('That\\'ll do. Looks good.');snip();const i=await say(osc.name,n?pick(['Mm-hm.','Go ahead.','Hold still. What else?','I\\'m listening.']):'Something on your mind?',o);if(i>=L.length)break;
const[q,ix]=L[i];S.q[ix]=1;n++;if(q.k==='letter'){osc.hold=null;osc.aR=null;S.quiet=1;await wait(.8)}for(const a of(q.b&&S.social>=3?q.b:q.a)){await say(osc.name,a);snip()}osc.hold='snip';osc.aR=[1.35,.9,-.15];
if((q.k==='letter'||n===3)&&!S.mr){S.mr=1;A.drone(.45,.2);A.t(52,1.6,.4,'sawtooth',44);Object.assign(rider,{hide:0,x:-1.15,z:2.9,y:0,yaw:PI-.2,pose:'stand',smile:1.1,mo:0,gape:0,hold:null,aR:null,hp:.1,look:null,stare:0});await wait(2.1);dark=.1;await wait(.16);dark=1;rider.hide=1;A.drone(.06,.2);S.mr=2;await wait(.5);await say(osc.name,'You all right? You jumped.')}save()}
A.n(.5,.25,900,400,'bandpass');await say(osc.name,S.hc?'Anytime.':'There you go. You look like a new man. No charge. It\\'s just nice to have the company.');S.hc=1;save();await fade(1,.4);S.seat=0;Object.assign(you,{pose:'stand',y:0,hat:'hat',drape:0});Object.assign(osc,{x:.9,z:-1.2,yaw:.4,hold:null,aR:null,aL:null,look:null});Object.assign(cam,{x:-.8,z:-1.4,y:1.62,yaw:.3,pitch:0,fov:62,sy:0});await fade(0,.5);cut(0);cap('He wants to know what Oscar is. He\\'s waiting upstairs.',0,5)}
async function oscTalk(){cut(1);await faceUp(osc,.4,1.15);await say(osc.name,!S.hc?pick(['Come in, come in. Have a seat and I\\'ll fix you right up.','Don\\'t mind the hair. Sit anywhere. Well. Sit there.']):'Tell folks I\\'m open, would you? It\\'s been slow.');await back(.35);cut(0)}""")
# town in chapter two
r("function townTick(dt){","function townTick(dt){if(S.ch2){if(pl.z>14.6){pl.z=14.3;note('There\\'s no road past the gate anymore. Just fog. You took the job.')}return}\n")
r("(A.door(),note('Locked. It was swinging a minute ago.')):enter()}","(A.door(),note('Locked. It was swinging a minute ago.')):S.ch2?go('sal',0,5.6,PI):enter()}")
r("l:()=>'Try the barber',f:()=>{A.door();","l:()=>S.met?'Go in':'Try the barber',f:()=>{if(S.met)return go('bsh',.2,3.2,PI,S.hc?'':'Oscar Laboux. White coat. Kind face.');A.door();if(S.ch2)return note('Locked. Somebody inside is whispering numbers.');")
r("l:()=>'Try the hotel',f:()=>{A.door();","l:()=>S.ch2?'Go in':'Try the hotel',f:()=>{if(S.ch2)return go('lob',0,4.2,PI,S.met?'':'Nobody at the desk. He said upstairs.');A.door();")
r("{x:0,z:6.9,y:1.3,r:1.9,l:()=>'Leave',f:()=>{A.door();note('The doors only swing in.')}}]};","""{x:0,z:6.9,y:1.3,r:1.9,l:()=>'Leave',f:()=>{if(S.ch2)return go('town',0,-11.2,0);A.door();note('The doors only swing in.')}},
...MP.map(m=>({get x(){return m.x},get z(){return m.z},r:1.9,l:()=>'Talk to '+(m.known?m.short:m===MP[1]?'her':'him'),on:()=>S.mark!==m,f:()=>chat(m)})),{x:0,z:-3.5,r:1.8,l:()=>'Look at his stool',on:()=>S.ch2&&pl.z>-4,f:()=>note('Still warm. There\\'s a full glass sitting there. He never touched it.')}],
lob:[{x:0,z:4.9,r:1.6,l:()=>'Leave',f:()=>go('town',10.4,-3,-PI/2)},{x:-2.3,z:-2.5,r:1.8,l:()=>'Read the ledger',f:async()=>{cut(1);$('#g').classList.remove('cut');await say('','Abel Finch. R. Pell. Cobb. O. Laboux. All in the same handwriting.');await say('','The last name on the page is yours. It\\'s dated tomorrow.');cut(0)}},{x:-.6,z:-2.4,r:1.7,l:()=>'Ring the bell',f:()=>{A.t(1850,1.6,.2,'sine');A.t(3700,.8,.08,'sine');note(S.met?'Upstairs, a chair creaks. It\\'s him, listening.':'Nobody comes. Upstairs, something shifts its weight.')}},{x:-5.6,z:-2,r:1.8,l:()=>'Check the clock',f:()=>note('It\\'s ticking. The hands aren\\'t moving.')}],
room:[{x:-2,z:2.95,r:1.5,l:()=>'Go downstairs',f:()=>go('lob',4.95,2.9,.0)},{x:2.1,z:-1.7,r:2.6,l:()=>S.hc?'Tell him':'Talk to him',on:()=>S.met,f:report},{x:-2.3,z:-.9,r:1.7,l:()=>'Check the bed',f:()=>note('The sheets are turned down for you. There\\'s a dent in the pillow, and it\\'s still warm.')},{x:3.1,z:1.2,r:1.5,l:()=>'Look in the basin',f:()=>note('Water, gone pink. Three teeth at the bottom. They\\'re all molars.')}],
bsh:[{x:.2,z:3.9,r:1.6,l:()=>'Leave',f:()=>go('town',-10.4,-3,PI/2)},{x:0,z:-2.2,r:1.7,l:()=>S.hc?'Sit back down':'Get a haircut',f:haircut},{get x(){return osc.x},get z(){return osc.z},r:1.7,l:()=>'Talk to Oscar',f:oscTalk},{x:-3.7,z:.6,r:1.5,l:()=>'Look at the bench',f:()=>note('A dog bowl under the bench. It says Beau. It\\'s clean and empty.')}]};""")
# corner man and rider in ch2
r("drink();return}","drink();return}".replace("drink","drink")) if False else None
r("if(pl.z<-4.95&&pl.x>-3.4","if(!S.ch2&&pl.z<-4.95&&pl.x>-3.4")
r("on:()=>pl.z>-4,f:talkRider","on:()=>!S.ch2&&pl.z>-4,f:talkRider")
r("if(S.corner===2)cap('At the bar, a head is turning.')","if(S.corner===2)cap(S.ch2?'At the bar, an empty stool is turning.':'At the bar, a head is turning.')")
s=s.replace("Ten dollars slides down from the bar. Nobody looks up.","Ten dollars slides down the bar. Nobody looks up.")
r("if(S.money>=100&&!S.rich){S.rich=1;S.arrow=[0,2.45,-3.4];A.drone(.2)","if(!S.ch2&&S.money>=100&&!S.rich){S.rich=1;S.arrow=[0,2.45,-3.4];A.drone(.2)")
# ticks
r("scn==='town'?townTick(dt):salTick(dt)}","if(mode==='play'){if(S.ch2)S.arrow=ARR[scn]();if(scn==='town')townTick(dt);else if(scn==='sal')salTick(dt);else if(scn==='lob'&&pl.x>4.1&&pl.z<-3.5)go('room',-2,2.2,PI-.5).then(()=>{if(!S.met)meet()})}\nif(scn==='bsh')Object.assign(you,{x:pl.x,z:pl.z,yaw:pl.yaw,ph:pl.bob,walk:hypot(pl.x-(you._x??pl.x),pl.z-(you._z??pl.z))>.001?1:0,_x:pl.x,_z:pl.z})}")
r("[...Object.values(PE),S.mark])if(p)","[...Object.values(PE),osc,you])if(p)")
# ---------- drawing ----------
r("for(const k in PE)person(PE[k]);if(S.mark){person(S.mark);if(S.mark.star)draw(MS.cube,'white',mul(bodyM(S.mark).t,T(.09,.36,.13),RZ(.78),Sc(.05,.05,.015)),[1,.8,.3],.5)}person(rider)}",
"for(const k in PE){const p=PE[k];person(p);if(p.star)draw(MS.cube,'white',mul(bodyM(p).t,T(.09,.36,.13),RZ(.78),Sc(.05,.05,.015)),[1,.8,.3],.5)}person(rider)}")
r("\nelse{gl.uniform1f(U.sky,0);for(const[t,m]of SC.sal.g)","""
else if(scn!=='sal'){gl.uniform1f(U.sky,0);const all=()=>{for(const[t,m]of SC[scn].g)draw(m,t,ID,ONE,t==='sky'?.9:0)};all();if(scn==='room')person(rider);
if(scn==='bsh'){draw(MS.ball,'white',mul(T(0,2.66,-2.2),Sc(.14)),[1,.98,.85],1);person(osc);
/* a real mirror: the whole shop again, flipped through the glass */
const z=v=>-8.04-v,gz=cam.z;mir=[1,0,0,0,0,1,0,0,0,0,-1,0,0,0,-8.04,1];gl.uniform4fv(U.lp,li.flatMap(l=>[l[0],l[1],z(l[2]),l[3]]));gl.uniform1f(U.dark,dark*.86);cam.z=z(gz);const ox=osc.look;all();draw(MS.ball,'white',mul(T(0,2.66,-2.2),Sc(.14)),[1,.98,.85],1);person(osc);person(you);if(!rider.hide)person(rider);cam.z=gz;mir=null}}
else{gl.uniform1f(U.sky,0);for(const[t,m]of SC.sal.g)""")
r("\nelse{gl.uniform3f(U.a1,.62,.52,.35)","""
else if(scn!=='sal'){const k=S.quiet?.6:1,e={lob:[[.56,.44,.32],[.36,.27,.2],[.08,.055,.035],.04],room:[[.2,.13,.12],[.12,.07,.07],[.05,.02,.02],.05],bsh:[[.62,.7,.66],[.42,.45,.42],[.1,.12,.12],.02]}[scn];gl.uniform3fv(U.a1,e[0].map(v=>v*k));gl.uniform3fv(U.a2,e[1].map(v=>v*k));gl.uniform3f(U.mc,0,0,0);gl.uniform3f(U.md,0,1,0);gl.uniform3fv(U.fc,e[2]);gl.uniform1f(U.fd,e[3]);
if(scn==='lob')li.push([0,2.7,.6,6,1.7*fl,1.3*fl,.7*fl],[-1.6,2.3,-3,4,1.3,.95,.5],[5,5.6,-3,4.2,.9*fl,.25*fl,.2*fl],[-5,1.8,2,3,.5,.4,.25]);
if(scn==='room')li.push([-.2,1.7,-2.2,4.4,1.1,.34,.2],[-2.2,1.6,1.8,3.2,.35,.25,.2]);
if(scn==='bsh')li.push([0,2.5,-2.2,5.5,1.25*k,1.3*k,1.15*k],[-2.4,1.7,3.3,3.4,.9,.35,.22],[2.6,1.7,3.3,3.4,.9,.35,.22],[0,1.6,-1.2,2.6,.45*k,.5*k,.45*k])}
else{gl.uniform3f(U.a1,.62,.52,.35)""")
r("town?6:4,1.35*fl,1.08*fl,.62*fl]","town?6:4,1.35*fl*(S.lit??1),1.08*fl*(S.lit??1),.62*fl*(S.lit??1)]")
r("if(!town&&S.fill>.02)","if(!town&&!S.seat&&S.fill>.02)")
r("person(rider);if(cam.fov>20)","if(!(S.ch2&&rider.hide))person(rider);if(cam.fov>20)")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
