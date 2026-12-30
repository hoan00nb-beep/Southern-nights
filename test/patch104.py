p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r("'Somebody\\'s humming behind those bottles.'}[scn]()};","'Somebody\\'s humming behind those bottles.'}[scn]?.()||''};")
r("und:()=>S.el===1?'Nobody\\'s here. It has to be around somewhere.':","und:()=>S.el===1?'There\\'s a ladder behind that counter.':")
open(p,'w').write(s)
s=open(p).read()
i=s.index("Object.assign(S,{ch2:1,quiet:0,mark:null});")
r("Object.assign(S,{ch2:1,quiet:0,mark:null});","for(const m of MP)goHome(m);Object.assign(S,{ch2:1,quiet:0,mark:null});")
r("hands();if(!S.mark){el('#tbl',0);","hands();/* nobody else gets to be in that chair */if(S.mark&&(S.mark.hide||hypot(S.mark.x-2.6,S.mark.z-.52)>.3))S.mark=null;for(const m of MP)if(m!==S.mark&&!m.hide&&hypot(m.x-2.6,m.z-.52)<1){goHome(m);if(m===MP[3]&&S.ch2)m.hide=1}if(!S.mark){el('#tbl',0);")
r("known:1,stare:1,look:null});A.step();await walkP(m,[[3.4,-.3],[2.6,.2]],1.7);","known:1,stare:1,look:null,mc:null,scr:0});A.step();const me=run;await walkP(m,[[3.4,-.3],[2.6,.2]],1.7);if(run!==me)return;")
open(p,'w').write(s)
