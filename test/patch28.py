p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("[s*.34,.4],[s*.68,.335+b*.05]","[s*.36,.378],[s*.68,.345+b*.05]")
r("brow:.35,mouth:1,faint:.62","brow:1.15,mouth:1,faint:.62")
r("w:.86,h:.95,x:-1.6,z:-3.35","w:.86,h:1.03,hs:1.09,x:-1.6,z:-3.35")
open(p,'w').write(s)
