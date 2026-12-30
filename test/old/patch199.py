# HELD (big thing, not live): "slimmer models for all the faces, all except the judge". Every head but the judge's (and the rougarou's wolf head) is drawn 12% narrower, side to side.
# Hats, hair, glasses, eyes and everything else that sits on a head narrows with it. One number (FSL) sets how much.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("bodyM=p=>{const b=bodyM0(p);return p.mc&&p.mc.w>.001?mcBody(p,b):b},","FSL=.88,bodyM=p=>{const b0=bodyM0(p),b=p.mc&&p.mc.w>.001?mcBody(p,b0):b0;if(p!==rider&&!p.wolf&&!b._sl){b.hd=mul(b.hd,Sc(FSL,1,1));b._sl=1}return b},")
open(p,'w').write(s);print('p199 ok',len(s))
