import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ---- music by Kevin MacLeod, with the old homemade tunes still there behind a switch
r("const MUS={b:{},","const TR2={town:[78.430,.62],saloon:[62.889,.5],hotel:[76.577,.62],barber:[50.991,.5],under:[67.514,.7],woods:[72.911,.62],chase:[53.083,.66],title:[45.722,.6]};let NEWM=1;try{NEWM=localStorage.snMus==='0'?0:1}catch(e){}\nconst trk=k=>NEWM&&TR2[k]||TRK[k]||TR2[k];\nconst MUS={b:{},")
r("fetch('audio/'+k+'.mp3')","fetch('audio/'+(TR2[k]&&(NEWM||!TRK[k])?'m_':'')+k+'.mp3')")
r("n.loopEnd=.5+TRK[k][0]","n.loopEnd=.5+trk(k)[0]");r("o.g.gain.setTargetAtTime(v*TRK[k][1]","o.g.gain.setTargetAtTime(v*trk(k)[1]")
r("if(K.length>3){","if(K.length>2){")
r("const k=S.demo?'saloon':","const k=mode==='title'&&NEWM?'title':S.demo?'saloon':")
r("let v=1,n=1;if(scn==='town'","let v=1,n=k==='title'?.35:1;if(scn==='town'")
r('<button id="mhome">Back to title</button></div>','<button id="mhome">Back to title</button><button id="mmus"></button></div>')
r("$('#cred').onclick=()=>{","const musSay=()=>$('#mmus').innerHTML=NEWM?'Music: new<small>Kevin MacLeod. Tap for the old homemade music.</small>':'Music: old<small>The homemade music. Tap for the new.</small>';musSay();$('#mmus').onclick=()=>{NEWM=NEWM?0:1;try{localStorage.snMus=NEWM?'1':'0'}catch(e){}for(const k in TR2){if(MUS.on[k])MUS.stop(k);delete MUS.b[k];delete MUS.w[k]}MUS.cur=null;musSay()};\n$('#cred').onclick=()=>{A.init();")
# ---- credits
i=s.index('<div id="credits"');j=s.index('<button id="crb"',i)
s=s[:i]+'''<div id="credits" class="scr" hidden><h1>Credits</h1><h2>Southern Nights</h2><p>Created by Noah Brooks</p><p>Made with Claude</p>
<h2>Music</h2><p>"Southern Gothic", "Night of Chaos", "Amazing Plan - Distressed", "SCP-x5x (Outer Thoughts)", "Gone Beyond", "Ossuary 6 - Air", "Crowd Hammer" and "Feral Chase" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0). Cut into loops.</p>
<h2>Sounds</h2><p>"Tolling Bell SFX" by Fun Gi Development, from OpenGameArt.org. Licensed under Creative Commons: By Attribution 3.0 (creativecommons.org/licenses/by/3.0). Echo added.</p><p>Free recordings (CC0) from OpenGameArt.org: Kenney (kenney.nl), qubodup, rubberduck, Fantozzi, AntumDeluge, Department64, w.forster.1, Cough-E, sinny, kurt, bonebrah, Vinrax, Kerzoven, IgnasD, Luckius, Wolfgang_, LokiF, independent.nu</p>
<h2>Props and textures</h2><p>Western props by Lucian Pavel, and textures by Screaming Brain Studios, from OpenGameArt.org (CC0)</p>
<h2>Lettering</h2><p>Rye by Sorkin Type Co, Sancreek by Vernon Adams, IM Fell English by Igino Marini, UnifrakturCook by j. 'mach' wust and Peter Wiegel, and Nothing You Could Do by Kimberly Geswein (SIL Open Font License). Smokum (Apache License 2.0).</p>'''+s[j:]
r("#credits p{margin:0 0 8px}","#credits p{margin:0 0 8px;font-size:17px;user-select:text;-webkit-user-select:text}")
r("$('#cred').onclick=()=>{A.init();","$('#title').addEventListener('pointerdown',()=>A.init());$('#cred').onclick=()=>{A.init();")
open(p,'w').write(s)
