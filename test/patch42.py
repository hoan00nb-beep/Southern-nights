p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def cutr(a,b,new):
    global s
    assert s.count(a)==1,a; i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# the button: his coat caught on your door while he was clawing at it. All thirteen pennies stay put
cutr("/* morning. There were thirteen */","/* she knows every rule",r"""/* morning. All thirteen are still there. He tore up the door, and his coat caught on it */
async function button(){cut(1);const c={x:-.12,y:1.4,z:-2};await camTo(.9,{...c,yaw:-PI/2,pitch:-1.0,fov:56,sy:-.16});await wait(.4);await say('','Still thirteen.');const d={x:.2,y:1.55,z:-2};await camTo(1.1,{...d,...aim(d,[-1.15,1.5,-2]),fov:60});await wait(.9);const e={x:-.62,y:1.42,z:-1.96};await camTo(.9,{...e,...aim(e,BT),fov:36});await say('','There\'s a button caught in the wood. The thread\'s still on it.');A.n(.05,.35,2600,900);S.btn=1;save();await wait(.3);await say('','You keep it. You take the pennies too.');for(let i=0;i<5;i++)A.t(2900+R(-200,200),.08,.1,'triangle',2500,i*.09);await back(.5);cut(0)}
const BT=[-1.13,1.27,-1.93];
""")
cutr("/* she knows every rule","/* ============ the graveyard",r"""/* she won't say it. She just stops talking */
async function deskTalk(){const q=t=>say(rec.name,t);if(!S.slept)return q('First door on the left. It\'s paid for.');if(!S.btn)return q('Oh. You\'re up.');
if(!S.rul){await say('','You put the button on the desk.');await q('That\'s off Oscar\'s coat.');await say('','',['It was stuck in my door']);S.quiet=1;await tween(1.3,t=>{rec.hp=.22*t});await wait(.8);await tween(.5,t=>{rec.hp=.22*(1-t)});rec.hp=0;await q('Keep your voice down.');S.quiet=0;S.rul=1;save();return}
return q(!S.ros?'I lock the front at dark.':!S.od?'Quiet last night.':S.doc?'Sleep well?':'You look awful. There\'s a light on at the doctor\'s.')}
""")
r("S.slept&&i===12?draw(MS.ball,'white',mul(T(x,.014,z),Sc(.026,.007,.026)),[.97,.95,.88],.25):draw(penny","draw(penny")
r("if(scn==='hall'&&S.slept)for(let i=0;i<4;i++)","if(scn==='hall'&&S.slept&&!S.btn){draw(MS.ball,'white',mul(T(...BT),Sc(.009,.026,.026)),[.97,.95,.88],.3);draw(MS.cube,'white',mul(T(BT[0],BT[1]-.05,BT[2]+.012),RX(.3),Sc(.006,.07,.005)),[.8,.78,.7],.1)}\nif(scn==='hall'&&S.slept)for(let i=0;i<4;i++)")
r("i===12?draw(MS.ball,'white',mul(T(x,.05,z),Sc(.03,.009,.03)),[.97,.95,.88],.3):draw(penny","draw(penny")
r("Twelve pennies and a button. That\\'s thirteen.","Thirteen pennies.")
r("on:()=>S.slept&&!S.btn,f:button","on:()=>S.slept&&!S.btn,f:button")
r("l:()=>'Lay them out and wait'","l:()=>'Lay out the pennies and wait'")
# goals
r("Something was counting outside your door. Look at the pennies.\\'':" if False else "'Something was counting outside your door. Look at the pennies.':","'Something was at your door last night. Look out in the hall.':")
r("cap('Something was counting outside your door. Look at the pennies.',0,5)","cap('Something was at your door last night. Look out in the hall.',0,5)")
r("'Show that button to the woman at the hotel desk.'","'Ask at the hotel desk about that button.'")
r("'It\\'s off a barber\\'s coat. Go see Oscar.'","'Go see Oscar about his button.'")
r("'He goes to his dog\\'s grave at night. Wait for him there.'","'He went to sit with his dog. Beat him to the graveyard, and bring the pennies.'")
r("'Look at the pennies by your door.'","'Look at your door.'")
r("'Something left a button outside your door.'","'Something was at your door last night.'")
r("with thirteen things and a razor","with the pennies and a razor")
# oscar
r("'I\\'m going to go lie down.'","'I\\'m going to go sit with my dog a while.'")
r("await say(osc.name,'It\\'s a hundred and one, old man. I can feel it looking for somebody else.');","await say(osc.name,'Maw-maw said all it takes is one drop of blood. I held that razor all morning, old man. I couldn\\'t do it.');await say(osc.name,'And I can\\'t ask nobody to. If anybody says it was me before a year and a day, it gets in them too.');")
r("Then something bit me, out by the tracks. A hundred and one nights ago.","Then something bit me, out by the tracks. A hundred and one nights. I kept count on the wall.")
r("Listen to me. You can\\'t tell nobody it was me. Not for a year and a day. You say it before then, and it comes looking for whoever said it.","You heard what I told Beau. A year and a day. Please.")
# tally marks on the shop wall, rows of twelve
r("SC.bsh=scene((G,sign,col)=>{const w=G('wood'),W=G('white'),t=","SC.bsh=scene((G,sign,col)=>{const w=G('wood'),W=G('white');for(let i=0;i<100;i++){const a=i%12,b=floor(i/12);at(mul(T(-3.985,1.5-b*.1,3.3-a*.052),RX(((i*7)%5-2)*.05)),()=>W.box(0,-.035,0,.012,.07,.011,[.08,.05,.05]))}const t=")
r("l:()=>'Look at the bench',f:","l:()=>'Look at the bench',f:",1)
r("bsh:[{x:.2,z:3.9,","bsh:[{x:-3.9,z:3.0,y:1.2,r:1.7,l:()=>'Look at the marks',f:()=>note(S.pen?'Rows of twelve. Every time he gets to twelve, he starts over.':'Somebody\\'s keeping count of something. Rows of twelve.')},{x:.2,z:3.9,")
open(p,'w').write(s)
