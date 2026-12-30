# HELD (big thing, not live): ROOMS FROM THE SKETCHES, 4 of 7: the undertaker's shop (rooms/undertaker.png), the shop only.
# The room is a wedge now: as narrow as before at the street, wide at the back. Everything that was in it stays where it was.
# New: four finished coffins standing upright along the west wall like a row of doors, one lid not all the way shut; a way round the east end of the counter to the hatch;
# a back door on the graveyard side with a rut worn in the floor from the trestles to it; a stove with a saucer of milk by it.
# NOT built: the rings under the shop. That changes the cellar game, so it waits for him. New notes are MY stand-ins.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
import re
i=s.index('SC.und=scene(');n=re.search(r"SC\.\w+=scene\(",s[i+20:]);j=i+20+n.start();t=s[i:j]
def trep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
trep("w.quad([-3.4,0,3.2],[3.4,0,3.2],[3.4,0,-3.2],[-3.4,0,-3.2],[.34,.25,.2],6,6);","w.quad([-3.4,0,3.2],[3.4,0,3.2],[3.4,0,1],[-3.4,0,1],[.34,.25,.2],6,2);w.quad([-3.4,0,1],[3.4,0,1],[5.2,0,-3.2],[-5.2,0,-3.2],[.34,.25,.2],8,4);")
trep("w.quad([-3.4,2.7,-3.2],[3.4,2.7,-3.2],[3.4,2.7,3.2],[-3.4,2.7,3.2],[.2,.15,.13],6,6);","w.quad([-3.4,2.7,1],[3.4,2.7,1],[3.4,2.7,3.2],[-3.4,2.7,3.2],[.2,.15,.13],6,2);w.quad([-5.2,2.7,-3.2],[5.2,2.7,-3.2],[3.4,2.7,1],[-3.4,2.7,1],[.2,.15,.13],8,4);")
trep("roomWalls(G,[[-3.4,-3.2,3.4,-3.2],[3.4,-3.2,3.4,3.2],[3.4,3.2,-3.4,3.2],[-3.4,3.2,-3.4,-3.2]],2.7,[.36,.34,.4]);","roomWalls(G,[[-5.2,-3.2,5.2,-3.2],[5.2,-3.2,3.4,1],[3.4,1,3.4,3.2],[3.4,3.2,-3.4,3.2],[-3.4,3.2,-3.4,1],[-3.4,1,-5.2,-3.2]],2.7,[.36,.34,.4]);")
NEW=r"""
/* ---- from the sketch: the room is a wedge. Finished ones stand along the west wall like a row of doors. One lid is not all the way shut ---- */
{const a=1.97,pine2=[.5,.36,.24];for(let q=0;q<4;q++){const u=.16+q*.215,x=-3.4-1.8*u+.3,z=1-4.2*u-.13;at(mul(T(x,0,z),RY(a)),()=>{w.box(0,0,-.16,.66,1.95,.3,pine2.map(v=>v*(.9+.05*q)),1);if(q===2){W.box(0,.04,.0,.6,1.86,.02,[.02,.015,.02]);at(mul(T(-.33,0,.0),RY(-.32)),()=>w.box(.33,0,.02,.66,1.95,.04,pine2,1))}else w.box(0,0,.01,.66,1.95,.04,pine2.map(v=>v*1.08),1);W.box(0,1.45,.04,.2,.03,.01,[.2,.16,.12])});col(x-.38,x+.38,z-.38,z+.38)}}
/* a back door on the graveyard side, and the rut he has worn from the trestles to it */
at(T(.25,0,-3.16),()=>DOORG(G,{ww:.92,hh:2.1,k:[.26,.2,.17],fk:[.2,.15,.13],style:'plank'}));for(const y of[.7,1.5])w.box(.25,y,-3.1,1.2,.12,.05,[.22,.17,.14]);
for(let q=0;q<7;q++){const u=q/6,x=-1.1+1.3*u,z=-.9-2*u;at(mul(T(x,.004,z),RY(.55)),()=>W.box(0,0,0,.5,.006,.42,[.14,.1,.085]))}
/* the stove, and a saucer of milk by it. The cat will come this far and never down the ladder */
at(T(4.35,0,-2.45),()=>{W.lathe([[.26,0],[.3,.08],[.33,.3],[.3,.72],[.2,.86],[.085,.9],[.085,2.7]],10,[.1,.09,.09]);W.box(0,.3,.31,.2,.16,.03,[2.4,1.05,.3]);for(const[x,z]of[[-.2,-.2],[.2,-.2],[-.2,.2],[.2,.2]])W.box(x,0,z,.05,.08,.05,[.08,.07,.07])});col(3.98,4.72,-2.82,-2.08);
at(T(3.85,0,-1.75),()=>{W.lathe([[.001,0],[.1,.005],[.115,.022],[.1,.02],[.001,.016]],10,[.75,.73,.68]);W.lathe([[.001,.018],[.085,.018],[.001,.019]],10,[1.5,1.48,1.4])});
"""
E1=''.join("col(%.2f,%.2f,%.2f,%.2f);"%(3.4+1.8*(k+1)/6,7,1-4.2*(k+1)/6,1-4.2*k/6) for k in range(6))
W1=''.join("col(%.2f,%.2f,%.2f,%.2f);"%(-7,-3.4-1.8*(k+1)/6,1-4.2*(k+1)/6,1-4.2*k/6) for k in range(6))
trep("col(-5,-3.4,-5,5);col(3.4,5,-5,5);col(-5,5,-5,-3.2);col(-5,5,3.2,5)",NEW+"col(-5,-3.4,1,5);col(3.4,5,1,5);"+E1+W1+"col(-8,8,-5,-3.2);col(-8,8,3.2,5)")
s=s[:i]+t+s[j:]
k=s.index("und:[",s.index("const USE={"));s=s[:k]+"und:[{x:.25,z:-2.6,r:1.1,l:()=>'Try the back door',f:()=>note('Nailed shut. The graveyard\\'s on the other side.')},"+s[k+5:]
open(p,'w').write(s);print('p202 ok',len(s))
