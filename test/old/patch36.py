p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("if(joy){jx+=joy.dx;jy-=joy.dy}","if(joy){jx+=joy.dx;jy-=joy.dy}jx+=PAD.mx;jy-=PAD.my;")
r("if(k||g.drag)g.go=1};","if(PAD.mx||PAD.my){g.x+=v*PAD.mx;g.y+=v*PAD.my;k=1}if(k||g.drag)g.go=1};")
r("+(touch?'':' (E)')","+(PAD.on?' (A)':touch?'':' (E)')")
r("addEventListener('pointerdown',()=>{if(mode==='title')A.init()});","for(const n of['pointerdown','keydown'])addEventListener(n,()=>A.init(),true);/* browsers only allow sound after a tap or a key, never after a controller button */")
r("function loop(t){const dt=min(.08,(t-last)/1000||0);last=t;if(!window.HOLD){","function loop(t){const dt=min(.08,(t-last)/1000||0);last=t;if(!window.HOLD){padTick(dt);")
r("/* ---- the menu, and skipping ahead while we're testing ---- */","""/* ---- an Xbox controller (or anything the browser calls a standard gamepad) ----
   sticks walk and look, A uses and picks, B turns you around, Start is the menu, View is sound */
const PAD={on:0,mx:0,my:0,was:[],seen:0,no:0,f:null,rep:0,gp:null};
const HOW=$('#how').textContent,padBtns=()=>{const q=dl?(dl.done&&dl.opts?['#dlg']:[]):['#pause','#demo','#over','#title','#tbl'].filter(i=>!$(i).hidden).slice(0,1);if(!q.length)return[];
return[...$(q[0]).querySelectorAll('button'),...(q[0]==='#tbl'?[$('#quit')]:[])].filter(b=>!b.disabled&&b.getClientRects().length)};
function padFocus(b){if(PAD.f===b)return;if(PAD.f)PAD.f.classList.remove('pf');PAD.f=b;if(b){b.classList.add('pf');b.focus({preventScroll:true});b.scrollIntoView({block:'nearest'})}}
/* step to the nearest button in the direction you pushed */
function padMove(L,x,y){const a=PAD.f.getBoundingClientRect(),ax=a.left+a.width/2,ay=a.top+a.height/2;let best=null,bd=1e9;for(const b of L){if(b===PAD.f)continue;const c=b.getBoundingClientRect(),dx=c.left+c.width/2-ax,dy=c.top+c.height/2-ay,al=dx*x+dy*y;if(al<6)continue;const gap=x?max(0,max(c.top-a.bottom,a.top-c.bottom)):max(0,max(c.left-a.right,a.left-c.right)),d=al+gap*4+abs(x?dy:dx)*.3;if(d<bd){bd=d;best=b}}if(best){padFocus(best);A.card()}}
function rumble(ms,hi,lo){const v=PAD.on&&!calm&&PAD.gp&&PAD.gp.vibrationActuator;if(v&&v.playEffect)try{Promise.resolve(v.playEffect('dual-rumble',{duration:ms,strongMagnitude:min(1,hi),weakMagnitude:min(1,lo)})).catch(()=>{})}catch(e){}}
function padSay(){$('#padst').textContent=PAD.no?'This app is keeping controllers out. Try opening the game in Chrome, Edge or Safari.':PAD.gp?'Controller connected.':'No controller yet. Pair it, then press any button on it.';$('#how').textContent=PAD.on?'Left stick walks, right stick looks, A to use.'+(A.c&&A.c.state==='running'?'':' Tap the screen once for sound.'):HOW}
function padOn(v){if(PAD.on===v)return;PAD.on=v;if(!v){padFocus(null);PAD.mx=PAD.my=0}padSay()}
for(const n of['pointerdown','keydown'])addEventListener(n,()=>padOn(0));
addEventListener('gamepaddisconnected',()=>{padOn(0);PAD.gp=null;PAD.was=[];K.Space=0;padSay();if(mode==='play'){openMenu()}});
function padTick(dt){let G;try{G=navigator.getGamepads?navigator.getGamepads():[]}catch(e){if(!PAD.no){PAD.no=1;padSay()}return}
let g=null;for(const q of G)if(q&&q.connected!==false&&q.buttons.length>9&&(!g||q.mapping==='standard'&&g.mapping!=='standard'))g=q;
if(!!g!==!!PAD.gp){PAD.gp=g;padSay()}PAD.gp=g;if(!g)return;
const dz=(x,y)=>{const l=hypot(x,y);if(l<.17)return[0,0];const k=min(1,(l-.17)/.78)/l;return[x*k,y*k]},b=g.buttons.map(q=>q.pressed||q.value>.4),hit=i=>b[i]&&!PAD.was[i],[lx,ly]=dz(g.axes[0]||0,g.axes[1]||0),[rx,ry]=dz(g.axes[2]||0,g.axes[3]||0);
if(b.some((q,i)=>q&&!PAD.was[i])||lx||ly||rx||ry){if(!PAD.on){padOn(1);if(mode==='play'&&!(A.c&&A.c.state==='running'))cap('Tap the screen once to turn the sound on.',0,5)}}
const dx=(b[15]?1:0)-(b[14]?1:0),dy=(b[13]?1:0)-(b[12]?1:0);PAD.mx=PAD.on?clamp(lx+dx,-1,1):0;PAD.my=PAD.on?clamp(ly+dy,-1,1):0;
if(PAD.on){if(hit(8))$('#mute').click();
if(MG){if(hit(0)||hit(7))MG.tap=1;K.Space=b[0]||b[7]?1:0}else{if(PAD.was[0]||PAD.was[7])K.Space=0;
if(mode==='play'&&!dl){padFocus(null);const c=v=>v*(.35+.65*abs(v));pl.yaw-=c(rx)*dt*2.9;pl.pitch=clamp(pl.pitch-c(ry)*dt*1.9,-1.1,1.1);if(hit(0)||hit(2)||hit(7))useIt();else if(hit(1)&&!PAD.sp){PAD.sp=1;const r0=run;let u=0;tween(.26,t=>{if(run===r0&&mode==='play')pl.yaw+=PI*(t-u);u=t}).then(()=>PAD.sp=0);setTimeout(()=>PAD.sp=0,700)}else if(hit(9)&&!S.demo)openMenu()}
else{const L=padBtns(),st=PAD.seen;if(L.length){if(!L.includes(PAD.f)||!PAD.f.isConnected)padFocus(L.find(q=>q.id==='mback')||L.find(q=>q.id==='go')||L.find(q=>q.id==='again')||(L[0].className==='pk'?L[1]:L[0]));
const x=abs(PAD.mx)>.55&&abs(PAD.mx)>=abs(PAD.my)?sign(PAD.mx):0,y=!x&&abs(PAD.my)>.55?sign(PAD.my):0;if(x||y){if((PAD.rep-=dt)<=0){PAD.rep=PAD.held?.13:.34;PAD.held=1;padMove(L,x,y)}}else{PAD.rep=0;PAD.held=0}
if(hit(0)){const q=PAD.f;padFocus(null);q.click()}else if(hit(1)){const q=!$('#pause').hidden?(mWas==='play'?$('#mback'):null):!$('#demo').hidden?$('#dback'):!$('#over').hidden?$('#home'):null;if(q){padFocus(null);q.click()}else if(mode==='menu'){padFocus(null);shutMenu();toTitle()}}else if(hit(9)&&mode==='menu'&&mWas==='play'){padFocus(null);shutMenu()}}
else{padFocus(null);if(dl&&(hit(0)||hit(1)||hit(7)))dlgTap()}}}}
PAD.was=b}
/* ---- the menu, and skipping ahead while we're testing ---- */""")
r('<h2>For testing</h2>','<h2>Controller</h2><p id="padst" style="margin:0">No controller yet. Pair it, then press any button on it.</p><p style="margin:4px 0 0;font-size:17px;color:#cbbfa6">Left stick walks. Right stick looks. A uses things and picks answers. B turns you around. Start opens this menu. View turns the sound on or off.</p><h2>For testing</h2>')
r(".scr{position:absolute;inset:0;",".pf{outline:4px solid var(--tallow)!important;outline-offset:3px;opacity:1!important}#lab .pk.pf{outline-offset:-2px}\n.scr{position:absolute;inset:0;")
# feel the big ones
for a,b in [("wail(){","rumble(1100,1,.8);"),("scream(){","rumble(700,.9,.7);"),("crack(){","rumble(350,.3,.7);"),("gulp(){","rumble(500,1,.3);"),("shot(){","rumble(300,1,1);")]: r(a,a+b)
r("this.hb=.78;A.s('beat',1.2)","this.hb=.78;A.s('beat',1.2);rumble(120,.5,.1)")
r("step(v=.12){","step(v=.12){if(v>.3)rumble(70,v*.7,0);")
r("if(!A.s('wall',1))","rumble(3400,.35,.25);if(!A.s('wall',1))")
r("Touch or keyboard.","Touch, keyboard or Xbox controller.")
open(p,'w').write(s)
