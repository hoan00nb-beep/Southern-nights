import json
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ---- recorded sounds
i=s.index("const SFX={");j=s.index("};",i)+2
m=json.load(open('/home/claude/snd/sfx.json'));s=s[:i]+"const SFX={"+",".join(f"{k}:[{a},{b}]" for k,(a,b) in m.items())+"};"+s[j:]
r("meow(v=.3,q=1,L=1){if(!this.c)return;","meow(v=.3,q=1,L=1){if(!this.c||this.s(pick(['meow1','meow2','meow3']),v*2.6,q*R(.95,1.05)))return;")
r("night:[24,.75]};","night:[36,.75],bog:[36,.8]};")
r("n.start(0,k==='night'?R(.5,20):.06);","n.start(0,k==='night'||k==='bog'?R(.5,20):.06);")
r("if(!o&&this.on.night)this.stop('night');","if(!o&&this.on.night)this.stop('night');\n/* the water has its own sounds, and you hear them before you see it */if(scn==='out'&&S.sw>.02&&!this.on.bog)this.play('bog');if(this.on.bog){if(scn!=='out')this.stop('bog');else this.vol('bog',S.quiet||mode==='over'?0:min(1,(S.sw||0)*1.2)*(S.si&&S.si.s?.6:1),1.2)}\n")
r("if(K.length>2){","if(K.length>3){")
# where things tear, splash and growl
r("const wet=(v=1)=>{A.n(.3,.85*v,460,90);A.n(.16,.5*v,1500,300,'bandpass',.04);","const wet=(v=1)=>{if(!A.s(pick(['rip','rip','splat']),.75*v,R(.82,1.12))){A.n(.3,.85*v,460,90);A.n(.16,.5*v,1500,300,'bandpass',.04)}")
r("S.bu=mkBurst(q);S.sp=0;q.hide=1;","S.bu=mkBurst(q);S.sp=0;q.hide=1;A.s('splat',1.3,.8);A.s('rip',1.2,.75,.05);")
r("burst(tx,tz,60,1.1);A.n(.7,1.3,3600,260);","burst(tx,tz,60,1.1);A.s('splash',1.3)||A.n(.7,1.3,3600,260);")
r("shake=0;A.n(1.4,.9,420,50);await wait(.4);if(run!==me)return;","shake=0;A.s('splash',1.1,.62);A.n(1.4,.9,420,50);await wait(.4);if(run!==me)return;")
r("async function heard(){const me=run;S.yg=0;cut(1);const q=ROU,x0=q.x,c={...cam};A.wail();","async function heard(){const me=run;S.yg=0;cut(1);const q=ROU,x0=q.x,c={...cam};A.s('growl',1.5);A.wail();")
s=s.replace("S.show='bot';A.s('glass',","S.show='bot';A.s('bottle',")
# ---- photographed grain, pressed down to the size of the old ones
tx=json.load(open('/home/claude/oga/tex.json'))
r("const fill=(x,c,w,h)=>{x.fillStyle=c;","""/* real surfaces laid over the painted ones as soon as they've loaded. CC0, see the credits */
const PIX="""+json.dumps(tx,separators=(',',':'))+""";
setTimeout(()=>{for(const k in PIX){const i=new Image();i.onload=()=>{gl.bindTexture(gl.TEXTURE_2D,TX[k]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);TX.ok=(TX.ok||0)+1};i.src=PIX[k]}});
const fill=(x,c,w,h)=>{x.fillStyle=c;""")
# ---- credits
r('<button id="wipe" hidden>','<button id="cred">Credits</button><button id="wipe" hidden>')
C='''<div id="credits" class="scr" hidden><div class="in"><h1>Credits</h1><h2>Southern Nights</h2><p>By Noah. Made with Claude.</p><h2>Sounds</h2><p>Recordings from OpenGameArt.org, all free to use (CC0):</p><p>Kenney (kenney.nl), qubodup, rubberduck, Fantozzi, AntumDeluge, Department64, w.forster.1, Cough-E, sinny, kurt, bonebrah, Vinrax, Kerzoven, IgnasD, Luckius, Wolfgang_, LokiF, independent.nu</p><h2>Textures</h2><p>Screaming Brain Studios, from OpenGameArt.org (CC0)</p><button id="crb">Back</button></div></div>
'''
r('<div id="pause" class="scr" hidden>',C+'<div id="pause" class="scr" hidden>')
r("function fsShow(){","$('#cred').onclick=()=>{el('#title',0);el('#credits',1)};$('#crb').onclick=()=>{el('#credits',0);el('#title',1)};\nfunction fsShow(){")
open(p,'w').write(s)
