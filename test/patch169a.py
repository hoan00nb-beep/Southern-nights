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
open(p,'w').write(s);print('p169a ok',len(s))
