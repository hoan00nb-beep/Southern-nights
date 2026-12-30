p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# the siren: loud enough to hear from the first step into the swamp, and it grows from there
r("if(q.t<8)return;/* she starts on the far side from you */","if(q.t<2.5)return;/* she starts on the far side from you */")
r("SING.set(.75*n**1.8*clamp(q.st/3),-sin(o)*.8,n)","SING.set((.42+.5*n**1.4)*clamp(q.st/2.5),-sin(o)*.7,.35+.65*n)")
# Hezekiah: subtitles, no tune under them
a=s.index("/* the closer you are, the more of it you can make out */");b=s.index("cap(SONG()[i][1],0,3.7);",a)
s=s[:a]+"/* you read this one. She's the one you hear */\nif(d>17){D.t=.3;return}const i=d<8&&!S.hn?3:D.k++%(d<8?4:3);"+s[b:]
r("SONG=()=>[[15,","SONG=()=>[[17,")

# Noah's lines: he gives yours back, and a name you didn't ask for
r("await say(N,'Here! Take it! It never fit me anyhow!');","q.gape=0;q.mo=0;await say(N,'Well, since you know my name, I\\'ve got no use for yours. Here.');")
a=s.index("await say(N,'Take all of them! I don\\'t want any of them!');");b=s.index("sh=0;tw=tw.filter(w=>w.d!==90);q.hr=0;",a);k=len("sh=0;tw=tw.filter(w=>w.d!==90);q.hr=0;")
s=s[:a]+"""sh=0;tw=tw.filter(w=>w.d!==90);q.hr=0;q.aR=q.aL=null;await wait(.7);A.t(1180,2,.04,'sine',1230);{const g0=cam.fov;await tween(1.6,t=>{q.smile=lerp(.1,1.25,t);q.hp=-.06*t;q.lean=.14*t;q.hr=.12*t;cam.fov=lerp(g0,30,t);track(q,.15)()})}await say(N,'But here\\'s a name you don\\'t wanna know.');await wait(.6);await say(N,JNAME+'.');S.jn=S.jn||2;save();A.t(58,2.4,.3,'sine',44);await wait(.9);await camTo(.35,{fov:46});q.hr=0;q.hp=-.1;"""+s[b+k:]
r("q.gape=.2;A.wail();laugh(5,640);","q.gape=.2;laugh(12,520);")
r("cap('Mine wasn\\'t the only name he had.',0,5)","cap('Who\\'s '+JNAME+'?',0,5)")
# you don't know whose name it is, so all you can do is ask
r("nm=S.jn?['Say his name']:[]","nm=S.jn===2?['Ask who '+JNAME+' is']:S.jn?['Say his name']:[]")
r("await say('','\"'+JNAME+'.\"');A.drone(0,.03);const s0=rider.smile;await tween(1.6","await say('',S.jn===2?'\"Who\\'s '+JNAME+'?\"':'\"'+JNAME+'.\"');A.drone(0,.03);const s0=rider.smile;await tween(1.6")
open(p,'w').write(s)
