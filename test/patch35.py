import re,json
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("/* ============ sound, all synthesised ============ */","""/* ============ sound ============
   audio/*.mp3 sits next to this page. Music is one looping file per place (see TRK) and every effect is in audio/sfx.mp3.
   To swap a song, replace its mp3. If a file won't load, the old synthesised sounds play instead. */""")
r("this.o.gain.value=this.on?.7:0;this.o.connect(c.destination);","this.o.gain.value=this.on?.7:0;const lm=c.createDynamicsCompressor();lm.threshold.value=-7;lm.ratio.value=12;lm.knee.value=5;lm.attack.value=.002;lm.release.value=.18;this.o.connect(lm).connect(c.destination);MUS.boot();")
r("drone(v,t=1.5){if(this.c)","drone(v,t=1.5){this.dv=v;if(this.c)")
r("step(v=.12){this.n(.09,v,R(260,420),90)},door(){for(let i=0;i<4;i++)this.n(.06,.35,900,200,'lowpass',i*.09)},bell(){",
"""/* play one recorded effect. v loudness, q pitch, d delay, w left/right */
s(k,v=1,q=1,d=0,w=0){const c=this.c,m=SFX[k];if(!c||!this.sb||!m)return false;const n=c.createBufferSource(),g=c.createGain();n.buffer=this.sb;n.playbackRate.value=q;g.gain.value=v;let o=n.connect(g);if(w&&c.createStereoPanner){const p=c.createStereoPanner();p.pan.value=w;o=o.connect(p)}o.connect(this.o);n.start(c.currentTime+d,this.so+m[0],m[1]);return true},
step(v=.12){const k=scn==='town'||scn==='out'?'dirt':'wood';this.s(k+(1+floor(random()*4)),v*(k==='dirt'?2.6:3.4),R(.9,1.1),0,R(-.08,.08))||this.n(.09,v,R(260,420),90)},
door(k){this.s(k||pick(['door1','door2']),k==='swing'?.8:.75,R(.93,1.06))||[0,1,2,3].forEach(i=>this.n(.06,.35,900,200,'lowpass',i*.09))},lock(k='locked'){this.s(k,.8,R(.94,1.06))||this.door()},
bell(){if(this.s('bell',.75))return;""")
r("wail(){this.scream();","wail(){if(this.s('wail',1,R(.94,1.05)))return;this.scream();")
r("crack(){for(","crack(){if(this.s('crack',.9,R(.9,1.08)))return;for(");r("gulp(){this.t(","gulp(){if(this.s('gulp',1.15))return;this.t(")
r("shot(){this.n(","shot(){if(this.s('shot',1.4))return;this.n(");r("cash(){this.t(","cash(){if(this.s('coins',.6,R(.95,1.08)))return;this.t(")
r("card(){this.n(","card(){if(this.s(pick(['card1','card2','card3']),.75,R(.92,1.1)))return;this.n(");r("scream(){this.t(","scream(){if(this.s('scream',.9,R(.92,1.06)))return;this.t(")
r("let pn=0;function piano(){if(scn!=='sal'||S.quiet||!A.c)return;","""const SFX=%s;
/* ---- the music ---- */
const TRK={town:[76.8,.62],saloon:[63.36,.5],hotel:[64,.62],barber:[48,.5],under:[66,.7],woods:[60/74*64,.62],chase:[60/148*64,.8],night:[24,.75]};
const MUS={b:{},w:{},on:{},v:{},cur:null,boot(){this.get('sfx').then(b=>{if(!b)return;const d=b.getChannelData(0),n=min(d.length,b.sampleRate*.35);let i=0;while(i<n&&abs(d[i])<.35)i++;A.so=i<n?i/b.sampleRate:.1;A.sb=b})},
get(k){return this.w[k]||(this.w[k]=fetch('audio/'+k+'.mp3').then(r=>r.ok?r.arrayBuffer():Promise.reject()).then(a=>new Promise((y,n)=>A.c.decodeAudioData(a,y,n))).then(b=>{if(k!=='sfx')this.b[k]=b;return b}).catch(()=>{this.bad=1;return null}))},
play(k){if(this.on[k])return;const o=this.on[k]={};this.get(k).then(b=>{if(!b||this.on[k]!==o){if(!b)delete this.on[k];return}const c=A.c,n=o.n=c.createBufferSource(),g=o.g=c.createGain();n.buffer=b;n.loop=true;n.loopStart=.5;n.loopEnd=.5+TRK[k][0];g.gain.value=0;n.connect(g).connect(A.o);n.start(0,k==='night'?R(.5,20):.06);o.t=-1})},
stop(k){const o=this.on[k];if(!o)return;delete this.on[k];if(o.g){const c=A.c,t=c.currentTime;o.g.gain.setTargetAtTime(0,t,.5);o.n.stop(t+3)}/* let go of old songs so a phone doesn't hold them all */const K=Object.keys(this.b).filter(q=>!this.on[q]);if(K.length>2){delete this.b[K[0]];delete this.w[K[0]]}},
vol(k,v,s=.7){const o=this.on[k];if(!o||!o.g||abs(o.t-v)<.012)return;o.t=v;o.g.gain.setTargetAtTime(v*TRK[k][1],A.c.currentTime,s)},
tick(dt){if(!A.c||this.bad===2)return;
const k=S.demo?'saloon':S.chase?'chase':{town:'town',sal:'saloon',lob:'hotel',room:'hotel',hall:'hotel',my:'hotel',doc:'hotel',bsh:'barber',cel:'under',cab:'under',out:'woods'}[scn],o=scn==='town'||scn==='out';
if(k!==this.cur){if(this.cur)this.stop(this.cur);this.cur=k}if(!this.on[k])this.play(k);if(o&&!this.on.night)this.play('night');if(!o&&this.on.night)this.stop('night');
/* everything goes quiet when he's close, the crickets first */
let v=1,n=1;if(scn==='town'&&!S.ch2&&mode!=='title'&&S.seen){const d=hypot(rider.x-pl.x,rider.z-pl.z);v=clamp((d-5)/9);n=clamp((d-9)/12)}
if(S.chase){v=S.go2&&mode==='play'?1:0;n=0}else{if(S.quiet)v=n=0;if(mode==='over')v=n=0;const q=A.dv||0;if(q>.15)v*=.25;if(dl)v*=.7;if(mode==='cards')v*=.75}
this.vol(k,v,v<.05?.35:S.chase?.05:.9);this.vol('night',n,n<.05?.25:1.2);
/* now and then, something out there. Or the building */
if(mode==='play'&&v>.6&&(this.nx=(this.nx??R(9,16))-dt)<0){this.nx=o?R(22,48):R(11,30);const w=R(-.9,.9);if(o)A.s(random()<.6?'owl':'howl',R(.16,.3),R(.94,1.05),0,w);else A.s(scn==='sal'&&random()<.6?'glass':'settle',R(.18,.32),R(.88,1.1),0,w)}
if(S.chase&&!S.go2&&mode==='play'&&(this.hb=(this.hb??0)-dt)<0){this.hb=.78;A.s('beat',1.2)}}};
document.addEventListener('visibilitychange',()=>{if(A.c)document.hidden?A.c.suspend():A.c.resume()});
addEventListener('pointerdown',()=>{if(mode==='title')A.init()});
let pn=0;function piano(){if(scn!=='sal'||S.quiet||!A.c||MUS.on.saloon&&MUS.on.saloon.g)return;"""%open('/home/claude/snd/sfx.json').read().replace('"','').replace(' ',''))
r("dlgTick(dt);piano();","dlgTick(dt);MUS.tick(dt);piano();")
# locked doors rattle, the graveyard's chain rattles, the saloon doors swing
r("f:()=>{A.door();note('The graveyard.","f:()=>{A.lock('chain');note('The graveyard.")
for a in ["A.door();note('Locked","A.door();note(S.hc?'Locked","A.door();note('The undertaker"]:
    assert a in s,a; s=s.replace(a,a.replace('A.door()','A.lock()'))
r("A.door(),note('Locked. It was swinging","A.lock(),note('Locked. It was swinging");r("(A.door(),note('Locked.'))","(A.lock(),note('Locked.'))")
r("A.door();if(S.ch2)return note('Locked","A.lock();if(S.ch2)return note('Locked");r("A.door();S.hotel=1;note(","A.lock();S.hotel=1;note(");r("A.door();cap('Locked.'","A.lock();cap('Locked.'")
r("A.door();note('The doors only swing in.')","A.door('swing');note('The doors only swing in.')")
r("async function enter(){cut(1);A.door();","async function enter(){cut(1);A.door('swing');")
r("if(to!=='out'&&scn!=='out'||to==='cab'||scn==='cab')A.door();","if(to!=='out'&&scn!=='out'||to==='cab'||scn==='cab')A.door(to==='cel'||scn==='cel'||to==='cab'||scn==='cab'?'door3':scn==='sal'||to==='sal'?'swing':'');")
r("for(let i=0;i<14;i++){A.n(.35,.35,240,90,'lowpass',i*.18);A.t(R(1800,3000),.05,.03,'sine',1700,i*.19+.05)}","if(!A.s('wall',1))for(let i=0;i<14;i++){A.n(.35,.35,240,90,'lowpass',i*.18);A.t(R(1800,3000),.05,.03,'sine',1700,i*.19+.05)}")
r("await see(8,1.5,.7);A.drone(.35,.4);","await see(8,1.5,.7);A.drone(.35,.4);A.s('sting',.55);")
r("for(let i=0;i<4;i++){(i%2?H2:H1).push(nc());A.card();","A.s('riffle',.7);for(let i=0;i<4;i++){(i%2?H2:H1).push(nc());A.card();")
open(p,'w').write(s)
