p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# ---- the first thing you think
i=s.index("function start(){");j=s.index("cap(",i);k=s.index(",0,5)}",j);assert k-j<400,k-j
HINT=s[j+4:k];s=s[:j]+"cap('');S.op=.01}"+s[k+len(",0,5)}"):]
r("S.rich=1}}if(capT>0&&","S.rich=1}if(o&&S.op&&scn==='town'&&!S.ch2){const a=S.op;S.op+=dt;const at=t=>a<t&&S.op>=t;if(at(.7))cap('A town at the end of the railroad tracks named Mercy.',0,9);if(at(6))cap('What\\'s going on here?',0,9);if(at(10)){S.op=0;if(!S.seen)cap("+HINT+",0,5)}if(S.seen)S.op=0}achTick(dt)}if(capT>0&&")
# ---- achievements. To add one: a line in ACH, with the thing that has to be true
ACH=r'''
/* ============ achievements ============
   [id, pile, name, what you did, when it counts]. Add a line and it shows up in the pop-up and on the page by itself.
   Endings and deaths come in through over() and use ()=>AX.<ending>. */
const AX={},deadN=()=>Object.keys(FATES).filter(k=>FATES[k][0]!=='The end'&&!HID.includes(k)&&found[k]).length,
APILE=[['♠','The job'],['♥','People'],['♦','Things you didn\'t have to do'],['♣','How it ends']],
ACH=[
['buy',0,'Buy-In','Won a hundred dollars at the card table.',()=>S.rich||S.ch2],
['job',0,'Hired','Took the job from the man upstairs.',()=>S.met],
['cut',0,'Haircut','Sat down in Oscar\'s chair.',()=>S.hc],
['night',0,'Still Here','Made it through the first night.',()=>S.slept],
['btn',0,'Lost Button','Took Oscar his button back.',()=>S.osq],
['rz',0,'E. Laboux','Found the razor on Oscar\'s counter.',()=>S.rz],
['ros',0,'Good Dog','Cut the rougarou\'s hand and got Oscar back.',()=>S.ros===1],
['ros2',0,'Put Down','Cut the rougarou\'s throat.',()=>S.ros===2],
['od',0,'A Year and a Day','Kept Oscar\'s secret from the man upstairs.',()=>S.od],
['jn',0,'His Name','Found out what the man upstairs is called.',()=>S.jn],
['sly',1,'Behind the Bottles','Met Mr. Sly down in the cellar.',()=>S.cutr],
['jar',1,'One Spoonful','Got the doctor\'s jar away from the undertaker.',()=>S.el>=2],
['bdg',1,'Sheriff Dunn','Bought a dead man\'s badge.',()=>S.badge],
['law',1,'Straight Answer','Told the deputy the truth.',()=>S.tr>=3],
['same',1,'Same Man','Found out where the doctor goes at night, and lived.',()=>S.ev>=7],
['tail',1,'Not Too Close','Followed Nobody all the way to the cabin.',()=>S.tl>=2],
['cab',1,'South of Mercy','Heard what the man in the cabin had to say.',()=>S.cab],
['sv',1,'Somebody','Gave Nobody a face of his own.',()=>S.sv],
['conf',1,'Skin-Walker','Watched Nobody burn at the gate.',()=>S.conf],
['nm',1,'Forgot Something','Lost your name to the little man.',()=>S.nm===1],
['hez',1,'Hezekiah','Said the little man\'s name to his face.',()=>S.rump===2&&S.nm!==1],
['pk',2,'Peeping Tom','Looked in the doctor\'s window.',()=>S.pk],
['pot',2,'New Face','Got the bottle Mr. Sly keeps bragging about.',()=>S.pot||S.sv],
['cat',2,'Bad Luck','Met the cat.',()=>S.cat],
['fam',2,'Next of Kin','Found every one of that family in the woods.',()=>S.fam===15],
['tin',2,'Keepsakes','Opened the tin under the cot.',()=>S.tb],
['rip',2,'Let Him Out','Gave the bandaged man a face.',()=>S.rip],
['clo',2,'Under Lock and Key','Put the bandaged man where he belongs.',()=>S.clo],
['lmp',2,'Lights Out','Took a lantern down under the undertaker\'s.',()=>S.lmp>=2],
['her',2,'Something to Hold','Gave her the lantern.',()=>S.lmp===3],
['slt',2,'Steady Hands','Cheated enough to get good at it.',()=>S.sleight>=3],
['quit',3,'I Quit','Walked away from the job.',()=>AX.quit],
['end',3,'Thank You for Your Service','Ended up where he had it dug.',()=>AX.end],
['lone',3,'He Tried','Nobody tried to save you.',()=>AX.lone],
['head',3,'Good Boy','Nobody could have saved you.',()=>AX.head],
['hand',3,'Unmarked','Nobody knew his name.',()=>AX.hand],
['shf',3,'New Sheriff in Town','Lost at dice to the wrong man.',()=>AX.law],
['die',3,'First Grave','Died in Mercy.',()=>deadN()>0||AX.dead],
['all',3,'Regular','Found every way to die in Mercy.',()=>deadN()>=Object.keys(FATES).filter(k=>FATES[k][0]!=='The end'&&!HID.includes(k)).length]];
let got={};try{got=JSON.parse(localStorage.snAch||'{}')||{}}catch(e){}
/* a skip is only for looking around, so what you get there is kept apart */
let gotT={},achS=null,achA=0,achQ=[],achW=0,achP=0,achB={};
const achHas=id=>got[id]||gotT[id];
function achTick(dt){if(S.demo||mode==='title')return;if(achS!==S){achS=S;achA=0;achB={};for(const k in AX)delete AX[k]}achA+=dt;
if((achP-=dt)<0){achP=.25;const old=achA<1.3;for(const a of ACH){const id=a[0];if(achHas(id)||achB[id]||!a[4]())continue;
if(TST){if(old)achB[id]=1;else{gotT[id]=1;achQ.push(a)}}else{got[id]=1;try{localStorage.snAch=JSON.stringify(got)}catch(e){}/* from before there were any: no pop-up for those */if(!old||a[1]===3)achQ.push(a)}}}
if(achW>0){achW-=dt;if(achW<.5)$('#ach').className='';return}
if(achQ.length&&(mode==='over'||mode==='play'&&!dl)&&$('#jour').hidden){const a=achQ.shift(),e=$('#ach');e.className='';$('#ach i').textContent=APILE[a[1]][0]+'\uFE0E';$('#ach i').classList.toggle('rd',a[1]===1||a[1]===2);$('#ach b').textContent=a[2];$('#ach span').textContent=a[3];void e.offsetWidth;e.className='on';achW=5.4;A.s('coins',.5);A.t(784,.5,.07,'triangle');A.t(1175,.9,.06,'triangle',1175)}}
let achFrom='#title';
function openAch(q){achFrom=q;$('#ach').className='';achW=0;el(q,0);const L=$('#alist');L.textContent='';const N=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const n=ACH.filter(a=>achHas(a[0])).length;$('#acnt').textContent=`${n} of ${ACH.length}`;$('#abar').style.width=n/ACH.length*100+'%';$('#atst').hidden=!Object.keys(gotT).length;
APILE.forEach(([m,t],i)=>{L.append(N('h2','',t));const g=N('div','ag');for(const a of ACH){if(a[1]!==i)continue;const on=achHas(a[0]),r=N('div','ar'+(on?'':' no')),w=N('div');r.append(N('i',i===1||i===2?'rd':'',on?m+'\uFE0E':'?'));w.append(N('b','',on?a[2]:'? ? ?'),N('span','',on?a[3]:'Not yet.'));r.append(w);g.append(r)}L.append(g)});
el('#achs',1);$('#achs').scrollTop=0}
$('#aback').onclick=()=>{el('#achs',0);el(achFrom,1)};$('#mach').onclick=()=>openAch('#pause');$('#tach').onclick=()=>{A.init();openAch('#title')};
'''
r("let crFrom='#title';const thx=",ACH.lstrip('\n')+"let crFrom='#title';const thx=")
r("mode='over';el('#tbl',0);el('#dlg',0);","AX[f]=1;if(FATES[f][0]!=='The end')AX.dead=1;achA=9;mode='over';el('#tbl',0);el('#dlg',0);")
# page and pop-up
HTML='''<style>
#ach{position:fixed;left:50%;top:max(10px,env(safe-area-inset-top));z-index:30;display:flex;align-items:center;gap:12px;width:max-content;max-width:min(400px,92vw);padding:9px 18px 10px 11px;background:#160a0a;color:var(--ink);border:2px solid var(--tallow);box-shadow:0 0 0 2px #0b0506,0 6px 22px #000c;pointer-events:none;opacity:0;transform:translate(-50%,-130%);transition:transform .45s cubic-bezier(.2,.9,.3,1.12),opacity .3s;text-align:left}
#ach.on{opacity:1;transform:translate(-50%,0)}@media(prefers-reduced-motion:reduce){#ach{transform:translate(-50%,0);transition:opacity .3s}}
#ach i,.ar i{font-style:normal;font-family:Georgia,'Times New Roman',serif;flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;font-size:25px;line-height:1;color:#23130c;background:#e3c566;border:3px dashed #7a5a34;box-shadow:inset 0 0 0 3px #e3c566,inset 0 0 0 4px #7a5a34}#ach i.rd,.ar i.rd{color:#a3211a}
#ach em{display:block;font-style:normal;font-size:15px;line-height:1.1;color:var(--dim)}#ach b,.ar b{display:block;font-weight:400;font-size:24px;line-height:1.1;color:var(--tallow)}#ach span,.ar span{display:block;font-size:17px;line-height:1.2;margin-top:2px}
#achs{background:#120708;overflow-y:auto;touch-action:pan-y;padding:20px 16px 28px;align-items:stretch;text-align:left}#achs .in{width:100%;max-width:620px;margin:0 auto}#achs h1{font-size:clamp(34px,9vw,52px)}#achs h2{font-weight:400;font-size:22px;color:var(--tallow);margin:22px 0 8px}
#achs .hd{display:flex;align-items:center;gap:12px;margin-top:10px;font-size:20px}#achs .abr{flex:1;height:10px;background:#24100f;border:1px solid #5d432c}#abar{display:block;height:100%;background:var(--tallow)}#atst{margin:8px 0 0;font-size:17px;color:#cbbfa6}
.ag{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:8px}.ar{display:flex;align-items:center;gap:12px;background:#24100f;padding:9px 12px}.ar.no{background:#1a0c0c}.ar.no i,.ar.no i.rd{color:#5d432c;background:none;border-color:#4a3322;box-shadow:none}.ar.no b,.ar.no span{color:#8f7f68}
#aback{margin-top:22px;font-size:20px!important}#tach{font-size:19px!important;padding:8px 16px!important;margin-top:8px;background:#3a1311!important}
</style>
<div id="ach" role="status"><i></i><div><em>Achievement</em><b></b><span></span></div></div>
<div id="achs" class="scr" hidden><div class="in"><h1>Achievements</h1><div class="hd"><span id="acnt"></span><div class="abr"><span id="abar"></span></div></div><p id="atst" hidden>You skipped ahead, so the new ones here go away when you close the game.</p><div id="alist"></div><button id="aback">Back</button></div></div>
'''
r('<div id="over" class="scr" hidden>',HTML+'<div id="over" class="scr" hidden>')
r('<button id="skip">Skip ahead','<button id="tach">Achievements</button><button id="skip">Skip ahead')
r('<button id="mhome">Back to title</button>','<button id="mhome">Back to title</button><button id="mach">Achievements<small>The ones you\'ve got so far.</small></button>')
# controller and escape
r("['#credits','#rul',","['#achs','#credits','#rul',")
r("q=!$('#credits').hidden?","q=!$('#achs').hidden?$('#aback'):!$('#credits').hidden?")
r("if(!$('#keys').hidden)keyShut();else if(mode==='menu'","if(!$('#achs').hidden)$('#aback').click();else if(!$('#keys').hidden)keyShut();else if(mode==='menu'")
r("function shutMenu(){","function shutMenu(){el('#achs',0);")
r("localStorage.removeItem('dlsFates2');","got={};gotT={};localStorage.removeItem('snAch');localStorage.removeItem('dlsFates2');")
open(p,'w').write(s);print('ach ok')
s=open(p).read()
# ---- the left stick (or the right one) scrolls whatever page is open. The D-pad still steps button to button
r("b.focus({preventScroll:true});b.scrollIntoView({block:'nearest'})}}","b.focus({preventScroll:true});if(!b.closest('#achs,#credits,#jour')&&!PAD.sc)b.scrollIntoView({block:'nearest'})}}\nconst padPage=()=>{for(const i of['#achs','#credits','#jin','#keys','#pause','#demo']){const e=$(i);if(e&&e.getClientRects().length)return e.scrollHeight>e.clientHeight+6?e:null}return null};")
r("const x=abs(PAD.mx)>.55&&abs(PAD.mx)>=abs(PAD.my)?Math.sign(PAD.mx):0,y=!x&&abs(PAD.my)>.55?Math.sign(PAD.my):0;","const pg=dl?null:padPage(),sv=pg?abs(ly)>abs(ry)?ly:r0y:0;if(sv&&abs(sv)>=abs(lx)){pg.scrollTop+=sv*abs(sv)**.4*dt*1150;const V=pg.getBoundingClientRect(),inn=q=>{const c=q.getBoundingClientRect();return c.top>=V.top-2&&c.bottom<=V.bottom+2};if(L.length>1&&!inn(PAD.f)){const c=sv>0?L.find(inn):L.filter(inn).pop();if(c){PAD.sc=1;padFocus(c);PAD.sc=0}}}\nconst x=abs(PAD.mx)>.55&&abs(PAD.mx)>=abs(PAD.my)?Math.sign(PAD.mx):0,y=!x&&(pg?abs(dy):abs(PAD.my)>.55)?Math.sign(PAD.my):0;")
open(p,'w').write(s);print('stick ok')
