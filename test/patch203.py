# HELD (big thing, not live): item 13, the doors that MOVE. The ones that stand still were redone in patch193; these three swing, so they were still plain slabs:
# the Swallow's batwings from the inside (now framed, louvred, with a shaped top), the undertaker's side door in town (planks and a brace), and the doctor's back-room door (four panels).
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("function DOORG(G,o){","const DLF={},dleaf=(n,f)=>DLF[n]||(DLF[n]=mk(f));\nfunction DOORG(G,o){")
rep("for(const s of[-1,1])draw(MS.cube,'wood',mul(T(s*.92,.7,6.93),RY(-s*a*(s>0?1:.82)),T(-s*.44,0,0),Sc(.88,1.2,.05)),[.42,.23,.15])",
    "for(const s of[-1,1])draw(dleaf('bat',g=>{const k=[.42,.23,.15];for(const x of[-.4,.4])g.box(x,0,0,.08,1.2,.05,k,1);for(const y of[0,.56,1.12])g.box(0,y,0,.72,.08,.05,k,1);for(let i=0;i<5;i++)for(const y0 of[.115,.675])g.box(0,y0+i*.087,0,.72,.055,.03,k.map(v=>v*(i%2?.82:1)),1);g.box(0,1.2,0,.52,.06,.05,k,1);g.box(0,1.26,0,.28,.05,.05,k,1)}),'wood',mul(T(s*.92,.7,6.93),RY(-s*a*(s>0?1:.82)),T(-s*.44,0,0)),ONE)")
rep("draw(MS.cube,'wood',mul(m,T(0,0,-.48),Sc(.05,2.04,.95)),[.4,.2,.13]);",
    "draw(dleaf('und',g=>DOORG(()=>g,{slab:1,nk:1,ww:.95,hh:2.04,k:[.4,.2,.13],style:'plank'})),'grain',mul(m,T(0,0,-.48),RY(-PI/2),T(0,0,-.05)),ONE);")
rep("draw(MS.cube,'wood',mul(T(4.1,0,o?1.42:.9),RY(o?-1.35:0),T(0,0,o?-.5:0),Sc(.05,2.2,1)),[.6,.42,.28])",
    "draw(dleaf('doc',g=>DOORG(()=>g,{slab:1,ww:1,hh:2.2,k:[.6,.42,.28]})),'grain',mul(T(4.1,0,o?1.42:.9),RY(o?-1.35:0),T(0,0,o?-.5:0),RY(-PI/2),T(0,0,-.05)),ONE)")
open(p,'w').write(s);print('p203 ok',len(s))
