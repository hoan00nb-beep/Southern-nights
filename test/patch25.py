import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ---------- pieces of clothing
r("lan:mk(g=>{g.lathe([[.06,-.26]","""stet:mk(g=>{g.soft([[.133,0],[.128,.1],[.108,.165],[.06,.15],[.001,.145]],12,ONE,2);g.soft([[.13,.004],[.2,-.004],[.27,.022],[.305,.07],[.298,.074],[.262,.03],[.2,.006],[.13,.014]],16,ONE,2);g.lathe([[.137,.01],[.135,.042]],12,[.35,.28,.24])}),
bowl:mk(g=>{g.soft([[.134,0],[.136,.06],[.118,.12],[.07,.155],[.001,.165]],14,ONE,2);g.soft([[.13,.002],[.175,-.004],[.197,.016],[.192,.022],[.172,.004],[.13,.012]],14,ONE,2);g.lathe([[.14,.008],[.139,.036]],12,[.3,.25,.22])}),
cap:mk(g=>{g.soft([[.128,-.02],[.134,.03],[.146,.085],[.12,.112],[.001,.115]],12,ONE,4);at(mul(T(0,-.012,.085),RX(.16)),()=>g.soft([[.115,0],[.112,.012],[.001,.014]],10,[.3,.3,.34],1,-1.35,1.35))}),
bonn:mk(g=>{g.soft([[.001,.19],[.08,.178],[.142,.11],[.156,0],[.146,-.09],[.108,-.15]],14,ONE,3,.98,2*PI-.98);g.soft([[.172,.11],[.186,0],[.168,-.11]],14,[1.12,1.1,1.05],2,.72,1.12);g.soft([[.172,.11],[.186,0],[.168,-.11]],14,[1.12,1.1,1.05],2,2*PI-1.12,2*PI-.72);g.soft([[.001,.215],[.09,.2],[.165,.115]],12,[1.12,1.1,1.05],2,-.8,.8)}),
kerch:mk(g=>{g.soft([[.092,.535],[.104,.565],[.092,.605],[.078,.6]],12,ONE,2);g.quad([-.095,.578,.088],[.095,.578,.088],[.004,.4,.142],[-.004,.4,.142],ONE,1,1)}),
scarf:mk(g=>{g.soft([[.098,.52],[.13,.56],[.126,.62],[.092,.655]],12,ONE,3);g.box(.055,.18,.125,.085,.38,.03,ONE,3)}),
shawl:mk(g=>{g.soft([[.085,.6],[.165,.565],[.262,.49],[.305,.37],[.312,.2]],14,ONE,4)}),
hicol:mk(g=>g.soft([[.1,.5],[.118,.56],[.136,.655],[.128,.66],[.105,.565]],14,ONE,2,.62,2*PI-.62)),
stand:mk(g=>g.soft([[.088,.52],[.084,.61],[.076,.612]],12,ONE,2)),
lace:mk(g=>{g.soft([[.07,.605],[.115,.585],[.168,.535],[.16,.528]],14,ONE,3)}),
belt:mk(g=>g.soft([[.168,-.035],[.178,-.03],[.178,.025],[.168,.03]],14,ONE,2)),
dress:mk(g=>g.soft([[.15,.07],[.175,0],[.235,-.2],[.3,-.5],[.345,-.83]],14,ONE,4)),
bowt:mk(g=>{for(const q of[-1,1])g.quad([q*.008,.02,.004],[q*.062,.036,0],[q*.062,-.036,0],[q*.008,-.02,.004],ONE,1,1);g.box(0,-.014,.004,.022,.028,.014,[.8,.8,.8])}),
lan:mk(g=>{g.lathe([[.06,-.26]""")
# ---------- how each piece sits on a body
r("const bandM=mk(","""const GOLD=[.95,.74,.32],CC=(m,k,x,y,z,a,b,c,rz=0,rx=0,tx='cloth',em=0)=>draw(MS.cube,tx,mul(m,T(x,y,z),RZ(rz),RX(rx),Sc(a,b,c)),k,em);
const ACC={
kerch:(p,t,hd,k)=>draw(MS.kerch,'cloth',t,k),scarf:(p,t,hd,k)=>draw(MS.scarf,'cloth',t,k),shawl:(p,t,hd,k)=>draw(MS.shawl,'cloth',mul(t,Sc(p.w,1,.74)),k),hicol:(p,t,hd,k)=>draw(MS.hicol,'cloth',t,k),
stand:(p,t,hd,k)=>{draw(MS.stand,'cloth',t,k);for(let i=0;i<6;i++)draw(MS.ball,'white',mul(t,T(0,.5-i*.082,.119),Sc(.0115)),[.12,.1,.09])},
lace:(p,t,hd,k)=>draw(MS.lace,'cloth',mul(t,Sc(1,1,.86)),k),brooch:(p,t,hd,k)=>{draw(MS.ball,'white',mul(t,T(0,.525,.148),Sc(.026,.032,.012)),GOLD,.15);draw(MS.ball,'white',mul(t,T(0,.525,.157),Sc(.017,.022,.009)),k,.25)},
susp:(p,t,hd,k)=>{for(const q of[-1,1]){CC(t,k,q*.088,0,.119,.032,.53,.012,q*-.05);CC(t,k,q*.088,0,-.125,.032,.53,.012,q*-.05)}},
bib:(p,t,hd,k)=>{CC(t,k,0,.0,.118,.24,.34,.02);for(const q of[-1,1]){CC(t,k,q*.1,.32,.112,.036,.23,.018,q*-.05);CC(t,k,q*.08,0,-.128,.036,.55,.014,q*-.06);draw(MS.ball,'white',mul(t,T(q*.095,.31,.134),Sc(.012)),GOLD)}CC(t,k.map(v=>v*.7),0,.17,.131,.1,.085,.006)},
chain:(p,t,hd,k)=>{for(let i=0;i<9;i++){const u=i/8;draw(MS.ball,'white',mul(t,T(lerp(.0,.125,u),.175-.05*sin(u*PI),.128),Sc(.0085)),GOLD,.3)}draw(MS.ball,'white',mul(t,T(.125,.165,.128),Sc(.021,.021,.008)),GOLD,.3)},
bowt:(p,t,hd,k)=>draw(MS.bowt,'cloth',mul(t,T(0,.545,.122),Sc(1.25)),k),
belt:(p,t,hd,k)=>{draw(MS.belt,'cloth',mul(t,Sc(p.w*1.05,1,.78)),k);CC(t,GOLD,0,-.024,.136,.056,.046,.012,0,0,'white',.15)},
holst:(p,t,hd,k)=>{const m=mul(t,T(-.19*p.w,-.02,.02),RZ(-.08));CC(m,k,0,-.23,0,.05,.22,.09);CC(m,[.4,.25,.13],0,-.035,-.02,.035,.1,.042,0,.5,'white');for(let i=0;i<7;i++)CC(t,GOLD,.05+i*.017,-.012,.137-i*.006,.007,.026,.007,0,0,'white')},
keys:(p,t,hd,k)=>{const m=mul(t,T(.17*p.w,-.03,.09),RZ(calm?0:sin(tm*1.7)*.05));draw(MS.ring,'white',mul(m,T(0,-.045,0),RX(PI/2),Sc(1.7)),k);for(const[q,l]of[[-.4,.1],[0,.12],[.45,.09]]){const n=mul(m,T(0,-.085,0),RZ(q));CC(n,k,0,-l,0,.012,l,.008,0,0,'white',.1);CC(n,k,.012,-l,0,.026,.022,.008,0,0,'white',.1)}},
steth:(p,t,hd,k)=>{for(const q of[-1,1])draw(MS.tube,'white',mul(t,T(q*.075,.585,.09),RZ(q*-.17),RX(-.16),Sc(.02,.27,.02)),k);draw(MS.tube,'white',mul(t,T(-.018,.33,.138),RZ(.1),Sc(.019,.12,.019)),k);draw(MS.ball,'white',mul(t,T(-.03,.2,.142),Sc(.036,.036,.014)),[.85,.85,.82],.15);draw(MS.stand,'white',mul(t,T(0,.0,-.012),Sc(1.12,1,1.12)),k)},
pearls:(p,t,hd,k)=>{for(let i=0;i<13;i++){const a=(i/12-.5)*2.5;draw(MS.ball,'white',mul(t,T(sin(a)*.112,.56-.115*cos(a*.72)**3,.075+cos(a)*.056),Sc(.0125)),k,.35)}},
choke:(p,t,hd,k)=>draw(MS.band,'cloth',mul(t,T(0,.08,-.004),Sc(.8,.6,.8)),k),
feath:(p,t,hd,k)=>{for(let i=0;i<5;i++)draw(MS.limb,'cloth',mul(hd,T(.07+i*.012,.17+i*.055,-.07-i*.022),RZ(-.35-i*.12),RX(-.2),T(0,.09,0),Sc(.05-i*.005,.11,.008)),k)},
pencil:(p,t,hd,k)=>CC(hd,k,.0,.15,-.07,.16,.012,.012,.35,.2,'white'),
towel:(p,t,hd,k)=>{CC(t,k,.15,.2,.112,.115,.33,.022,0,-.06,'cloth');CC(t,k,.15,.22,-.13,.115,.3,.02);CC(t,k,.15,.5,-.01,.115,.03,.25);for(const y of[.225,.255])CC(t,[.62,.13,.1],.15,y,.126,.117,.012,.004)},
comb:(p,t,hd,k)=>{CC(t,k,-.09,.3,.122,.052,.035,.01,0,0,'white');for(let i=0;i<5;i++)CC(t,k,-.11+i*.01,.335,.122,.005,.025,.008,0,0,'white');CC(t,[.62,.62,.58],-.09,.24,.119,.085,.07,.008)}};
const bandM=mk(""")
# ---------- hook them in
r("if(p.hat)draw(MS[p.hat],","if(p.acc)for(const[n,k]of p.acc)ACC[n](p,t,hd,k);if(p.dress){const L=mul(r,T(0,hip,0));if(sit){draw(MS.skirt,'cloth',mul(L,RX(-1.38),Sc(1.05*w,.68,.62)),p.dress);draw(MS.skirt,'cloth',mul(L,T(0,-.02,.4),Sc(1.1*w,.72,.6)),p.dress)}else draw(MS.dress,'cloth',mul(L,RX(-.05*J.w*sin(p.ph)),Sc(w,1,.82)),p.dress)}\nif(p.hat)draw(MS[p.hat],")
r("draw(MS.tube,'cloth',mul(B,Sc(.112,.31,.12)),p.coat);draw(MS.tube,'cloth',mul(E,Sc(.09,.28,.095)),p.coat);","draw(MS.tube,'cloth',mul(B,Sc(.112,.31,.12)),p.slv||p.coat);draw(MS.tube,'cloth',mul(E,Sc(.09,.28,.095)),p.glove||p.slv||p.coat);if(p.garter||(p.mourn&&s>0))draw(MS.tube,'cloth',mul(B,T(0,-.13,0),Sc(.124,.05,.132)),p.garter||p.mourn);if(p.cuff)draw(MS.tube,'cloth',mul(E,T(0,-.225,0),Sc(.1,.06,.105)),p.cuff);")
r("draw(MS.tube,'white',mul(H,Sc(.042,.085,.07)),sk);if(p.straw)","draw(MS.tube,'white',mul(H,Sc(.042,.085,.07)),p.glove||sk);if(p.straw)")
# ---------- who wears what
def ad(a,b): r(a,b)
ad("coat:[.42,.09,.1],pants:[.3,.06,.08],shirt:[.75,.6,.45],bun:[.28,.1,.06],w:.88,stare:1","coat:[.46,.07,.09],pants:[.3,.06,.08],shirt:[.3,.04,.06],dress:[.4,.06,.08],bun:[.28,.1,.06],w:.88,stare:1,glove:[.09,.07,.08],acc:[['choke',[.09,.07,.08]],['pearls',[.95,.92,.84]],['feath',[.1,.08,.1]]]")
ad("coat:[.24,.26,.2],hat:'hat',hatc:[.35,.3,.22],stare:1","coat:[.3,.36,.2],slv:[.84,.8,.7],pants:[.26,.22,.18],shirt:[.84,.8,.7],hat:'bowl',hatc:[.24,.2,.17],garter:[.6,.12,.1],acc:[['bowt',[.62,.12,.1]],['chain',GOLD]],stare:1")
ad("coat:[.22,.17,.13],hat:'hat',hatc:[.16,.12,.1],lean:.18","coat:[.25,.2,.15],hat:'slouch',hatc:[.2,.15,.11],acc:[['hicol',[.25,.2,.15]],['scarf',[.34,.36,.3]],['keys',[.75,.62,.36]]],lean:.18")
ad("coat:[.36,.28,.18],hat:'hat',hatc:[.42,.32,.2],wal:20","coat:[.62,.55,.42],pants:[.2,.25,.36],hat:'stet',hatc:[.56,.43,.26],mourn:[.06,.05,.05],acc:[['susp',[.3,.18,.1]],['kerch',[.18,.3,.5]]],wal:20")
ad("coat:[.16,.14,.2],bun:[.45,.43,.42],w:.88","coat:[.15,.13,.18],pants:[.14,.12,.17],dress:[.14,.12,.17],bun:null,hat:'bonn',hatc:[.24,.22,.3],acc:[['shawl',[.4,.38,.42]],['lace',[.86,.84,.78]],['brooch',[.5,.08,.09]]],w:.88")
ad("coat:[.24,.2,.2],hat:'hat',hatc:[.12,.1,.1],w:1.15","coat:[.5,.16,.13],pants:[.2,.27,.38],hat:'cap',hatc:[.42,.46,.56],acc:[['bib',[.2,.27,.38]],['kerch',[.8,.74,.6]]],w:1.15")
ad("coat:[.2,.22,.27],hat:'hat',hatc:[.24,.2,.17],star:1","coat:[.24,.19,.15],slv:[.42,.47,.55],shirt:[.42,.47,.55],pants:[.18,.16,.15],hat:'stet',hatc:[.17,.14,.12],acc:[['belt',[.3,.17,.09]],['holst',[.26,.15,.08]],['kerch',[.45,.1,.09]]],star:1")
ad("name:'Nobody',f:FC.nob,coat:[.4,.38,.34],","name:'Nobody',f:FC.nob,coat:[.47,.45,.41],pants:[.4,.38,.35],shirt:[.47,.45,.41],acc:[['stand',[.55,.53,.48]]],")
ad("coat:[.2,.24,.25],pants:[.14,.16,.17],shirt:[.72,.7,.62],bun:[.36,.32,.28]","coat:[.2,.28,.27],pants:[.14,.16,.17],shirt:[.2,.28,.27],dress:[.15,.21,.2],cuff:[.88,.86,.78],acc:[['lace',[.88,.86,.78]],['keys',GOLD],['pencil',[.9,.65,.2]]],bun:[.36,.32,.28]")
ad("pants:[.22,.2,.2],shirt:[.6,.6,.56],stare:1,wrap:1","pants:[.22,.2,.2],shirt:[.72,.72,.68],acc:[['bowt',[.12,.11,.13]],['towel',[.95,.94,.88]],['comb',[.08,.06,.06]]],stare:1,wrap:1")
ad("coat:[.55,.55,.5],shirt:[.42,.34,.26],ribbon:1","coat:[.55,.55,.5],acc:[['steth',[.12,.11,.12]]],shirt:[.42,.34,.26],ribbon:1")
ad("coat:[.17,.13,.12],shirt:[.3,.2,.16],ribbon:0","coat:[.17,.13,.12],acc:[['hicol',[.2,.15,.14]]],shirt:[.3,.2,.16],ribbon:0")
open(p,'w').write(s)
t=open('/home/claude/test/t27.py').read()
t=t.replace("'blink'])","'blink','acc','dress','slv','glove','garter','mourn','cuff','gring','pants'])")
t=t.replace("window.SHOWF=(p,o={})","window.SHOWF=(p,o={},full=1)").replace("yaw:PI,pitch:0,roll:0,fov:32,sx:0,sy:0})","yaw:PI,pitch:0,roll:0,fov:32,sx:0,sy:0});if(full){Object.assign(cam,{y:1.05,z:h[2]+2.6,fov:44});rec.pants=k.pants}")
open('/home/claude/test/t29.py','w').write(t.replace('t27r','t29r').replace("shot('z%02d'","shot('w%02d'"))
