# HELD (big thing, not live): ROOMS FROM THE SKETCHES, 3 of 7: Doctor Abrams' office (rooms/doctor.png: "A clean room in front, and a room he does not show anybody").
# Every anchor the scenes use stays (door, table, desk, shelves, pegs, where he stands). New in the surgery: a drain in the floor by the table, a folding screen with a pair of
# shoes behind it, the washstand mirror turned to face the wall, one gap on the shelf with a clean ring where a jar goes, and a door in the east wall.
# The door is locked while he is alive. Once Mr. Sly is dead it stands open, and behind it is the back room: where he changes. Not clean. A cabinet that does not sit flat on the wall.
# All new notes are MY stand-ins.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
import re
i=s.index('SC.doc=scene(');n=re.search(r"SC\.\w+=scene\(",s[i+20:]);j=i+20+n.start();t=s[i:j]
def trep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
trep("roomWalls(G,[[-4,-3.4,4,-3.4],[4,-3.4,4,3.4],[4,3.4,-4,3.4],[-4,3.4,-4,-3.4]],2.9,","roomWalls(G,[[-4,-3.4,4,-3.4],[4,-3.4,4,.4],[4,.4,4,1.4,2.25],[4,1.4,4,3.4],[4,3.4,-4,3.4],[-4,3.4,-4,-3.4]],2.9,")
trep("for(let i=0;i<9;i++)at(T(-1.05+i*.29,y+.05,-3.27),()=>{","for(let i=0;i<9;i++)if(i===6&&y===1.72)at(T(-1.05+i*.29,y+.051,-3.27),()=>W.lathe([[.066,0],[.066,.003],[.05,.003],[.05,0]],10,[1.25,1.2,1.1]));else at(T(-1.05+i*.29,y+.05,-3.27),()=>{")
BACK=r"""
/* ---- from the sketch: the drain, the screen, the mirror that faces the wall ---- */
W.box(-1.95,.004,-1.6,.34,.012,.34,[.07,.06,.06]);for(let i=0;i<4;i++)W.box(-2.08+i*.085,.012,-1.6,.03,.008,.3,[.3,.28,.26]);G('white').quad([-2.25,.006,-1.2],[-1.6,.006,-1.2],[-1.6,.006,-2.0],[-2.25,.006,-2.0],[.42,.3,.22]);
{const k=[.86,.84,.76],fr=[.42,.3,.2],P=[[-3.9,.7],[-3.25,1.05],[-3.85,1.5],[-3.2,1.9],[-3.8,2.3]];for(let q=0;q<4;q++){const[a,b]=P[q],[c,e]=P[q+1];C.quad([a,.14,b],[c,.14,e],[c,1.72,e],[a,1.72,b],k,1,2);C.quad([c,.14,e],[a,.14,b],[a,1.72,b],[c,1.72,e],k.map(v=>v*.8),1,2);w.box(a,0,b,.04,1.78,.04,fr)}w.box(P[4][0],0,P[4][1],.04,1.78,.04,fr);col(-4,-3.1,.6,2.4);
for(const z of[1.28,1.52])at(mul(T(-3.72,0,z),RY(1.2)),()=>{W.box(0,0,0,.1,.07,.27,[.07,.05,.05]);W.box(0,.07,-.06,.09,.07,.13,[.07,.05,.05])})}
w.box(-1.45,1.25,-3.37,.5,.7,.04,[.36,.25,.17]);w.box(-1.45,1.57,-3.34,.5,.05,.03,[.3,.2,.14]);w.box(-1.45,1.25,-3.34,.05,.7,.03,[.3,.2,.14]);W.box(-1.45,1.97,-3.36,.02,.06,.02,[.2,.2,.2]);
/* ---- the door in the east wall, and the room he does not show anybody ---- */
for(const z of[.36,1.44])w.box(4.07,0,z,.2,2.25,.08,d,1);w.box(4.07,2.21,.9,.2,.1,1.16,d,1);
{const bw=(x0,z0,x1,z1,y0=0,y1=2.7)=>G('paper').quad([x0,y0,z0],[x1,y0,z1],[x1,y1,z1],[x0,y1,z0],[.62,.6,.5],hypot(x1-x0,z1-z0)*.7,(y1-y0)*.7);
bw(4.14,-2.6,9.2,-2.6);bw(9.2,-2.6,9.2,2.6);bw(9.2,2.6,4.14,2.6);bw(4.14,2.6,4.14,1.4);bw(4.14,.4,4.14,-2.6);bw(4.14,1.4,4.14,.4,2.25,2.7);
w.quad([4,0,2.6],[9.2,0,2.6],[9.2,0,-2.6],[4,0,-2.6],[.4,.3,.22],3.2,3.4);w.quad([4,2.7,-2.6],[9.2,2.7,-2.6],[9.2,2.7,2.6],[4,2.7,2.6],[.36,.33,.3],3.2,3.4);
/* the back window, from the inside. Somebody stood out there and watched */
w.box(6.9,1.05,-2.57,1.5,1.3,.06,[.3,.2,.14]);W.box(6.9,1.12,-2.54,1.3,1.16,.03,[.05,.04,.06]);w.box(6.9,1.12,-2.52,.05,1.16,.03,[.3,.2,.14]);w.box(6.9,1.68,-2.52,1.3,.05,.03,[.3,.2,.14]);
/* his other desk. Nothing on it is put away */
w.box(6.6,.72,-.2,1.5,.07,.8,[.34,.24,.16],1);for(const q of[-1,1])w.box(6.6+q*.6,0,-.2,.1,.72,.7,[.34,.24,.16],1);col(5.8,7.4,-.65,.25);
for(let i=0;i<7;i++)at(mul(T(6.05+i*.17+(i%2)*.03,.79,-.3+((i*37)%7)*.05),RZ(i%3===0?PI/2:0),RY(i*1.3)),()=>W.lathe([[.045,0],[.045,.15],[.02,.19],[.02,.24],[.001,.24]],7,i%3===0?[.3,.5,.36]:[.75,.78,.7]));
W.box(6.9,.795,-.05,.5,.006,.3,[.2,.3,.22]);at(mul(T(5.3,0,-.9),RY(.5),RZ(1.45)),()=>md(G,'chair',0,0,0,0,{k:[.5,.4,.34],kt:{canv:[.4,.33,.28]}}));
/* what he was wearing when it started: the seams gave */
C.box(5.2,.01,1.6,.7,.03,.5,[.9,.88,.82],1);C.box(5.5,.03,1.75,.3,.03,.6,[.86,.84,.78],1);C.box(7.6,.01,1.3,.5,.03,.45,[.2,.06,.115],1);for(const[x,z]of[[6.1,1.2],[6.5,1.9],[7.1,2.1],[5.8,2.2]])W.box(x,.006,z,.03,.01,.03,[.1,.08,.08]);
/* long marks in the floor, from the cabinet to the middle of the room */
for(let i=0;i<4;i++)at(mul(T(8.3,.004,.9+i*.09),RY(.5-.04*i)),()=>W.box(-.7,0,0,1.5,.006,.014,[.16,.1,.08]));
/* the medicine cabinet. It does not sit flat against the wall */
at(mul(T(9.0,0,1.3),RY(-.07)),()=>{w.box(0,0,0,.42,2.05,1.1,[.3,.22,.16],1);for(const y of[.5,1,1.5])W.box(-.2,y,0,.03,.03,1.02,[.2,.15,.12]);W.box(-.215,1.05,.03,.012,.14,.03,[.6,.5,.25])});col(8.75,9.2,.7,1.9);
/* a hand went into the plaster here, more than once */
for(const[z,y]of[[-1.6,1.5],[-1.1,1.35],[-1.35,1.75]])W.box(9.185,y,z,.01,.26,.2,[.2,.17,.14]);
for(let i=0;i<5;i++)W.box(4.6+i*.22,0,-2.4,.09,.26,.09,[.3,.42,.34])}
/* the door itself is drawn by the room, shut or standing open; this is what stops you */
col(4,5,-5,.4);col(4,5,1.4,5);col(4,10.2,-3.6,-2.6);col(4,10.2,2.6,3.6);col(9.2,10.2,-3.6,3.6);SC_DOCDR=[4,4.4,.4,1.4];col(...SC_DOCDR);
"""
trep("col(4,5,-5,5);col(-5,5,-5,-3.4);col(-5,5,3.4,5)});",BACK+"col(-5,5,-5,-3.4);col(-5,5,3.4,5)});SC.doc.col.forEach(c=>{if(c[0]===4&&c[1]===4.4&&c[2]===.4)SC_DOCDR=c});")
s=s[:i]+"let SC_DOCDR=null;const docBack=()=>S.ev>=7;\n"+t+s[j:]
# the leaf: shut while he is alive, standing open into the back room once Mr. Sly is dead
rep("if(scn==='doc'){person(kell);","if(scn==='doc'){{const o=docBack();SC_DOCDR[0]=o?99:4;SC_DOCDR[1]=o?99:4.4;draw(MS.cube,'wood',mul(T(4.1,0,o?1.42:.9),RY(o?-1.35:0),T(0,0,o?-.5:0),Sc(.05,2.2,1)),[.6,.42,.28])}person(kell);")
rep("doc:[{x:0,z:3.3,r:1.6,l:()=>'Leave',","doc:[{x:3.55,z:.9,r:1.1,l:()=>'Try the door',on:()=>!docBack()&&pl.x<4,f:()=>note('Locked. This is the only door in here he keeps shut.')},{x:8.5,z:1.3,r:1.3,l:()=>'Look at the cabinet',on:()=>docBack()&&pl.x>4.3,f:()=>note('It doesn\\'t sit flat on the wall. There\\'s a draft coming from behind it.')},{x:-3.3,z:1.5,r:1.2,l:()=>'Look behind the screen',f:()=>note('A pair of shoes. Nobody in them.')},{x:0,z:3.3,r:1.6,l:()=>'Leave',")
open(p,'w').write(s);print('p201 ok',len(s))
