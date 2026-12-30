p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90])
    s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---------- table look ----------
cut("#tbl{position:absolute","@media(orientation:landscape){#mute","""#tbl{position:absolute;left:0;right:0;bottom:0;height:63%;background:#17261b radial-gradient(ellipse at 50% 40%,#2c4a33,#14221a 78%);border-top:6px solid #4a2c1a;box-shadow:inset 0 3px 0 #0008;padding:8px 12px 12px;display:flex;flex-direction:column;z-index:4}
#tbl .in{width:100%;max-width:560px;margin:0 auto;flex:1;display:flex;flex-direction:column;gap:6px;min-height:0}
#talk{font-size:18px;line-height:1.25;min-height:2.6em;margin:0;display:flex;align-items:center;font-style:italic}
.row{display:grid;grid-template-columns:86px minmax(0,1fr);gap:10px;align-items:center;background:#0b120d80;border:2px solid #0006;padding:6px 8px}
#r2{border-color:#e3c56699}
.sc{text-align:center;line-height:1}.sc span{display:block;font-size:15px;color:#d8cfb8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sc b{display:block;font-weight:400;font-size:clamp(44px,8vh,62px);line-height:1;min-height:1em;color:#fff}
.sc b.gold{color:var(--tallow)}.sc b.bust{color:#f0604d}
.hand{display:flex;height:clamp(66px,12vh,108px);padding-left:2px}
.card{height:100%;aspect-ratio:.7;flex:none;background:#efe5cc;color:#1a1010;border:2px solid #1a1010;border-radius:5px;font-size:clamp(24px,4.2vh,36px);line-height:.95;padding:4px 6px;position:relative;box-shadow:-3px 3px 0 #0007;animation:deal .22s}
.hand .card+.card{margin-left:calc(var(--lap,0px) + 6px)}
.card.r{color:#a3211a}.card span{position:absolute;right:5px;bottom:4px;font-size:1.35em;line-height:.9}
.card.back{background:#5d1512 repeating-linear-gradient(45deg,#0000 0 5px,#efe6d233 5px 7px)}
.card.sly{outline:3px solid var(--tallow)}
@keyframes deal{from{transform:translate(40px,-40px) rotate(20deg);opacity:0}}
#mid{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:17px;min-height:30px}
#mid b{font-weight:400;color:var(--tallow);font-size:23px}
.sus{display:flex;gap:4px;align-items:center}.sus svg{width:24px;height:16px}
#btns{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:7px;margin-top:auto}
#btns>*{grid-column:span 3}#btns.n5>:nth-child(-n+3){grid-column:span 2}#btns.n3>:nth-child(3),#btns.n1>*,#btns .step{grid-column:1/-1}
#btns button{line-height:1.1;font-size:20px;min-height:50px;padding:6px 8px}
#btns button.sink{background:#7d1a14}
#btns small{display:block;font-size:14px;color:#d8cfb8}
.step{display:grid;grid-template-columns:64px minmax(0,1fr) 64px 76px;gap:7px;align-items:center;text-align:center}
.step b{font-weight:400;font-size:34px;line-height:1;color:var(--tallow)}.step b small{font-size:14px}#btns .step button{font-size:26px}#btns .step button:last-child{font-size:18px}
#mg{position:absolute;inset:0;background:#000d;z-index:6;display:flex;align-items:center;justify-content:center;touch-action:none}
#mg canvas{border:4px solid var(--ink);background:#000;touch-action:none;display:block}
#roll{position:absolute;inset:0;background:#000c;z-index:7;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center;padding:16px;font-size:20px}
#roll svg{width:170px;height:170px}
#lab{flex:1;position:relative;min-height:96px}
#lab .m{position:absolute;top:0;width:var(--w,68px);height:calc(var(--w,68px)*1.42);opacity:1;padding:0;min-height:0;border:2px solid #1a1010;transition:left var(--d,.4s),top .15s;font-size:44px}
@media(orientation:landscape){#tbl{left:auto;width:min(52%,540px);height:100%;border-top:0;border-left:6px solid #4a2c1a}}
""")
cut("@media(max-height:440px){#talk","</style>\n<div id=\"tbl\"","""@media(max-height:440px){#talk{font-size:16px;min-height:1.3em}.hand{height:62px}.sc b{font-size:40px}.row{padding:3px 8px}#mid{min-height:24px;font-size:15px}#btns button{min-height:44px;padding:4px 8px;font-size:17px}#btns button small{display:none}#tbl{padding-top:6px}#dlg p{min-height:1.4em}#dlg div{grid-template-columns:1fr 1fr}}
#lab .m,#lab .m:disabled{color:#1a1010;background-color:#e9dfc6}#lab .m.r{color:#a3211a}#lab .m.back,#lab .m.back:disabled{background-color:#5d1512}
#lab .big{height:min(100%,150px);aspect-ratio:.7;margin:auto}#lab .big .card{font-size:44px}
""")
cut('<div class="who"><span id="n1">','<div id="lab" hidden>','''<div class="row" id="r1"><div class="sc"><span id="n1"></span><b id="t1"></b></div><div class="hand" id="h1"></div></div>
<div id="mid"></div>
<div class="row" id="r2"><div class="sc"><span id="n2">You</span><b id="t2"></b></div><div class="hand" id="h2"></div></div>
''')
r('<button id="wipe" hidden>','<button id="cont" hidden>Continue from the hotel</button><button id="wipe" hidden>')
r(".scr #wipe{",".scr #cont{font-size:19px;margin-top:10px;background:#3a1311}.scr #wipe{")
# hands and hud
cut("function hands(){","const talk=(t,f)","""function hands(){[[H1,'#h1','#t1'],[H2,'#h2','#t2']].forEach(([h,a,t],k)=>{const e=$(a);if(h.length<nd[k])e.innerHTML='';for(let i=e.children.length;i<h.length;i++)e.insertAdjacentHTML('beforeend',ch(h[i]));nd[k]=h.length;const w=e.clientHeight*.7,n=h.length;e.style.setProperty('--lap',n>1?min(0,(e.clientWidth-8-w)/(n-1)-w-6)+'px':'0px');const v=val(h),q=$(t);q.textContent=n?v:'';q.className=v>21?'bust':v===21?'gold':'';q.setAttribute('aria-label',v>21?v+', bust':v)})}
const eyeI=o=>o?'<svg viewBox="0 0 24 16"><path d="M1 8Q12-3 23 8Q12 19 1 8Z" fill="#efe6d2"/><circle cx="12" cy="8" r="4.6" fill="#a3211a"/><circle cx="12" cy="8" r="2.1"/></svg>':'<svg viewBox="0 0 24 16"><path d="M1 7Q12 16 23 7" fill="none" stroke="#efe6d2" stroke-opacity=".5" stroke-width="2"/></svg>';
function mkHud(m){$('#n1').textContent=m.short||m.name;$('#n2').textContent='You';$('#mid').innerHTML=`<span>Bet <b>$${S.bet||0}</b></span><span>${m.short||m.name} has <b>$${m.left}</b></span><span class="sus" role="img" aria-label="Suspicion ${m.sus} of 4">${[0,1,2,3].map(i=>eyeI(i<m.sus)).join('')}</span>`;hud()}
""")
r("const b=$('#btns');b.innerHTML='';list.forEach","const b=$('#btns');b.innerHTML='';b.className='n'+list.length;list.forEach")
r("const seat={x:2.6","""/* bet picker: raise or lower before the deal */
function betting(m){return new Promise(r=>{const b=$('#btns');b.className='';const top=min(S.money,m.left),lo=min(5,top);S.wager=clamp(S.wager||m.bet,lo,top);b.innerHTML=`<div class="step"><button id="bd" aria-label="Lower the bet">-</button><b></b><button id="bu" aria-label="Raise the bet">+</button><button id="bm">Max</button></div><button id="bg">Deal</button><button id="bx">Get up</button>`;
const sh=()=>{b.querySelector('b').innerHTML=`$${S.wager}<small>${S.wager>m.bet?'Big bet. They\\'ll watch your hands.':'on this hand'}</small>`;$('#bd').disabled=S.wager<=lo;$('#bu').disabled=$('#bm').disabled=S.wager>=top};sh();
const go=k=>{b.innerHTML='';r(k)},st=d=>{S.wager=clamp(S.wager+d,lo,top);A.t(d>0?900:600,.06,.1,'square');sh()};$('#bd').onclick=()=>st(S.wager%5?-(S.wager%5):-5);$('#bu').onclick=()=>st(5-S.wager%5);$('#bm').onclick=()=>st(999);$('#bg').onclick=()=>go('deal');$('#bx').onclick=()=>go('up')})}
const seat={x:2.6""")
r("sy:-.54}","sy:-.6}")
# table flow with real customers
cut("while(1){if(!S.mark){const d=MK","if(!S.sat)","""while(1){el('#tbl',1);el('#r1',1);el('#r2',1);el('#lab',0);H1=[];H2=[];S.bet=0;hands();if(!S.mark){el('#tbl',0);const m=S.mark=MP[S.mi++%MP.length];Object.assign(m,{x:4.6,z:-.4,pose:'stand',left:m.wal,sus:0,hands:0,known:1,stare:1,look:null});A.step();await walkP(m,[[3.4,-.3],[2.6,.2]],1.7);Object.assign(m,{yaw:0,pose:'sit',x:2.6,z:.52});el('#tbl',1);mkHud(m);talk(m.hi,VOm(m))}else{mkHud(S.mark);talk('Back again? Deal.')}
""")
r("const k=await choose([['deal','Deal a hand',`$${min(m.bet,m.left,S.money)} bet`],['up','Get up from the table']]);if(k==='up')","const k=await betting(m);if(k==='up')")
r("await walkP(m,[[3.6,-.4],[4.4,1.6]],1.9);S.mark=null}}","await walkP(m,[[3.6,-.4],[4.4,1.6]],1.9);goHome(m);S.mark=null}}")
r("async function hand(m){S.bet=min(m.bet,m.left,S.money);","async function hand(m){S.bet=min(S.wager,m.left,S.money);let raised=0;")
r("[['hit','Hit them','Deal it straight'],['sink','Sink them','Slip a bad card'],thr(m)]","[['hit','Hit them','Deal it straight'],['sink','Cheat','Slip them a bad card'],thr(m)]")
r("const k=await choose([['hit','Hit'],['stand','Stand'],['sink','Sink them','Slip yourself the card'],thr(m)]);","const up=min(S.bet*2,S.money,m.left),k=await choose([['hit','Hit'],['stand','Stand'],['raise',raised?'Raised':'Raise',up>S.bet&&!raised?`to $${up}`:'',raised||up<=S.bet],['sink','Cheat','Slip yourself the card'],thr(m)]);\nif(k==='raise'){raised=1;await wait(.3);const v=val(H1);if(v<19&&v<val(H2)&&random()<.4)return pay(m,1,'Too rich for me. Take it.');S.bet=up;A.cash();mkHud(m);talk(pick(['I\\'ll see that.','You\\'re bluffing. Fine.','Alright. Your funeral.']),VOm(m));continue}")
# ---------- the cheats ----------
cut("/* sleeve minigame","/* ============ lessons","""/* ---- five ways to cheat, each with its own look ---- */
let MG=null;
const mgFit=()=>{const k=min(innerWidth*.94/300,innerHeight*.86/400);$('#mgc').style.width=300*k+'px';$('#mgc').style.height=400*k+'px';MG.k=k},shuf=a=>a.map(v=>[random(),v]).sort((a,b)=>a[0]-b[0]).map(v=>v[1]);
function sink(m,type){return new Promise(res=>{if(!S.mgq)S.mgq=['sleeve',...shuf(['stare','throat','pulse','dark'])];if(!S.mgq.length)S.mgq=shuf(['sleeve','stare','throat','pulse','dark']);type=type||S.mgq.shift();MG={type,m,res,t:0,left:16,x:150,y:368,inv:1,hit:0,msg:'',mt:0,go:0,tap:0};MT[type].init(MG,m);el('#mg',1);mgFit()})}
const mgEnd=r=>{const g=MG;MG=null;el('#mg',0);if(r==='ok')A.t(500,.15,.15,'triangle',900);g.res(r)};
function mgHit(g){const m=g.m;A.buzz();g.hit=.8;g.inv=1.1;g.drag=null;m.sus++;m.nick=1;mkHud(m);navigator.vibrate&&navigator.vibrate(60);const c=clamp(.05+.06*m.sus+.05*m.sharp-.04*S.sleight+.02*max(0,(S.bet-m.bet)/5),.03,.8);if(m.sus>=4||random()<c){mgEnd('caught');return 1}g.msg=pick(['They looked down.','A chair creaks.','They felt that.'])+` Suspicion ${m.sus} of 4.`;g.mt=1.5;return 0}
const txt=(x,t,y,fg='#fff',bg='#000c')=>{x.textAlign='center';x.font='17px "IM Fell English",Georgia,serif';t.split('|').forEach((l,i)=>{const w=x.measureText(l).width+16;x.fillStyle=bg;x.fillRect(150-w/2,y+i*22,w,22);x.fillStyle=fg;x.fillText(l,150,y+16+i*22)})};
const mcard=(x,X,Y,k=1,a=0)=>{x.save();x.translate(X,Y);x.rotate(a);x.scale(k,k);x.fillStyle='#fffaf0';x.fillRect(-9,-12,18,24);x.strokeStyle='#e3c566';x.lineWidth=2;x.strokeRect(-9,-12,18,24);x.fillStyle='#a3211a';x.font='bold 15px Georgia';x.textAlign='center';x.fillText('♥',0,6);x.restore()};
const steer=(g,dt)=>{const v=130*dt;let k=0;if(K.ArrowLeft||K.KeyA){g.x-=v;k=1}if(K.ArrowRight||K.KeyD){g.x+=v;k=1}if(K.ArrowUp||K.KeyW){g.y-=v;k=1}if(K.ArrowDown||K.KeyS){g.y+=v;k=1}if(k||g.drag)g.go=1};
const slot=(x,c)=>{x.fillStyle=c;x.fillRect(90,0,120,34);x.strokeStyle='#efe6d2';x.lineWidth=2;x.setLineDash([5,4]);x.strokeRect(139,4,22,28);x.setLineDash([]);x.fillStyle='#2a1c18';x.fillRect(110,384,80,16);x.fillStyle='#d9cfb4';x.fillRect(106,380,88,7)};
const gates=dk=>({say:dk?'The candle\\'s almost out.|Drag the card up. Mind the spiders.':'Drag the card up to the slot.|Don\\'t touch anything.',
init(g,m){g.bars=[312,232,152].map((y,i)=>({y,p:R(0,6),s:(.5+.18*m.sharp-.05*S.sleight)*(i%2?-1:1)*(dk?.6:1),w:max(62,78-m.sharp*4+S.sleight*4)+(dk?12:0)}));g.eyes=[272,192,112].flatMap((y,i)=>Array.from({length:i===1||m.sharp>2?2:1},(_,k)=>({y,x:R(20,280)+k*140,v:(46+m.sharp*13-S.sleight*5)*(i%2?-1:1)*(dk?.75:1),r:dk?8:9})))},
tick(g,dt,x){steer(g,dt);if(g.go){g.t+=dt;g.left-=dt}g.x=clamp(g.x,14,286);g.y=clamp(g.y,30,374);const cw=7,c=10;let hit=0;for(const b of g.bars){b.g=150+sin(g.t*b.s*1.7+b.p)*88;if(abs(g.y-b.y)<c+8&&(g.x-cw<b.g-b.w/2||g.x+cw>b.g+b.w/2))hit=1}
for(const e of g.eyes){if(g.go)e.x+=e.v*dt;if(e.x>312)e.x=-12;if(e.x<-12)e.x=312;if(hypot(max(0,abs(e.x-g.x)-cw),max(0,abs(e.y-g.y)-c))<e.r-1)hit=1}
x.fillStyle=dk?'#3a2412':'#000';x.fillRect(0,0,300,400);if(dk){x.fillStyle='#0003';for(let i=0;i<10;i++)x.fillRect(0,i*40+9,300,3)}slot(x,'#24402b');
for(const b of g.bars)for(const[a,w]of[[0,b.g-b.w/2],[b.g+b.w/2,300-b.g-b.w/2]]){x.fillStyle=dk?'#7a4d26':'#7c1d17';x.fillRect(a,b.y-8,w,16);x.fillStyle=dk?'#b07a42':'#efe6d2';x.fillRect(a,b.y-8,w,2);if(!dk)x.fillRect(a,b.y+6,w,2);x.fillRect(a?a:a+w-3,b.y-8,3,16);x.fillStyle=dk?'#4a2c14':'#3d0d0a';for(let i=a+8;i<a+w-6;i+=13)x.fillRect(i,b.y-2,dk?10:7,dk?1:3)}
for(const e of g.eyes){if(dk){x.strokeStyle='#0a0504';x.lineWidth=2;for(let i=0;i<8;i++){const s=i<4?-1:1,k=i%4,q=sin(g.t*16+i)*2;x.beginPath();x.moveTo(e.x,e.y);x.lineTo(e.x+s*8,e.y-8+k*5+q);x.lineTo(e.x+s*14,e.y-4+k*5+q);x.stroke()}x.fillStyle='#0a0504';x.beginPath();x.ellipse(e.x,e.y,8,6,0,0,7);x.fill();x.fillStyle='#e0402c';x.fillRect(e.x-3,e.y-3,2,2);x.fillRect(e.x+1,e.y-3,2,2)}
else{x.fillStyle='#efe6d2';x.beginPath();x.ellipse(e.x,e.y,13,8.5,0,0,7);x.fill();const d=norm([g.x-e.x,g.y-e.y,0]);x.fillStyle='#8a1a14';x.beginPath();x.arc(e.x+d[0]*5,e.y+d[1]*3,5,0,7);x.fill();x.fillStyle='#000';x.beginPath();x.arc(e.x+d[0]*5.5,e.y+d[1]*3.3,2.6,0,7);x.fill()}}
if(g.inv<=0||floor(g.t*14)%2||!g.go)mcard(x,g.x,g.y);
if(dk){const f=g.go?92+(calm?0:sin(tm*13)*4+sin(tm*7)*5):190,q=x.createRadialGradient(g.x,g.y,f*.25,g.x,g.y,f);q.addColorStop(0,'rgba(255,170,60,.12)');q.addColorStop(.55,'rgba(20,8,0,.45)');q.addColorStop(1,'rgba(6,2,0,.985)');x.fillStyle=q;x.fillRect(0,0,300,400)}
if(g.go&&hit&&g.inv<=0){g.x=150;g.y=368;if(mgHit(g))return}if(g.y<36&&abs(g.x-150)<22)return mgEnd('ok')}});
const MT={sleeve:gates(0),dark:gates(1),
/* hold still while it looks */
stare:{say:'Hold anywhere to slide the card.|Let go when the eye opens.',init(g){g.p=0;g.ph=0;g.et=1.1;g.lid=0;g.gr=0},tick(g,dt,x){const m=g.m,h=!!(g.drag||K.Space||K.ArrowRight||K.KeyD);if(h)g.go=1;if(g.go){g.t+=dt;g.left-=dt;g.et-=dt;if(g.et<=0){g.ph=(g.ph+1)%3;g.et=g.ph===0?R(.8,1.9):g.ph===1?max(.26,.46-.04*m.sharp+.02*S.sleight):R(.7,1.3);if(g.ph===2)A.t(130,.25,.25,'sawtooth',90)}
if(h&&g.ph!==2)g.p+=dt/(4.6-.25*S.sleight);if(h&&g.ph===2){g.gr+=dt}else g.gr=0}
g.lid+=((g.ph===2?1:g.ph===1?.16+(calm?0:sin(g.t*60)*.05):0)-g.lid)*min(1,dt*18);
x.fillStyle='#cbb68a';x.fillRect(0,0,300,400);x.strokeStyle='rgba(60,30,12,.28)';x.lineWidth=1;for(let i=0;i<34;i++){x.beginPath();x.moveTo(0,i*12+((i*31)%7));x.lineTo(300,i*12-6+((i*17)%9));x.stroke()}
const L=g.lid,c=[150,150];x.fillStyle='#8d7a56';x.beginPath();x.ellipse(...c,132,92,0,0,7);x.fill();x.strokeStyle='#2a160c';for(let i=0;i<40;i++){const a=i/40*PI*2;x.lineWidth=1.5;x.beginPath();x.moveTo(150+cos(a)*118,150+sin(a)*76);x.lineTo(150+cos(a)*138,150+sin(a)*(96+(i%3)*5));x.stroke()}
x.save();x.beginPath();x.moveTo(38,152);x.quadraticCurveTo(150,152-124*L,262,152);x.quadraticCurveTo(150,152+104*L,38,152);x.closePath();x.fillStyle='#f3ead2';x.fill();x.clip();const lx=150+(lerp(50,250,g.p)-150)*.22;x.fillStyle='#7a2016';x.beginPath();x.arc(lx,160,40,0,7);x.fill();x.strokeStyle='#30100a';for(let i=0;i<26;i++){const a=i/26*2*PI;x.beginPath();x.moveTo(lx+cos(a)*18,160+sin(a)*18);x.lineTo(lx+cos(a)*38,160+sin(a)*38);x.stroke()}x.fillStyle='#0a0504';x.beginPath();x.arc(lx,160,19,0,7);x.fill();x.fillStyle='#fff';x.fillRect(lx-10,146,6,6);x.strokeStyle='rgba(160,30,20,.7)';for(let i=0;i<9;i++){x.beginPath();x.moveTo(i%2?40:260,140+i*4);x.lineTo(i%2?80+i*3:220-i*3,146+i*3);x.stroke()}x.restore();
x.strokeStyle='#1c0d06';x.lineWidth=5;x.beginPath();x.moveTo(36,152);x.quadraticCurveTo(150,152-124*L,264,152);x.stroke();x.lineWidth=3;x.beginPath();x.moveTo(36,152);x.quadraticCurveTo(150,152+104*L,264,152);x.stroke();
x.fillStyle='#2f4a35';x.fillRect(0,300,300,100);x.fillStyle='#1b2c20';x.fillRect(30,330,240,12);x.strokeStyle='#efe6d2';x.setLineDash([5,4]);x.lineWidth=2;x.strokeRect(235,306,34,46);x.setLineDash([]);mcard(x,lerp(48,252,g.p),329,1.6,h&&g.ph!==2?.12:0);
if(g.gr>.17&&g.inv<=0){g.p=max(0,g.p-.18);if(mgHit(g))return}if(g.p>=1)return mgEnd('ok')}},
/* steady hand down a gullet, only upward */
throat:{say:'Drag the card up the throat.|Don\\'t touch the sides.',init(g,m){g.a=R(0,6);g.b=R(0,6);g.y=372;g.cx=y=>150+clamp((372-y)/70)*(56*sin(y*.021+g.a)+20*sin(y*.048+g.b));g.hw=y=>28-m.sharp*1.5+S.sleight*1.3+(calm?0:4*sin(y*.03+g.t*2.4))+max(0,y-340)*.9;g.px=150;g.py=372},
tick(g,dt,x){steer(g,dt);if(g.go){g.t+=dt;g.left-=dt}g.y=clamp(g.y,16,378);let hit=0;for(let i=1;i<=6;i++){const y=lerp(g.py,g.y,i/6),X=lerp(g.px,g.x,i/6);if(abs(X-g.cx(y))+7>g.hw(y)){hit=1;break}}
x.fillStyle='#8c3a33';x.fillRect(0,0,300,400);for(let y=0;y<400;y+=4){const c=g.cx(y),w=g.hw(y),k=.5+.5*sin(y*.16+(calm?0:g.t*2));x.fillStyle=`rgb(${130+k*46},${46+k*20},${42+k*16})`;x.fillRect(0,y,300,4);x.fillStyle='#5a1512';x.fillRect(c-w-9,y,w*2+18,4);x.fillStyle='#140304';x.fillRect(c-w,y,w*2,4)}
x.fillStyle='#e9dcb4';for(let y=24;y<350;y+=24)for(const s of[-1,1]){const c=g.cx(y),w=g.hw(y);x.beginPath();x.moveTo(c+s*(w+5),y-6);x.lineTo(c+s*(w-4),y);x.lineTo(c+s*(w+5),y+6);x.fill()}
x.fillStyle='#e3c566';x.globalAlpha=.5+.3*sin(tm*5);x.beginPath();x.ellipse(g.cx(14),10,g.hw(14),12,0,0,7);x.fill();x.globalAlpha=1;if(g.inv<=0||floor(g.t*14)%2||!g.go)mcard(x,g.x,g.y,.72);
if(g.go&&hit&&g.inv<=0){g.y=min(372,g.y+55);g.x=g.cx(g.y);if(mgHit(g))return}else if(hit&&g.inv>0)g.x=clamp(g.x,g.cx(g.y)-g.hw(g.y)+8,g.cx(g.y)+g.hw(g.y)-8);g.px=g.x;g.py=g.y;if(g.y<22)return mgEnd('ok')}},
/* move on the heartbeat */
pulse:{say:'Move on the heartbeat.|Tap when the ring closes. Five times.',init(g){g.n=0;g.u=0;g.bt=0;g.fl=0},tick(g,dt,x){const m=g.m,per=max(.6,1.2-.05*m.sharp-.07*g.n+.02*S.sleight),win=.14+.012*S.sleight;if(g.tap&&!g.go){g.go=1;g.tap=0}if(g.go){g.t+=dt;g.left-=dt*.7;const o=g.u;g.u+=dt/per;if(o<1&&g.u>=1){A.t(64,.16,.6,'sine',38);g.bt=1}}g.bt=max(0,g.bt-dt*4);g.fl=max(0,g.fl-dt*3);let bad=0;if(g.go){if(g.tap){if(abs(g.u-1)*per<win){g.n++;g.fl=1;g.u=0;A.card()}else if(g.u>.3){bad=1;g.u=0}}else if(g.u>1+win/per){bad=1;g.u=0}}g.tap=0;
x.fillStyle='#d5dcd2';x.fillRect(0,0,300,400);x.strokeStyle='rgba(30,110,110,.22)';x.lineWidth=1;for(let i=0;i<20;i++){x.beginPath();x.moveTo(i*16,0);x.lineTo(i*16,400);x.moveTo(0,i*21);x.lineTo(300,i*21);x.stroke()}
const k=1+g.bt*.16;x.save();x.translate(150,170);x.scale(k,k);x.fillStyle='#8f1d18';x.beginPath();x.moveTo(-4,44);x.bezierCurveTo(-60,8,-44,-40,-10,-26);x.bezierCurveTo(6,-46,46,-34,38,2);x.bezierCurveTo(34,24,14,38,-4,44);x.fill();x.strokeStyle='#4a0c0a';x.lineWidth=7;x.beginPath();x.moveTo(-6,-24);x.quadraticCurveTo(-8,-46,12,-50);x.moveTo(10,-28);x.lineTo(20,-52);x.stroke();x.lineWidth=2;x.strokeStyle='#1d3c5e';for(const q of[[-28,-14,-10,20],[10,-20,4,24],[24,-10,8,30]]){x.beginPath();x.moveTo(q[0],q[1]);x.quadraticCurveTo(q[0]+8,q[3]-12,q[2],q[3]);x.stroke()}x.restore();
x.strokeStyle='#17302f';x.lineWidth=3;x.beginPath();x.arc(150,170,66,0,7);x.stroke();if(g.go){x.strokeStyle=abs(g.u-1)*per<win?'#a3211a':'#17302f';x.lineWidth=5;x.beginPath();x.arc(150,170,66+max(0,1-g.u)*84,0,7);x.stroke()}
x.strokeStyle='#17302f';x.lineWidth=2;x.beginPath();for(let i=0;i<=300;i+=3){const q=((i/300*2-g.t*1.1)%1+1)%1,v=q>.46&&q<.5?-30:q>=.5&&q<.54?20:q>.3&&q<.36?-6:0;x[i?'lineTo':'moveTo'](i,300+v)}x.stroke();for(let i=0;i<5;i++){x.strokeStyle='#17302f';x.strokeRect(72+i*33,336,20,28);if(i<g.n)mcard(x,82+i*33,350,1)}if(g.fl){x.fillStyle=`rgba(227,197,102,${g.fl*.35})`;x.fillRect(0,0,300,400)}
if(bad&&mgHit(g))return;if(g.n>=5)return mgEnd('ok')}}};
function mgTick(dt){const g=MG,x=$('#mgc').getContext('2d');g.inv-=dt;g.mt-=dt;MT[g.type].tick(g,dt,x);if(MG!==g)return;if(g.hit>0){x.fillStyle=`rgba(163,33,26,${g.hit})`;x.fillRect(0,0,300,400);g.hit-=dt*2}x.fillStyle='#e3c566';x.fillRect(0,396,300*clamp(g.left/16),4);if(g.mt>0)txt(x,g.msg,48);else if(!g.go)txt(x,MT[g.type].say,g.type==='pulse'?52:g.type==='stare'?34:58);
if(g.left<=0){g.m.sus=min(3,g.m.sus+1);g.m.nick=1;mkHud(g.m);mgEnd('slow')}}
$('#mg').addEventListener('pointerdown',e=>{if(MG){MG.drag=[e.clientX,e.clientY];MG.tap=1;try{$('#mg').setPointerCapture(e.pointerId)}catch(_){}}});
$('#mg').addEventListener('pointermove',e=>{if(MG&&MG.drag){MG.x+=(e.clientX-MG.drag[0])/MG.k;MG.y+=(e.clientY-MG.drag[1])/MG.k;MG.drag=[e.clientX,e.clientY]}});
for(const n of['pointerup','pointercancel'])$('#mg').addEventListener(n,()=>{if(MG)MG.drag=null});

""")
r("if(MG){const k=min(innerWidth*.94/300,innerHeight*.86/400);$('#mgc').style.width=300*k+'px';$('#mgc').style.height=400*k+'px';MG.k=k}","if(MG)mgFit()")
r("if(e.repeat)return;if(dl&&","if(e.repeat)return;if(MG){if(/Space|Enter/.test(e.code))MG.tap=1;return}if(dl&&")
# lessons UI
r("for(const i of['#h1','#h2'])el(i,0)","for(const i of['#r1','#r2'])el(i,0)")
r("for(const i of['#n1','#t1','#n2','#t2'])$(i).textContent='';\nconst st=()=>{$('#n1').innerHTML=`<b>${p.name}</b>`;hud()}","const st=()=>{$('#mid').innerHTML=`<b>${p.name}</b><span>Sleight ${S.sleight}, Social ${S.social}</span>`;hud()}")
r("$('#n2').innerHTML='<b>You</b>';","")
r("""L.innerHTML='<div class="card back" style="height:97px;margin:auto;width:68px"></div>'""","""L.innerHTML='<div class="big"><div class="card back"></div></div>'""")
r("""`<div style="height:97px;width:68px;margin:auto">${ch(real)}</div>`""","""`<div class="big">${ch(real)}</div>`""")
r("cw=max(56,min(100,W/3.6,L.clientHeight/1.5))","cw=max(56,min(112,W/3.6,L.clientHeight/1.5))");r("max(56,min(100,L.clientWidth","max(56,min(112,L.clientWidth")
open(p,'w').write(s)
