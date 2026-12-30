# v1.21 (Noah, 29 Dec 20:00-20:02 voice): "start building these [room sketches] out" - the cabin first; and
# "we'll have to add shift as a crouch button" (for the low gaps in the undertaker's cellar, which comes later).
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- crouch ----------
rep("['run','Run','Space',7],","['run','Run','Space',7],['crouch','Crouch','ShiftLeft',1],")
rep("['turn','Turn around','KeyQ',1],","['turn','Turn around','KeyQ',11],")
rep("KO.swap=o.s?1:0;KO.inv=o.i?1:0}}catch(e){}","KO.swap=o.s?1:0;KO.inv=o.i?1:0;if(PM.turn===PM.crouch)PM.turn=11}}catch(e){}")
rep("const RUN={s:1,v:0,w:0,out:0,on:0,tg:0,b:-1,sh:-1};","const RUN={s:1,v:0,w:0,out:0,on:0,tg:0,b:-1,sh:-1};\n/* getting down low. Hold the key, or tap the button to stay down */\nconst CR={v:0,tg:0},crOn=()=>mode==='play'&&!S.yg&&!S.chase&&(K.ShiftLeft||K.ShiftRight||CR.tg);")
rep("function move(dt){let jx=(K.KeyD?1:0)-(K.KeyA?1:0)","function move(dt){CR.v=lerp(CR.v,crOn()?1:0,min(1,dt*9));let jx=(K.KeyD?1:0)-(K.KeyA?1:0)")
rep("sp=(runTick(dt,l>.3&&wd<=.02&&!S.yg),","sp=(1-.45*CR.v)*(runTick(dt,l>.3&&wd<=.02&&!S.yg&&CR.v<.3),")
rep("y:(S.yg?1.14:1.62)+FL(pl.x,pl.z)","y:(S.yg?1.14:1.62-.6*CR.v)+FL(pl.x,pl.z)")
rep("PAD.run=PAD.on&&b[PM.run];","PAD.run=PAD.on&&b[PM.run];if(PAD.on&&hit(PM.crouch)&&mode==='play')CR.tg=CR.tg?0:1;")
rep('<button id="run" hidden>Run</button>','<button id="run" hidden>Run</button><button id="cro" hidden>Crouch</button>')
rep("#run.on{background:var(--ink);color:#160a09}","#run.on{background:var(--ink);color:#160a09}#cro{position:absolute;right:14px;bottom:calc(max(24vh,172px) + 142px);width:66px;height:66px;min-height:0;padding:0;border-radius:50%;font-size:15px;opacity:.8;z-index:3}#cro.on{background:var(--ink);color:#160a09}")
rep("@media(max-height:440px){#run{bottom:88px}","@media(max-height:440px){#run{bottom:88px}#cro{bottom:160px}")
rep("if(b!==RUN.b){RUN.b=b;el('#run',b)}","if(b!==RUN.b){RUN.b=b;el('#run',b);el('#cro',b)}")
rep("if(b)$('#run').className=RUN.on||RUN.tg?'on':''}","if(b){$('#run').className=RUN.on||RUN.tg?'on':'';$('#cro').className=CR.tg?'on':''}}")
rep("thumb($('#run'),()=>{RUN.tg=RUN.tg||RUN.out?0:2.5});","thumb($('#run'),()=>{RUN.tg=RUN.tg||RUN.out?0:2.5});thumb($('#cro'),()=>{CR.tg=CR.tg?0:1});")
rep("${keyN(KM.run)} to run, ${keyN(KM.jour)} for your journal. Sound up.`","${keyN(KM.run)} to run, ${keyN(KM.crouch)} to crouch, ${keyN(KM.jour)} for your journal. Sound up.`")
rep("${padN(PM.run)} to run, ${padN(PM.jour)} for your journal.`","${padN(PM.run)} to run, ${padN(PM.crouch)} to crouch, ${padN(PM.jour)} for your journal.`")
# ---------- the cabin: his house ----------
a="w.box(0,.05,2.93,1,2.05,.06,[.38,.22,.14],1.4);col(-4,-3,-4,4);col(3,4,-4,4);col(-4,4,-4,-3);col(-4,4,3,4)});"
b="""w.box(0,.05,2.93,1,2.05,.06,[.38,.22,.14],1.4);
/* a chimney on the back wall. The hearth is his: good boots, a strop, a hook with no cane on it */
{const bk=G('brick'),K=[.6,.57,.54];bk.box(-.2,0,-2.71,1.7,2.5,.58,K,2);bk.box(-.2,0,-2.3,1.95,.09,.42,[.52,.5,.48],1);W.box(-.2,.09,-2.42,.9,.72,.03,[.03,.025,.025]);w.box(-.2,1.22,-2.4,1.95,.08,.24,d,1);
bk.box(-.2,.81,-2.44,1.14,.14,.07,[.74,.71,.67],1);for(let i=0;i<3;i++)at(mul(T(-.42+i*.22,.1,-2.33),RY(1.2+i*.5),RZ(.2)),()=>W.box(0,0,0,.08,.08,.46,[.3,.22,.16]));W.box(-.2,.09,-2.3,.7,.02,.22,[.42,.41,.4]);at(T(.25,.09,-2.2),()=>W.lathe([[.1,0],[.13,.1],[.1,.2],[.03,.24],[.001,.24]],8,[.1,.1,.11]));
for(const e of[0,1])at(mul(T(.92+e*.22,0,-2.62),RY(.25-.5*e)),()=>{W.box(0,0,0,.1,.32,.12,[.1,.07,.05]);W.box(0,0,.1,.1,.09,.2,[.1,.07,.05])});
W.box(1.28,1.0,-2.965,.06,.62,.02,[.4,.24,.15]);W.box(1.28,1.62,-2.96,.03,.03,.06,[.5,.46,.4]);W.box(.98,1.55,-2.94,.03,.03,.1,[.5,.46,.4]);W.box(.98,1.52,-2.9,.03,.06,.03,[.5,.46,.4]);col(-1.08,.68,-3,-2.42)}
/* the cot's in a nook: a stub of wall at its foot, a rope across, and a blanket pulled back along it */
w.box(2.63,0,.34,.74,2.5,.08,[.4,.27,.18],1);col(2.26,3,.28,.4);W.box(1.72,2.1,-1.33,.016,.016,3.34,[.52,.44,.3]);
{const C2=G('linen'),k2=[.33,.25,.22];C2.box(1.72,.38,-2.74,.1,1.72,.46,k2,2);C2.box(1.72,1.5,-2.3,.07,.6,.5,k2,1);C2.box(1.72,1.8,-1.85,.05,.3,.5,k2,1)}
/* Nobody's bucket and the other cup. Those are the only things in here that are his */
at(T(.92,0,-1.72),()=>{W.lathe([[.12,0],[.155,.25],[.145,.25],[.115,.02],[.001,.02]],10,[.4,.36,.31]);W.lathe([[.001,.18],[.135,.18]],10,[.2,.26,.28])});at(T(1.12,0,-1.5),()=>W.lathe([[.035,0],[.04,.08],[.034,.078],[.001,.05]],8,[.6,.58,.52]));
/* how the man in the cot talks: a pencil stub, and every note he ever wrote */
for(let i=0;i<8;i++)at(mul(T(-2.22,.772+i*.004,1.3),RY(i*.55)),()=>W.box(0,0,0,.15,.003,.2,[.82,.78,.66]));at(mul(T(-1.72,.774,1.38),RY(.7)),()=>W.box(0,0,0,.012,.012,.11,[.78,.62,.2]));
/* boards over the window, and the one gap. What gets in lies across the table and the floor */
for(let i=0;i<3;i++)w.box(-1.9,1.14+i*.4,2.9,1.34,.3,.03,[.3,.2,.13],1);
col(-4,-3,-4,4);col(3,4,-4,4);col(-4,4,-4,-3);col(-4,4,3,4)});"""
rep(a,b)
# the red sleeve shut in the closet door
rep("/* what he left */if(S.rip)for(let i=0;i<11;i++)","if(!S.rip&&!(S.wd>.02)){draw(MS.cube,'cloth',mul(T(2.375,.86,1.25),RZ(.06),Sc(.02,.3,.07)),RED);draw(MS.cube,'cloth',mul(T(2.368,.8,1.25),Sc(.022,.07,.09)),RED.map(v=>v*.7))}\n/* the light that gets in through the boards */{const f=.55+.08*sin(tm*.7);draw(MS.cube,'white',mul(T(-1.9,.774,1.1),RY(.04),Sc(.05,.002,.8)),[.9,.62,.38],f*.75);draw(MS.cube,'white',mul(T(-1.76,.005,-.12),RY(.09),Sc(.07,.002,1.5)),[.9,.62,.38],f*.5)}\n/* what he left */if(S.rip)for(let i=0;i<11;i++)")
open(p,'w').write(s);print('p169 ok',len(s))
