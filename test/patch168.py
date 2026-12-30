# v1.20 (Noah, 29 Dec 19:38 voice): "What if it lays open under the bed, and if you've seen the woods cutscene, it'll do a
# cutscene where it zooms in on it for a second when you walk in." -> "Yeah." No words. The camera does it.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the tin lies open under the cot, with everything in it showing, and the lid off to one side
rep("if(S.show!=='tin'&&!S.rip){draw(MS.cube,'white',mul(T(1.98,.05,-.32),RY(.25),Sc(.4,.1,.27)),[.36,.34,.3]);draw(MS.cube,'white',mul(T(1.98,.098,-.32),RY(.25),Sc(.415,.018,.285)),[.46,.43,.37])}",
"if(S.show!=='tin'&&!S.rip){const m=mul(T(1.84,.037,-.4),RY(.25),Sc(.7));draw(TRAY,'white',m,ONE,.04);draw(WATM,'white',mul(m,T(-.17,-.02,-.06),RY(.5)),ONE,.14);draw(MS.ring,'white',mul(m,T(-.13,-.034,.12),Sc(1.1)),[.95,.76,.34],.2);draw(RIBM,'cloth',mul(m,T(.05,-.02,.09),RY(-.4),Sc(1.15)),ONE,.1);draw(MS.shoe,'white',mul(m,T(.17,.0,-.03),RY(2.6),Sc(.95,.75,.75)),[.52,.3,.24],.08);draw(MS.cube,'white',mul(T(2.02,.004,.02),RY(-.5),Sc(.415,.018,.285)),[.4,.37,.32])}")
rep("aim(c,[1.98,.06,-.32]),fov:44});A.n(.12,.3,2400,900,'bandpass');","aim(c,[1.84,.05,-.4]),fov:44});A.n(.12,.3,2400,900,'bandpass');")
# once you've seen the family in the woods, the first time you walk in the camera goes to it
rep("let LAMPW=1,SLYB=1,CABN=1,SIRQ=1,DOC1=1;","let LAMPW=1,SLYB=1,CABN=1,SIRQ=1,DOC1=1,TINZ=1;\nconst tinDue=()=>TINZ&&(S.fam===15||S.fs)&&!S.tz&&!S.rip&&!S.clo&&!S.chase&&S.nm!==1;\nasync function tinZoom(){const me=run;S.tz=1;S.tb=1;save();cut(1);const c={x:.95,y:.75,z:.15},a=[1.84,.05,-.4];await wait(.35);A.s('sting',.45);A.drone(.2,.6);await camTo(.8,{...c,...aim(c,a),fov:46,sy:0});await tween(1.3,t=>cam.fov=lerp(46,22,t));await wait(.8);if(run!==me)return;A.drone(.05,1);await back(.7);cut(0)}")
rep("if(to==='sal'&&S.sq&&S.sq.take&&!S.fin&&S.nm!==1)return dragOut();cut(0);if(t)cap(t,0,4)}","if(to==='sal'&&S.sq&&S.sq.take&&!S.fin&&S.nm!==1)return dragOut();cut(0);if(to==='cab'&&tinDue())await tinZoom();if(t)cap(t,0,4)}")
rep("tb:S.tb,rip:S.rip,","tb:S.tb,tz:S.tz,rip:S.rip,")
rep("'Opened the tin under the cot.'","'Saw what\\'s in the tin under the cot.'")
open(p,'w').write(s);print('p168 ok',len(s))
