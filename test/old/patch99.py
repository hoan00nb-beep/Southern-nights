p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r('<button id="mmus"></button></div>','<button id="mkeys">Controls<small>Put any button or key where you want it.</small></button><button id="mmus"></button></div>')
i=s.index('<p style="margin:4px 0 0;font-size:17px;color:#cbbfa6">Left stick walks.');j=s.index('</p>',i)
s=s[:i]+'<p id="padhow" style="margin:4px 0 0;font-size:17px;color:#cbbfa6">'+s[j:]
r('<div id="pause" class="scr" hidden>','<div id="keys" class="scr" hidden><div class="in"><h1>Controls</h1><p id="kmsg">Pick one, then press the button or key you want for it.</p><div id="klist"></div><div class="g"><button id="kswap"></button><button id="kinv"></button><button id="krst">Put it all back<small>The way it was when you got here.</small></button><button id="kback">Done</button></div></div></div>\n<div id="pause" class="scr" hidden>')
r("#demo,#pause{background:#120708;","#demo,#pause,#keys{background:#120708;")
for sel in[" .in{width"," h1{font-size:clamp(34px"," .g{display:grid"," .g button{text-align"]:
    r(":is(#demo,#pause)"+sel,":is(#demo,#pause,#keys)"+sel)
r("#menu{position:absolute;","#kmsg{margin:0 0 12px!important;color:var(--tallow)}.kr{display:grid;grid-template-columns:minmax(0,1.1fr) 1fr 1fr;gap:8px;align-items:center;margin-top:7px;font-size:20px}.kr button{font-size:18px!important;padding:9px 6px!important;background:#24100f!important;margin:0!important}.kr button.on{background:var(--blood)!important}.kr.h{font-size:16px;color:#cbbfa6;text-align:center}#keys .g{margin-top:16px}\n#menu{position:absolute;")
# ---- the map
r("let HOW='';const padBtns=","""/* ---- what every button does. All of it can be moved ---- */
const ACT=[['fwd','Walk forward','KeyW'],['back','Walk back','KeyS'],['left','Step left','KeyA'],['right','Step right','KeyD'],['use','Use and talk','KeyE',0],['run','Run','Space',7],['jour','Journal','KeyJ',3],['menu','Menu','Escape',9],['turn','Turn around','KeyQ',1],['mute','Sound on or off','KeyM',8],['full','Full screen','KeyF']],
KM={},PM={},KO={swap:0,inv:0},keyDef=()=>{for(const[a,,k,p]of ACT){KM[a]=k;if(p!=null)PM[a]=p}KO.swap=KO.inv=0},CAN=Object.fromEntries(ACT.map(a=>[a[0],a[2]]));keyDef();
try{const o=JSON.parse(localStorage.snKeys||'null');if(o){for(const k in KM)if(typeof o.k?.[k]==='string')KM[k]=o.k[k];for(const k in PM)if(Number.isInteger(o.p?.[k]))PM[k]=o.p[k];KO.swap=o.s?1:0;KO.inv=o.i?1:0}}catch(e){}
const keySave=()=>{try{localStorage.snKeys=JSON.stringify({k:KM,p:PM,s:KO.swap,i:KO.inv})}catch(e){}},
/* the key you pressed, turned into the key the game was built around */kc=c=>{for(const a in KM)if(KM[a]===c)return CAN[a];for(const a in CAN)if(CAN[a]===c)return'';return c},
keyN=c=>c==='Space'?'Space':c==='Escape'?'Esc':/^Key/.test(c)?c.slice(3):/^Digit/.test(c)?c.slice(5):c.replace('Arrow','').replace(/^(Shift|Control|Alt)(Left|Right)$/,(m,a,b)=>b+' '+a).replace(/([a-z])([A-Z0-9])/g,'$1 $2'),
PN_=['A','B','X','Y','Left bumper','Right bumper','Left trigger','Right trigger','View','Start','Left stick click','Right stick click','D-pad up','D-pad down','D-pad left','D-pad right','Home'],padN=i=>PN_[i]||'Button '+i,
useN=()=>PAD.on?' ('+padN(PM.use)+')':touch?'':' ('+keyN(KM.use)+')',
howT=()=>`${[KM.fwd,KM.left,KM.back,KM.right].map(keyN).join(' ')} to walk, drag or arrows to look, ${keyN(KM.use)} to use, ${keyN(KM.run)} to run, ${keyN(KM.jour)} for your journal. Sound up.`,
padT=()=>`${KO.swap?'Right':'Left'} stick walks, ${KO.swap?'left':'right'} stick looks, ${padN(PM.use)} to use, ${padN(PM.run)} to run, ${padN(PM.jour)} for your journal.`;
let KW=null;
function keyDraw(){$('#klist').innerHTML='<div class="kr h"><span></span><span>Keyboard</span><span>Controller</span></div>'+ACT.map(([a,n])=>`<div class="kr"><span>${n}</span><button data-k="${a}">${keyN(KM[a])}</button>${PM[a]==null?'<span style="text-align:center;font-size:16px;color:#cbbfa6">Stick</span>'.replace('Stick',a==='full'?'':'Stick'):`<button data-p="${a}">${padN(PM[a])}</button>`}</div>`).join('');$('#kswap').innerHTML='Sticks: '+(KO.swap?'swapped':'normal')+'<small>'+(KO.swap?'Right walks, left looks.':'Left walks, right looks.')+'</small>';$('#kinv').innerHTML='Look up and down: '+(KO.inv?'flipped':'normal')+'<small>For the controller stick.</small>';$('#padhow').textContent=padT()+' A picks answers and B goes back in menus, always.'}
function keyEnd(m){const w=KW;KW=null;keyDraw();$('#kmsg').textContent=m||'Pick one, then press the button or key you want for it.';HOW=touch?HOW:howT();padSay();if(w){const b=document.querySelector(`#klist [data-${w.t}="${w.a}"]`);if(b&&PAD.on)padFocus(b)}}
function keySet(v){const M=KW.t==='k'?KM:PM,a=KW.a,o=M[a],q=Object.keys(M).find(k=>k!==a&&M[k]===v),nm=x=>ACT.find(y=>y[0]===x)[1];if(q)M[q]=o;M[a]=v;keySave();keyEnd(q?`${nm(a)} and ${nm(q)} traded places.`:`${nm(a)} is set.`)}
function keyOpen(){el('#pause',0);el('#keys',1);keyEnd();$('#keys').scrollTop=0}
function keyShut(){KW=null;el('#keys',0);el('#pause',1)}
let HOW='';const padBtns=""")
r("['#jour','#pause','#demo','#over','#title','#tbl']","['#jour','#keys','#pause','#demo','#over','#title','#tbl']")
r("addEventListener('gamepaddisconnected',","""$('#mkeys').onclick=keyOpen;$('#kback').onclick=keyShut;$('#kswap').onclick=()=>{KO.swap^=1;keySave();keyEnd()};$('#kinv').onclick=()=>{KO.inv^=1;keySave();keyEnd()};$('#krst').onclick=()=>{keyDef();keySave();keyEnd('Everything\\'s back where it was.')};
$('#klist').onclick=e=>{const b=e.target.closest('button');if(!b)return;const t=b.dataset.k?'k':'p';if(KW)keyEnd();if(t==='p'&&!PAD.gp){$('#kmsg').textContent='Pair a controller first, then press any button on it.';return}KW={t,a:b.dataset[t],w:2};const q=document.querySelector(`#klist [data-${t}="${KW.a}"]`);q.classList.add('on');q.textContent=t==='k'?'Press a key':'Press a button';$('#kmsg').textContent=t==='k'?'Press the key you want.':'Press the button you want.'};
addEventListener('gamepaddisconnected',""")
# ---- keyboard goes through it
r("addEventListener('keydown',e=>{if(e.metaKey||e.ctrlKey)return;const f=document.activeElement;K[e.code]=1;","addEventListener('keydown',e=>{if(KW){e.preventDefault();e.stopPropagation();if(KW.t==='p'){if(e.code==='Escape')keyEnd();return}if(!/^(Meta|OS|Arrow|Digit|F\\d)/.test(e.code)&&e.code)keySet(e.code);return}if(e.metaKey||e.ctrlKey&&!/^Control/.test(e.code))return;const f=document.activeElement,C=MG?e.code:kc(e.code);K[C]=1;")
r("if(/^Arrow|Space/.test(e.code))e.preventDefault();if(e.repeat)","if(/^Arrow|Space/.test(e.code)||C==='Space')e.preventDefault();if(e.repeat)")
r("/KeyE|Space|Enter/.test(e.code)){e.preventDefault();dlgTap();return}","(/Space|Enter/.test(e.code)||C==='KeyE')){e.preventDefault();dlgTap();return}")
r("if(e.code==='Escape'){if(mode==='menu'","if(C==='Escape'||e.code==='Escape'){if(!$('#keys').hidden)keyShut();else if(mode==='menu'")
r("if(e.code==='KeyF')fsFlip();if(e.code==='KeyJ')","if(C==='KeyF')fsFlip();if(C==='KeyM')$('#mute').click();if(C==='KeyQ'&&mode==='play'&&!dl)spinA();if(C==='KeyJ'&&$('#keys').hidden)")
r("if(e.code==='KeyE')useIt()});","if(C==='KeyE')useIt()});\nfunction spinA(){if(PAD.sp)return;PAD.sp=1;const r0=run;let u=0;tween(.26,t=>{if(run===r0&&mode==='play')pl.yaw+=PI*(t-u);u=t}).then(()=>PAD.sp=0);setTimeout(()=>PAD.sp=0,700)}")
r("addEventListener('keyup',e=>K[e.code]=0);","addEventListener('keyup',e=>{K[e.code]=0;K[kc(e.code)]=0});")
# ---- and so does the controller
r("[lx,ly]=dz(g.axes[0]||0,g.axes[1]||0),[rx,ry]=dz(g.axes[2]||0,g.axes[3]||0);","A0=dz(g.axes[0]||0,g.axes[1]||0),A1=dz(g.axes[2]||0,g.axes[3]||0),nav=mode==='play',[lx,ly]=KO.swap&&nav?A1:A0,[rx,r0y]=KO.swap&&nav?A0:A1,ry=KO.inv?-r0y:r0y;\nif(KW){if(KW.w>0)KW.w--;else if(KW.t==='p'){const i=b.findIndex((q,i)=>q&&!PAD.was[i]);if(i>=0){if(!PAD.on)padOn(1);keySet(i)}}PAD.was=b;return}")
r("const dx=(b[15]?1:0)-(b[14]?1:0),dy=(b[13]?1:0)-(b[12]?1:0);","const PV=Object.values(PM),dp=i=>b[i]&&!(nav&&PV.includes(i))?1:0,dx=dp(15)-dp(14),dy=dp(13)-dp(12);")
r("PAD.run=PAD.on&&b[2];","PAD.run=PAD.on&&b[PM.run];")
r("if(hit(8))$('#mute').click();if(hit(3)){","if(hit(PM.mute))$('#mute').click();if(hit(PM.jour)&&$('#keys').hidden&&(mode==='play'||!$('#jour').hidden)){")
r("if(hit(0)||hit(7))useIt();else if(hit(1)&&!PAD.sp){PAD.sp=1;const r0=run;let u=0;tween(.26,t=>{if(run===r0&&mode==='play')pl.yaw+=PI*(t-u);u=t}).then(()=>PAD.sp=0);setTimeout(()=>PAD.sp=0,700)}else if(hit(9)&&!S.demo)openMenu()","if(hit(PM.use))useIt();else if(hit(PM.turn))spinA();else if(hit(PM.menu)&&!S.demo)openMenu()")
r("const q=!$('#jour').hidden?$('#jback'):","const q=!$('#keys').hidden?$('#kback'):!$('#jour').hidden?$('#jback'):")
r("else if(hit(9)&&mode==='menu'&&mWas==='play'){padFocus(null);shutMenu()}","else if(hit(PM.menu)&&mode==='menu'&&mWas==='play'){padFocus(null);if(!$('#keys').hidden)keyShut();shutMenu()}")
r("if(dl&&(hit(0)||hit(1)||hit(7)))dlgTap()","if(dl&&(hit(0)||hit(1)||hit(PM.use)))dlgTap()")
r("PAD.on?'Left stick walks, right stick looks, A to use, X to run, Y for your journal.'","PAD.on?padT()")
r("(PAD.on?' (A)':touch?'':' (E)')","useN()",3)
r("Turn your sound up.':'W A S D to walk, drag or arrows to look, E to use, Space to run, J for your journal. Sound up.';","Turn your sound up.':howT();keyDraw();")
r("'W A S D to walk. Space to run. Drag or arrow keys to look. E to use.'","PAD.on?padT():howT().replace(' Sound up.','')")
r("/^(Tap|Locked)|Space to run|stick|","/^(Tap|Locked)|to run, |stick|")
r("shutMenu(){el('#pause',0);","shutMenu(){el('#pause',0);el('#keys',0);")
open(p,'w').write(s)
