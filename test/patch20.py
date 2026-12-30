p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("frown:-1.6,lip:'rgba(170,80,66,.55)'}","frown:-1.6,lip:'rgba(170,80,66,.55)',U:44,V:58}")
r("if(o.hairc){x.fillStyle=o.hairc;","if(o.hairc&&!o.bald){x.fillStyle=o.hairc;")
r("E=mul(G,T(e[0]*1.04,e[1]-.003,e[2]+.026))","E=mul(G,T(e[0]*1.04,e[1]-.003,e[2]+.031))")
r("cel:[[.62,.48,.37],[.42,.32,.25]","cel:[[.74,.57,.44],[.5,.38,.3]")
r("specs:1,sp0:0,lens:1,mo:0,gape:0,smile:.55","es:.0195,specs:1,sp0:0,lens:1,mo:0,gape:0,smile:.55")
r("specs:0,sp0:0,lens:0,mo:0,gape:0,smile:0,lean:.24","es:.0165,specs:0,sp0:0,lens:0,mo:0,gape:0,smile:0,lean:.24")
r("Object.assign(p,{f:KF[1],smile:0,mo:0,gape:0,_g:-1})","Object.assign(p,{f:KF[1],es:.0165,smile:0,mo:0,gape:0,_g:-1})")
r("p.f=KF[0];await wait(.35)","p.f=KF[0];p.es=.0195;await wait(.35)")
open(p,'w').write(s)
