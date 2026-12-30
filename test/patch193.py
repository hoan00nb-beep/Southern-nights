# HELD (big thing, not live): item 13, the doors. Every door in the game was two boxes and a cube for a knob. One builder now makes all of them:
# a frame with a cap and a worn sill, a leaf with four raised panels (or planks with a Z brace: the undertaker's), a plate, a turned knob, a keyhole and three hinges.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
DOOR=r"""/* a door worth looking at: a frame with a cap, a panelled or planked leaf, a plate, a knob, a keyhole, hinges, a worn sill. It stands on its own origin and faces +z */
function DOORG(G,o){const w=G('grain'),W=G('white'),ww=o.ww||.95,hh=o.hh||2.1,k=o.k||[.4,.2,.13],f=o.fk||k.map(v=>v*.6),m=(c,q)=>c.map(v=>v*q),sd=o.side||1,br=o.glow?[1.6,1.3,.7]:[.85,.66,.3];
if(!o.slab){for(const s of[-1,1])w.box(s*(ww/2+.075),0,0,.15,hh+.1,.1,f,1.2);w.box(0,hh+.02,0,ww+.44,.17,.12,f,1.2);w.box(0,hh+.19,.015,ww+.56,.05,.16,m(f,.8),1);w.box(0,-.01,.03,ww+.12,.05,.17,m(f,.7),1)}
w.box(0,.03,.03,ww,hh-.03,.04,m(k,.72),1.4);
if(o.style==='plank'){const n=5,pw=ww/n;for(let i=0;i<n;i++)w.box(-ww/2+pw*(i+.5),.03,.045,pw-.014,hh-.03,.035,m(k,i%2?.92:1.04),1.4);for(const y of[.3,hh-.42])w.box(0,y,.068,ww-.05,.13,.028,m(k,.78),1);at(mul(T(0,(.3+hh-.42)/2+.065,.066),RZ(atan2(hh-.85,ww-.1)*sd)),()=>w.box(0,-.055,0,hypot(hh-.85,ww-.1),.11,.026,m(k,.74),1))}
else{const st=.13,mu=.09,pw=(ww-2*st-mu)/2,lo=.95;for(const s of[-1,1])w.box(s*(ww/2-st/2),.03,.052,st,hh-.03,.032,k,1.4);for(const[y,h]of[[.03,.22],[lo,.17],[hh-.17,.17]])w.box(0,y,.052,ww-2*st,h,.032,k,1.4);w.box(0,.25,.052,mu,hh-.42,.032,m(k,.96),1.4);
for(const s of[-1,1])for(const[y,h]of[[.25,lo-.25],[lo+.17,hh-.34-lo]]){const x=s*(mu/2+pw/2);w.box(x,y+.045,.05,pw-.09,h-.09,.022,m(k,1.12),1);w.box(x,y+.085,.062,pw-.17,h-.17,.018,m(k,.9),1)}}
if(!o.nk){const x=sd*(ww/2-.075);W.box(x,.95,.082,.055,.2,.012,[.3,.25,.18]);at(mul(T(x,1.07,.09),RX(PI/2)),()=>W.lathe([[.001,.052],[.02,.05],[.03,.036],[.026,.018],[.012,.012],[.012,0]],8,br));W.box(x,.985,.09,.012,.032,.004,[.04,.03,.025]);for(const y of[.22,1.0,hh-.28])W.box(-sd*(ww/2+.004),y,.062,.03,.1,.035,[.16,.14,.13])}}
"""
rep("SC.town=scene((G,sign,col)=>{",DOOR+"SC.town=scene((G,sign,col)=>{")
rep("if(o.door!=='bat'){w.box(0,.18,.03,1.25,2.35,.08,dk.map(v=>v*.6),1.4);w.box(0,.3,.08,.95,2.05,.06,[.4,.2,.13],1.4);o.nk||G('white').box(.36,1.25,.14,.06,.06,.06,[1.6,1.3,.7])}",
    "if(o.door!=='bat'){at(T(0,.18,.04),()=>DOORG(G,{ww:.95,hh:2.2,k:o.dk||[.4,.2,.13],fk:dk.map(v=>v*.6),nk:o.nk,glow:1,style:o.ds}))}")
rep("const door=(m,k)=>at(m,()=>{w.box(0,0,.02,1.15,2.3,.07,d);w.box(0,.03,.06,.92,2.17,.05,k,1.4);W.box(.34,1.05,.1,.06,.06,.06,[.85,.66,.3])});",
    "const door=(m,k)=>at(m,()=>DOORG(G,{ww:.92,hh:2.17,k,fk:d}));")
rep("w.box(-1.1,0,2.57,1.15,2.3,.07,d);w.box(-1.1,.03,2.53,.92,2.17,.05,[.3,.17,.12],1.4);W.box(-.76,1.05,2.49,.06,.06,.06,[.85,.66,.3]);",
    "at(mul(T(-1.1,0,2.6),RY(PI)),()=>DOORG(G,{ww:.92,hh:2.17,k:[.3,.17,.12],fk:d,side:-1}));")
rep("w.box(0,0,3.17,1.25,2.35,.08,d);w.box(0,.05,3.12,1,2.2,.06,[.36,.2,.14],1.4);W.box(-.38,1.12,3.07,.06,.06,.06,[.7,.55,.28]);",
    "at(mul(T(0,0,3.2),RY(PI)),()=>DOORG(G,{ww:1,hh:2.2,k:[.36,.2,.14],fk:d,style:'plank'}));")
rep("w.box(0,0,3.37,1.25,2.4,.08,[.72,.68,.6]);w.box(0,.05,3.32,1,2.25,.06,[.6,.42,.28],1.4);W.box(-.38,1.12,3.27,.06,.06,.06,[.85,.66,.3]);",
    "at(mul(T(0,0,3.4),RY(PI)),()=>DOORG(G,{ww:1,hh:2.25,k:[.6,.42,.28],fk:[.72,.68,.6]}));")
rep("w.box(0,2.3,4.95,1.25,2.1,.08,d,1);w.box(0,2.34,4.9,1.05,2,.05,[.4,.22,.14],1.4);W.box(0,2.3,4.86,1.02,.035,.03,[3,1.7,.75]);W.box(-.38,3.3,4.85,.06,.06,.06,[.85,.66,.3]);",
    "at(mul(T(0,2.3,4.98),RY(PI)),()=>DOORG(G,{ww:1.05,hh:2.02,k:[.4,.22,.14],fk:d}));W.box(0,2.3,4.86,1.02,.035,.03,[3,1.7,.75]);")
open(p,'w').write(s);print('p193 ok',len(s))
