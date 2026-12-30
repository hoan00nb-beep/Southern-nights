p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('<button id="menu" hidden>Menu</button>','<button id="menu" hidden>Menu</button>\n<button id="fs" aria-label="Full screen" title="Full screen (F)"><svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M2 7V2h5M13 2h5v5M18 13v5h-5M7 18H2v-5"/></svg></button>')
r('<button id="mback">Keep playing</button>','<button id="mback">Keep playing</button><button id="mfs">Full screen<small></small></button>')
r("#menu{position:absolute;","#fs{position:absolute;right:112px;top:12px;width:44px;height:44px;min-height:44px;padding:0;display:grid;place-items:center;z-index:9;opacity:.85}#fs[hidden]{display:none}\n@media(orientation:landscape){#fs{right:auto;left:112px;top:80px}}\n#menu{position:absolute;")
r("/* ---- the menu, and skipping ahead while we're testing ---- */","""/* ---- full screen. The game fills the display, and you can still alt-tab out of it ---- */
const D=document,FSR=D.documentElement.requestFullscreen||D.documentElement.webkitRequestFullscreen,fsOn=()=>!!(D.fullscreenElement||D.webkitFullscreenElement),fsCan=()=>!!FSR&&(D.fullscreenEnabled??D.webkitFullscreenEnabled??false);
let fsNo='';
function fsShow(){const c=fsCan(),o=fsOn();$('#fs').hidden=!c;$('#fs').setAttribute('aria-label',o?'Leave full screen':'Full screen');const b=$('#mfs');b.disabled=!c;b.firstChild.textContent=o?'Leave full screen':'Full screen';$('#mfs small').textContent=c?fsNo||(o?'Back to a normal window.':'Fill the whole display.'):'This browser won\\'t let a page do it. A laptop browser will.'}
function fsFlip(){if(!fsCan())return;fsNo='';if(fsOn()){(D.exitFullscreen||D.webkitExitFullscreen).call(D);return}try{Promise.resolve(FSR.call(D.documentElement,{navigationUI:'hide'})).catch(()=>{fsNo='It has to be a tap, a click or the F key.';if(mode==='play')cap('Tap or click the full screen button.',0,3);fsShow()})}catch(e){fsNo='It didn\\'t work here.';fsShow()}}
$('#fs').onclick=$('#mfs').onclick=fsFlip;for(const n of['fullscreenchange','webkitfullscreenchange'])D.addEventListener(n,()=>{fsShow();if(MG)mgFit()});addEventListener('resize',()=>{if(MG)mgFit()});fsShow();
/* ---- the menu, and skipping ahead while we're testing ---- */""")
r("if(e.code==='KeyE')useIt()});","if(e.code==='KeyF')fsFlip();if(e.code==='KeyE')useIt()});")
open(p,'w').write(s)
