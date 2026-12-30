p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# faces: brows up on the bone, one long shadow under them, nothing eye-shaped
r("soft(0,.14,74,.3+.16*G,.3);for(const s of[-1,1]){soft(s*.34,.2,34,.34+.16*G,.42,s*.12);","const v=o.faint||1;soft(0,.1,86,(.26+.14*G)*v,.42);for(const s of[-1,1]){soft(s*.36,.12,36,(.2+.12*G)*v,.95);")
r("scr([[s*.1,.24-b*.05],[s*.34,.285],[s*.66,.24+b*.05]],8,.7,.02,1.9);","scr([[s*.1,.355-b*.055],[s*.34,.4],[s*.68,.335+b*.05]],7,.55*v,.03,1.7);")
r("6,.42+.22*min(1,G),.022,1.6);","6,(.36+.2*min(1,G))*v,.03,1.5);")
r("soft(0,-.21,13,.6,.45);soft((faceN%2?1:-1)*.11,.0,10,.24,2.4);","soft(0,-.21,13,.55*v,.45);soft((faceN%2?1:-1)*.11,.0,10,.2*v,2.4);")
r("brow:.35,mouth:1,sock:18,sd:.86,old:0,U:44,V:58}","brow:.35,mouth:1,faint:.62,old:0,U:44,V:58}")
# the little man
r("const LNAME='Thrimble Skein';","const LNAME='Hezekiah Nettlebone';")
r("const o=shuf([...D.slice(i*3,i*3+3),...(S.nameK?[LNAME]:[])]),","const heard=LNAME+' (you heard him say it)',o=[...(S.nameK?[heard]:[]),...D.slice(i*3,i*3+3)],")
r("o[k]===LNAME","o[k]===heard")
r("if(m===3&&!S.nameK){S.nameK=1;save()}","if(m===3&&!S.nameK){S.nameK=1;save();A.bell();setTimeout(()=>{if(S.nameK&&!LM.hide&&scn==='sal'&&mode==='play')cap('That\\'s his name. I\\'ll know it when he asks.',0,4)},3600)}") if False else r("if(m===3&&!S.nameK){S.nameK=1;save()}","if(m===3&&!S.nameK){S.nameK=1;save();A.bell()}")
r("x:-5.4,z:4.0,y:.13,yaw:.3,pose:'sit',lean:.95,hp:.5","x:-5.55,z:3.4,y:.13,yaw:.3,pose:'sit',lean:SL,hp:SH",2)
r("const PE={\n","/* how far he's slumped over, asleep in his chair */\nconst SL=.42,SH=.72;\nconst PE={\n")
r("ch(-5.4,4,.3)","ch(-5.55,3.4,.3)")
r("q.lean=.95+(calm?0:sin(t*22)*.03)","q.lean=SL+(calm?0:sin(t*22)*.03)")
r("q.lean=lerp(.95,.1,t);q.hp=lerp(.5,-.05,t)","q.lean=lerp(SL,.1,t);q.hp=lerp(SH,-.05,t)")
r("q.lean=lerp(.1,.95,t);q.hp=lerp(-.05,.5,t)","q.lean=lerp(.1,SL,t);q.hp=lerp(-.05,SH,t)")
r("{x:-5.3,z:4.2,y:.9,r:2,l:()=>'Wake him'","{x:-5.5,z:3.5,y:.9,r:2,l:()=>'Wake him'")
open(p,'w').write(s)
