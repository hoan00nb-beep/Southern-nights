import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
s=s.replace("vq:0,lost:0,","vq:0,bs:0,");r("vq:S.vq,lost:S.lost,","vq:S.vq,bs:S.bs,")
r("const KEYP=50,AGAIN=20;","const KEYP=50;")
r("yard:['Taken','He heard you move.']}","yard:['Taken','He heard you move.'],law:['Shot dead','There\\'s a new sheriff in town.']},HID=['law']/* a secret one. It isn't in the count until you find it */")
r("const NF=Object.keys(FATES).length;","const NF=Object.keys(FATES).length-HID.length;")
r("`${Object.keys(found).filter(k=>FATES[k]).length} of ${NF} ways this can go, found so far`","`${Object.keys(found).filter(k=>FATES[k]&&!HID.includes(k)).length} of ${NF} ways this can go, found so far${HID.some(k=>found[k])?', and one that\\'s a secret':''}`")
r("e?'Play the last night again':","e?'Play the last night again':f==='law'?'Sit back down with him':")
r("el('#over',1);if(e)A.bell()}","$('#again').onclick=f==='law'?()=>{$('#again').onclick=again0;if(A.c)A.wg.gain.value=.025;resume();$('#fade').style.opacity=1;go('cel',0,-8.6,PI)}:again0;el('#over',1);if(e)A.bell()}")
# ---- he only talks to the badge
r("tween(.4,t=>p.hp=lerp(h0,.02,t));let first=1;S.aq=S.aq||{};","tween(.4,t=>p.hp=lerp(h0,.02,t));let first=1;S.aq=S.aq||{};const done=async c=>{p.stare=0;p.look=lk||[0,.8,-10];p.hp=.3;p.smile=0;save();await back(.4);cut(0);if(c)cap(c,0,5)};\nif(!S.badge){if(await q(pick(['Back so soon?','Go on, now.','You lost?']),['Can I ask you something?','Never mind'])===0){await q('You can ask. I don\\'t know you, and I don\\'t owe you.');return done('He\\'s not going to talk to just anybody.')}return done()}\nif(!S.bs){if(await q('Back so soon?',['Show him the badge','Never mind'])!==0)return done();S.show='badge';A.bell();await wait(1.7);S.show=0;S.quiet=1;await wait(.9);await q('He ran me out of town with that.');S.quiet=0;S.bs=1;save();await q('All right, Sheriff. Ask your questions.');first=0}\n")
r("p.stare=0;p.look=lk||[0,.8,-10];p.hp=.3;p.smile=0;save();await back(.4);cut(0)}\n/* what would a man like that want? */","return done()}\n/* what would a man like that want? */")
i=s.index("async function slyStake(p,q){");j=s.index("/* same game Tully plays",i)
s=s[:i]+r"""async function slyStake(p,q){if(await q('What\'ve you got that I\'d want?',['This badge','Nothing'])!==0){await q('Then don\'t waste my evening.');return 0}
await q('Now you\'re talking. That badge, against this bottle.');save();
let win=0;await lesson(p,0,-8.95,async st=>{win=await slyGame(p,st)});cut(1);p.stare=1;p.look=null;await camTo(.5,{...aim(cam,headPos(p)),fov:44,sy:-.14});if(!win){newLaw(p,q);return 1}
S.pot=1;save();await wait(.7);await q('Huh.');await q('I let you have that one.');S.show='bot';A.s('glass',.5,1.2);await q('You be careful with it. This one\'s permanent.');S.show=0;
p.stare=0;p.look=[0,.8,-10];p.hp=.3;await back(.5);cut(0);cap('Who would want this?',0,6);return 1}
/* you lost him the badge. He's wanted one of those for a long time */
const SHG=mk(g=>{for(const x of[-.021,.021]){g.box(x,-.05,.34,.036,.036,.78,[.3,.3,.32]);g.box(x,-.043,.731,.024,.024,.006,[.01,.01,.01])}g.box(0,-.07,.3,.075,.035,.3,[.4,.24,.13]);g.box(0,-.06,-.07,.07,.065,.14,[.34,.34,.36]);at(mul(T(0,-.05,-.13),RX(.28)),()=>g.box(0,-.05,-.13,.05,.1,.3,[.42,.25,.13]))});
async function newLaw(p,q){const me=run;S.quiet=1;A.drone(0,.2);p.hp=.02;p.lean=.2;await wait(.9);
/* he pins it on */
const b=()=>xf(bodyM(p).t,[-.02,.36,.2]),a0=[.35,.9,.1];await camTo(.7,{...aim(cam,b()),fov:36});await tween(.9,t=>{const c=reach(p,b());p.aR=a0.map((v,i)=>lerp(v,c[i],t));p.hp=.02+.26*t});A.t(2600,.05,.25,'square',1900);A.n(.04,.4,5200,2600);p.star=1;await wait(.5);await tween(.6,t=>{const c=reach(p,b());p.aR=c.map((v,i)=>lerp(v,a0[i],t));p.hp=lerp(.28,-.05,t)});p.aR=null;A.bell();await wait(.6);
await camTo(.6,{...aim(cam,headPos(p)),fov:44});await tween(.5,t=>p.cig=t);await q('Well. It\'s been a pleasure doing business with you.');await tween(.4,t=>p.cig=1-t);p.cig=0;await wait(.4);
/* something under the desk */
await tween(.55,t=>{p.hp=.42*t;p.lean=.2+.24*t;p.aR=[.55*t,.35*t,.05]});A.n(.12,.7,700,180);await wait(.5);p.hold='shot';A.t(190,.06,.5,'square',120);A.n(.05,.8,2400,700);await tween(.32,t=>{p.hp=lerp(.42,-.04,t);p.lean=lerp(.44,.12,t);p.aR=[lerp(.55,1.5,t),lerp(.35,.12,t),-.06];p.aL=[lerp(.3,1.35,t),lerp(.7,.4,t),-.3,0,0,0,.9];cam.fov=lerp(44,50,t)});A.t(150,.05,.6,'square',90);A.n(.05,.9,1800,500);await wait(.75);
A.shot();rumble(700,1,1);dark=4;shake=calm?0:.05;await tween(.07);$('#fade').style.opacity=1;dark=1;shake=0;Object.assign(p,{hold:null,aR:null,aL:null,star:0,lean:.24,hp:.3});await wait(2.4);if(run===me)over('law')}
"""+s[j:]
r("'He only pulls on that cigar when he\\'s lying.'","''",s.count("'He only pulls on that cigar when he\\'s lying.'")) if "'He only pulls on that cigar" in s else None
r("if(p.hold==='gun')draw(MS.gun,","if(p.hold==='shot')draw(SHG,'white',mul(H,T(0,-.06,0),RX(PI/2),Sc(1.25)));if(p.hold==='gun')draw(MS.gun,")
r("person(PE.cor);person(kell);","person(PE.cor);person(kell);if(kell.star)draw(STAR,'white',mul(bodyM(kell).t,T(.095,.35,.175),RX(-.08),Sc(.042)),ONE,.25);")
r("asCut=()=>Object.assign(kell,{J:null,","asCut=()=>Object.assign(kell,{J:null,star:0,hold:null,cig:0,")
# thoughts
i=s.index("if(scn==='cel'&&S.cutr&&S.wall>.9&&!S.pot");j=s.index("\n",i)
s=s[:i]+"if(scn==='cel'&&S.cutr&&S.wall>.9&&!S.pot&&S.badge&&!S.conf){if(!S.bs)return'I wonder what he\\'d do if he saw this badge.';if(!S.vq&&(S.board||S.cab))return'If anybody knows what a visage is, he does.'}"+s[j:]
open(p,'w').write(s);open('/tmp/a.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
