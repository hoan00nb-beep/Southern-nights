# the version with the Blender models in it: the rougarou's head, and Nobody's face and hands. Reads the ordinary game and writes a separate one
p='/home/claude/game/index.html';out='/home/claude/game3d/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
MDLSRC=open('/home/claude/mdl/mdl.js').read()
a=s.index('function wolfHead(h0,q){');b=s.index('const RAWK=',a)
s=s[:a]+MDLSRC+"""/* his head is the one modelled in Blender now: the skull, a jaw that still drops when he howls or bites, and eyes that still burn */
function wolfHead(h0,q){const jaw=q.jaw||0,ey=q.out??1;draw(BMD.wh,'white',h0);draw(BMD.wj,'white',mul(h0,T(...BMD.piv),RX(-.3+jaw*.55)));draw(BMD.we,'white',h0,[1.1*ey,1.0*ey,.8*ey],ey)}
"""+s[b:]
# Nobody with his skin off: the modelled face in place of the old one, and no glowing eyes in it, only the sockets
rep("dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);","if(p.f===FC.raw)dr(BMD.nf,'white',hd,p.tn||ONE);else dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);")
rep("if(p.f.m.tn)dr(p.f.m.tt,'teeth',hd,[.97,.95,.92],.08);","if(p.f.m.tn&&p.f!==FC.raw)dr(p.f.m.tt,'teeth',hd,[.97,.95,.92],.08);")
rep("if(EYES&&!p.noeyes)for(const e of p.f.eyes){","if(EYES&&!p.noeyes&&p.f!==FC.raw)for(const e of p.f.eyes){")
# and his hands
rep("else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',","else if(p.rawh&&!p.hdk)dr(s>0?BMD.hl:BMD.hr,'white',mul(H,T(0,.03,0)));else dr(handM(s,hb||p.rawh?1:0,C0,round(clamp(pt)*4)),'white',")
rep("if(p.cw>.1&&p.rawh)dr(clawM(","if(0&&p.cw>.1&&p.rawh)dr(clawM(")
rep("<title>Southern Nights</title>","<title>Southern Nights (new models)</title>")
#@@MORE
open(out,'w').write(s)
