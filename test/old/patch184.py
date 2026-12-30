# TONIGHT item 4 (rest of it): the journal can be read anywhere in town, so it says "the man at the hotel", not "the man upstairs"
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const heU=()=>S.jud?'the Judge':'the man upstairs',heUC=()=>S.jud?'The Judge':'The man upstairs',",
    "const heU=()=>S.jud?'the Judge':'the man at the hotel',heUC=()=>S.jud?'The Judge':'The man at the hotel',")
rep("b.replace(/the man upstairs/g,'the Judge').replace(/The man upstairs/g,'The Judge')",
    "b.replace(/the man (upstairs|at the hotel)/g,'the Judge').replace(/The man (upstairs|at the hotel)/g,'The Judge')")
rep("!S.met?[heUC()+' is at the hotel, waiting on me.']","!S.met?['The man in black is at the hotel, waiting on me.']")
open(p,'w').write(s);print('p184 ok',len(s))
