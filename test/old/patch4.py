p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# head always in front of his own collar once the jaw drops
r("draw(p.f.m,p.f.t,hd,ONE,p===rider?.12:0);","if(p.gape>.02&&!mir)gl.clear(gl.DEPTH_BUFFER_BIT);draw(p.f.m,p.f.t,hd,ONE,p===rider?.12:0);")
r("(1-mo)*.84*o.ry","(1-mo)*.92*o.ry")
r("ln([[s*.2,.2],[s*.36,.27],[s*.53,.19]],'rgba(40,20,22,.75)',2.2)","ln([[s*.2,.17],[s*.27,.215],[s*.36,.23],[s*.45,.215],[s*.53,.165]],'rgba(40,20,22,.7)',2)")
r("nk:.05,","nk:.085,");r("Sc(1,1.02,1)),sk)","Sc(1,1.25,1)),sk)")
s=s.replace("[.92,.89,.82]","[.8,.84,.9]");r("[.09,.075,.08]);for(const q","[.17,.14,.16]);for(const q");r("Sc(.017,.2,.008)),[.09,.075,.08])","Sc(.017,.2,.008)),[.17,.14,.16])")
r("const[a,b]of[[0,164],[348,164]]","const[a,b]of o.mouth?[[0,152],[360,152]]:[[0,164],[348,164]]")
r("g=(p.gape||0)*.7,a=aim","g=min(.62,(p.gape||0)*.6),a=aim")
# reach also works above the shoulder, so the glass gets to his mouth
r("th=clamp(atan2(l[0],-l[1]),-1.1,1.1)","th=l[1]<0?clamp(atan2(l[0],-l[1]),-1.1,1.1):clamp(atan2(-l[0],l[1]),-1.1,1.1)")
r("aim(cam,[p.x,1.62,-4.05])});","aim(cam,[p.x,1.78,-4.05])});")
r("GL.h=1;const a1=[...p.aR];await tween(1.25,t=>{p.lean=.17*(1-t);p.aR=a1.map((v,i)=>lerp(v,[1.32,1.98,-.34][i],t));","GL.h=1;const a1=[...p.aR],lip=()=>reach(p,xf(bodyM(p).hd,[-.006,-.05,.175]));await tween(1.35,t=>{p.lean=.17*(1-t);const b=lip();p.aR=a1.map((v,i)=>lerp(v,b[i],t));")
r("GL.f=1-t;GL.tip=t;track","GL.f=1-t;GL.tip=t;p.aR=lip();track")
r("await tween(.9,t=>{p.hp=lerp(-.42,.3,t);GL.tip=1-t;p.aR=[1.32,1.98,-.34].map(","const a2=lip();await tween(.9,t=>{p.hp=lerp(-.42,.3,t);GL.tip=1-t;p.aR=a2.map(")
r("RX(-(GL.tip||0)*1.5)","RX((GL.tip||0)*1.25)")
# ============ demos
r('<div id="over" class="scr" hidden>','''<style>
#demo{background:#120708;overflow-y:auto;touch-action:pan-y;padding:20px 16px 28px;align-items:stretch;text-align:left}
#demo .in{width:100%;max-width:620px;margin:0 auto}
#demo h1{font-size:clamp(34px,9vw,52px)}#demo h2{font-weight:400;font-size:22px;color:var(--tallow);margin:22px 0 8px}
#demo .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:9px}
#demo .g button{text-align:left;font-size:22px;padding:11px 14px;background:#24100f;line-height:1.15}#demo .g button:hover{background:#4a1714}#demo .g small{display:block;font-size:16px;color:#cbbfa6;margin-top:3px}
#demo .st{display:grid;grid-template-columns:minmax(0,1fr) 50px 36px 50px;gap:8px;align-items:center;margin-top:8px;font-size:18px}#demo .st b{font-weight:400;font-size:28px;text-align:center;color:var(--tallow)}#demo .st button{font-size:24px;padding:0}
#quit{position:absolute;right:12px;top:64px;font-size:16px;min-height:44px;z-index:8}#cards{font-size:19px;margin-top:10px;background:#3a1311}
@media(orientation:landscape){#quit{right:auto;left:10px;top:132px}}
</style>
<div id="demo" class="scr" hidden><div class="in"><h1>Card games</h1><p style="margin:8px 0 0">Jump straight into any of them. Nothing here touches your saved game.</p>
<h2>Set yourself up</h2><div id="dset"></div><h2>At the tables</h2><div class="g" id="dg1"></div><h2>Ways to cheat</h2><div class="g" id="dg2"></div><button id="dback" style="margin-top:22px;font-size:18px">Back to title</button></div></div>
<button id="quit" hidden>Card games</button>
<div id="over" class="scr" hidden>''')
r('<button id="cont" hidden>','<button id="cards">Card games</button><button id="cont" hidden>')
r("async function shoot(p,fate){","async function shoot(p,fate){S.dead=1;")
r("function over(f){","function over(f){if(S.demo){demoEnd('Caught',f==='threat'?'Natural 1. You leaned on the wrong one.':'They saw the card.');return}\n")
r("const nf=()=>Object","""/* ---- play any card game on its own ---- */
const DG=[['blackjack','Crooked blackjack','You deal. Bet, raise, cheat, threaten.'],['queen','Find the queen','Dolores Vane. Follow the queen.'],['read','Read him','Tully Crane. Catch him lying.']],
DC=[['sleeve','The Sleeve','Drag past the bars and the eyes.'],['stare','The Eye','Slide it while nobody looks.'],['throat','The Throat','Up the gullet, off the teeth.'],['pulse','The Heartbeat','Move on the beat, five times.'],['dark','The Candle','The maze, in the dark, with spiders.']],
DS={sleight:['Your Sleight',2,1,6],social:['Your Social',3,1,6],sharp:['How sharp they are',2,1,3]},dv={sleight:2,social:3,sharp:2};
$('#dg1').innerHTML=DG.map(g=>`<button data-g="${g[0]}">${g[1]}<small>${g[2]}</small></button>`).join('');$('#dg2').innerHTML=DC.map(g=>`<button data-g="${g[0]}">${g[1]}<small>${g[2]}</small></button>`).join('');
$('#dset').innerHTML=Object.entries(DS).map(([k,d])=>`<div class="st"><span>${d[0]}</span><button data-s="${k}" data-d="-1" aria-label="${d[0]} down">-</button><b id="ds-${k}">${d[1]}</b><button data-s="${k}" data-d="1" aria-label="${d[0]} up">+</button></div>`).join('');
$('#dset').onclick=e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.s,d=DS[k];dv[k]=clamp(dv[k]+ +b.dataset.d,d[2],d[3]);$('#ds-'+k).textContent=dv[k]};
$('#demo').onclick=e=>{const b=e.target.closest('[data-g]');if(b){A.init();demo(b.dataset.g)}};
function demoMenu(){const y=$('#demo').scrollTop;toTitle();for(const q of['#title','#tbl','#mg','#roll','#dlg','#quit','#act'])el(q,0);MG=null;dl=null;cap('');$('#btns').innerHTML='';$('#g').classList.remove('cut');el('#demo',1);$('#demo').scrollTop=y}
function demoEnd(h,p){const k=S.demo;mode='over';for(const q of['#tbl','#mg','#roll','#dlg','#quit'])el(q,0);$('#g').classList.remove('cut');$('#fade').style.opacity=0;hud();$('#over h1').textContent=h;$('#over p').textContent=p;$('#over .f').textContent='Practice';$('#again').textContent='Play it again';$('#home').textContent='Card games';$('#again').onclick=()=>demo(k);$('#home').onclick=demoMenu;el('#over',1)}
async function demo(k){start();const my=run;tw=[];$('#fade').style.opacity=0;cap('');el('#demo',0);Object.assign(S,{demo:k,seen:1,rich:1,money:100,sleight:dv.sleight,social:dv.social});scn='sal';if(A.c)A.wg.gain.value=.03;Object.assign(rider,{J:null,x:0,y:-.02,z:-3.42,pose:'sit',yaw:PI,hold:null,aR:[.85,1,.1],aL:[.85,1,.1],smile:.1});Object.assign(pl,{x:2.6,z:3.6,yaw:PI,pitch:-.05});Object.assign(cam,{x:2.6,z:3.6,y:1.62,yaw:PI,pitch:-.05});hud();el('#quit',1);
if(k==='blackjack')await table();else if(k==='queen')await dolores();else if(k==='read')await tully();else{cut(1);$('#g').classList.remove('cut');mode='cards';const m={name:'Practice',short:'Practice',sharp:dv.sharp,sus:0,bet:5,left:0},r=await sink(m,k);if(run!==my)return;await wait(.25);demoEnd(r==='ok'?'Clean':r==='slow'?'Too slow':'Caught',r==='ok'?(m.sus?`You made it, but they noticed ${m.sus} time${m.sus>1?'s':''}.`:'Nobody saw a thing.'):r==='slow'?'They looked back before you were done.':'They saw the card.');return}
if(run===my&&!S.dead)demoMenu()}
$('#cards').onclick=demoMenu;$('#quit').onclick=demoMenu;$('#dback').onclick=()=>{el('#demo',0);toTitle()};
const nf=()=>Object""")
r("$('#again').onclick=()=>{if(A.c)A.wg.gain.value=.12;S.ch2?resume():start()};","const again0=()=>{if(A.c)A.wg.gain.value=.12;S.ch2?resume():start()};$('#again').onclick=again0;")
r("$('#home').onclick=()=>{run++;tw=[];","const toTitle=()=>{GL=null;bleed(0);run++;tw=[];$('#again').onclick=again0;$('#home').onclick=toTitle;$('#home').textContent='Back to title';")
r("Object.assign(rider,{y:0,pose:'stand',gape:0,mo:0,smile:.3,","Object.assign(rider,{J:null,still:0,eb:0,sr:0,y:0,pose:'stand',gape:0,mo:0,smile:.3,")
r("el('#title',1);prog();hud()};","el('#title',1);prog();hud()};$('#home').onclick=toTitle;")
r("for(const q of['#title','#over','#tbl','#mg','#roll'])","for(const q of['#title','#over','#demo','#quit','#tbl','#mg','#roll'])")
# in a demo the lessons never close and stats start where you set them
r("if(S.sleight>=6){talk('Nothing","if(S.sleight>=6&&!S.demo){talk('Nothing");r("if(S.social>=6){talk('You scare","if(S.social>=6&&!S.demo){talk('You scare")
r("if(g===q){S.sleight++;","if(g===q){S.sleight=min(6,S.sleight+1);");r("if(ok>1){S.social++;","if(ok>1){S.social=min(6,S.social+1);")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
