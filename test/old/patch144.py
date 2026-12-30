# v101: Noah's opening, on a black card before the town fades in. It takes the place of the old first thought about the town
p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep('<div id="fade"></div>','<div id="fade"></div><div id="open"><p></p></div>')
rep("#fade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}","#fade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}#open{position:absolute;inset:0;background:#000;display:none;align-items:center;justify-content:center;padding:9vmin;box-sizing:border-box}#open p{font-family:Fell,Georgia,serif;color:#d8cdb8;font-size:clamp(19px,3.6vmin,31px);line-height:1.5;text-align:center;max-width:30em;margin:0;opacity:0;transition:opacity .9s}")
rep(r"if(at(.7))cap('A town at the end of the railroad tracks named Mercy.',0,9);if(at(6))cap('What\'s going on here?',0,9);if(at(10)){S.op=0;",
    r"if(a<.02&&!S.opd){S.opd=1;opening()}if(at(2.4))cap('What\'s going on here?',0,9);if(at(8)){S.op=0;")
rep("MG=null;mode='play';$('#fade').style.opacity=1;fade(0,1.6);A.drone(0);hud();cap('');S.op=.01}","MG=null;mode='play';$('#open').style.display='none';$('#fade').style.opacity=1;fade(0,1.6);A.drone(0);hud();cap('');S.op=.01}")
rep("async function glimpse(){S.seen=1;",r"""/* how you got here. One line at a time on black, then the town. A tap skips it */
const OPEN=['I rode town to town with nothing but a deck of cards to my name.','Can only cheat a town so long before it\'s time to hightail it out of there.','I find myself at a town on the end of the railroad tracks named Mercy.','As far as I can see, there\'s no way out but back where I came.','I stopped looking back a long time ago.'];
async function opening(){const me=run,o=$('#open'),p=o.firstChild;let skip=0;cut(1);$('#fade').style.opacity=1;p.style.opacity=0;o.style.display='flex';o.onclick=()=>skip=1;const hold=async s=>{for(let t=0;t<s&&!skip&&run===me;t+=.1)await wait(.1)};
await hold(.9);for(const l of OPEN){if(skip||run!==me)break;p.textContent=l;p.style.opacity=1;await hold(2+l.length*.045);p.style.opacity=0;await hold(1.1)}
if(run!==me)return;o.style.display='none';o.onclick=null;cut(0);$('#fade').style.opacity=1;fade(0,2.2)}
async function glimpse(){S.seen=1;""")
# he calls it the bad ending
rep("['The proud ending','You sold every one of them.","['The bad ending','You sold every one of them.")
rep(r"[42,'The ending where he\'s proud of you']","[42,'The bad ending']")
open(p,'w').write(s);print('p144 ok')
