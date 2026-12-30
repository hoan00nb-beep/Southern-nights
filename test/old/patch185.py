# TONIGHT item 31: the Judge's chair. It faces the way he does now, it is the size of a chair a man his height would own, and he sits ON it: thighs close to level, knees out in front, instead of perched on a bar-stool-high seat that his legs went down through.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("md(G,'chair',2.1,0,-1.86,CHA+.05,{s:[1.35,1.42,1.45],k:[.5,.38,.34],kt:{canv:[.6,.2,.18]}});",
    "md(G,'chair',2.168,0,-1.793,CHA-.75,{s:[1.2,1.15,1.2],k:[.5,.38,.34],kt:{canv:[.6,.2,.18]}});")
rep("['room',2.1,-1.72,.69]","['room',2.1,-1.72,.556]")
open(p,'w').write(s);print('p185 ok',len(s))
