p='/home/claude/game/index.html';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r('<button id="quit" hidden>Card games</button>','<button id="quit" hidden>Card games</button>\n<button id="menu" hidden>Menu</button>\n<div id="pause" class="scr" hidden><div class="in"><h1>Menu</h1><div class="g"><button id="mback">Keep playing</button><button id="mhome">Back to title</button></div><h2>For testing</h2><p id="mnote"></p><div class="g" id="mjump"></div></div></div>')
r('<button id="cont" hidden>Continue from the hotel</button>','<button id="cont" hidden>Continue from the hotel</button><button id="skip">Skip ahead (for testing)</button>')
r("@media(orientation:landscape){#quit{right:auto;left:10px;top:132px}}","@media(orientation:landscape){#quit,#menu{right:auto!important;left:10px;top:132px!important}}\n#menu{position:absolute;right:12px;top:64px;font-size:16px;min-height:44px;z-index:7;opacity:.85}#skip{font-size:17px!important;padding:8px 16px!important;margin-top:8px;background:var(--panel)!important}#pause #mnote{margin:0 0 12px;font-size:17px}")
import re
i=s.index("<style>\n#demo{");j=s.index("</style>",i);b=s[i:j]
b=re.sub(r"#demo(?=[ {])","#demo,#pause",b) if 0 else b.replace("#demo{","#demo,#pause{").replace("#demo ",":is(#demo,#pause) ")
s=s[:i]+b+s[j:]
r("try{localStorage.dlsRun=JSON.stringify(run2)}catch(e){}}","if(!TST)try{localStorage.dlsRun=JSON.stringify(run2)}catch(e){}}")
r("function save(){if(!S.ch2)return;","let TST=0;/* 1 after skipping ahead: nothing gets written to the real save */\nfunction save(){if(!S.ch2)return;")
r("found[f]=1;try{localStorage.dlsFates2","if(!TST){found[f]=1}if(!TST)try{localStorage.dlsFates2")
r("const toTitle=()=>{","const toTitle=()=>{if(TST){TST=0;try{run2=JSON.parse(localStorage.dlsRun||'null')}catch(e){run2=null}}el('#pause',0);")
r("function step(dt){dtNow=dt;tm+=dt;","let mOn=0;function step(dt){if(mode==='menu'){dtNow=0;return}dtNow=dt;tm+=dt;{const o=mode==='play'&&!S.demo;if(o!==mOn){mOn=o;el('#menu',o)}if(o&&scn==='sal'&&!S.ch2&&!S.rich&&S.money>=100&&S.quiet===0&&rider.pose==='sit'){S.rich=1;S.arrow=[0,2.45,-3.4]}}")
i=s.index("/* ---- play any card game on its own ---- */")
s=s[:i]+"""/* ---- the menu, and skipping ahead while we're testing ---- */
const NIGHT={met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{letter:1,dig:1,count:1,hand:1,name:1}},JUMPS=[
['Start of chapter two','The job\\'s yours. The judge is upstairs at the hotel.',{}],
['The barber','You\\'ve met the judge. Go see Oscar.',{met:1,clue:NIGHT.clue},()=>go('bsh',.2,3.2,PI)],
['Night at the hotel','Thirteen pennies.',{met:1,hc:1,clue:NIGHT.clue},()=>go('lob',0,4.2,PI,'Your room is upstairs.')],
['The morning after','The doctor, the graveyard, and the little man wakes up.',NIGHT],
['Down in the cellar','Mr. Sly is behind the wall.',{...NIGHT,doc:1,door:4},()=>go('cel',0,1.6,PI)],
['The little man','Guess his name.',{...NIGHT,doc:1,cutr:1,cel:1,door:4},()=>go('sal',0,4.6,PI)],
['The walk to the cabin','Nobody has his name back, and you owe him.',{...NIGHT,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1,debt:1},()=>go('out',0,.6,0,'There\\'s a light way out there.')],
['Nobody\\'s stitches','Back from the cabin. Go talk to him.',{...NIGHT,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1,debt:1,board:1,cab:1},()=>go('sal',0,4.6,PI)],
['Tell the judge','Upstairs, with an answer. You know his name.',{...NIGHT,doc:1,cutr:1,cel:1,door:4,rump:2,jn:1},()=>go('room',-2,2.2,PI-.5)]];
let mWas='play';
function openMenu(t){if(!t&&mode!=='play')return;mWas=mode;for(const k in K)K[k]=0;joy=lk=null;el('#stick',0);el('#act',0);el('#menu',0);mOn=0;mode='menu';if(t)el('#title',0);
el('#mback',!t);$('#mnote').textContent='Skipping ahead leaves your saved game and your endings alone.';
$('#mjump').innerHTML=(t?'':'<button data-j="cash">Get $100<small>Right now, wherever you are.</small></button>')+'<button data-j="sal">The saloon<small>Skip the walk in. The judge says excuse me.</small></button>'+JUMPS.map((j,i)=>`<button data-j="${i}">${j[0]}<small>${j[1]}</small></button>`).join('');
el('#pause',1);$('#pause').scrollTop=0;if(A.c)A.o.gain.value=0}
function shutMenu(){el('#pause',0);mode=mWas;if(A.c)A.o.gain.value=A.on?.7:0}
$('#menu').onclick=()=>openMenu();$('#skip').onclick=()=>openMenu(1);$('#mback').onclick=shutMenu;$('#mhome').onclick=()=>{shutMenu();toTitle()};
$('#mjump').onclick=e=>{const b=e.target.closest('[data-j]');if(!b)return;const k=b.dataset.j;A.init();shutMenu();if(k==='cash'){S.money+=100;A.cash();if(S.ch2)save();hud();cap('A hundred dollars. Don\\'t ask where it came from.',0,3);return}
$('#fade').style.opacity=0;$('#g').classList.remove('cut');TST=1;if(A.c)A.wg.gain.value=.12;if(k==='sal'){start();S.seen=1;void enter();return}
const[,,d,f]=JUMPS[k];run2={money:100,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:0,hc:0,pen:0,br:0,cu:0,slept:0,rump:0,debt:0,board:0,cab:0,conf:0,nameK:0,jn:0,doc:0,cutr:0,cel:0,c1:0,paid:0,...d};resume();if(f)void f()};
"""+s[i:]
r("if(e.code==='KeyE')useIt()});","if(e.code==='Escape'){if(mode==='menu'&&mWas==='play')shutMenu();else if(mode==='play'&&!S.demo)openMenu()}if(e.code==='KeyE')useIt()});")
open(p,'w').write(s)
