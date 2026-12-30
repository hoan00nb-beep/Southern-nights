p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# ---- Hale's secret: he was supposed to go
r("s:['Sheriff Dunn rode south to meet that man. He told me to stay put.','His horse came back that night.'],q:'I didn\\'t go looking for him.'","s:['I was supposed to ride out with Sheriff Dunn, to meet that man.','He went by himself. His horse came back without him.','Then that man came walking into town all alone.'],q:'I told the sheriff I was sick.'")
# ---- what he's seen out his window
r("await q('There\\'s a fella down at the bar that calls himself Nobody. He\\'s got a cabin out past the south gate.');await q('We used to go fishing. Then a month ago he sat down next to me, and he didn\\'t know who I was.');\nif(await q('Go look in that cabin for me, while he\\'s at the bar.',","await q('I can see the south gate from up here, between the boards.');await q('That fella at the bar who calls himself Nobody, he walks out through it every few nights. He comes back before sunup, muddy to the knees.');await q('Somebody ought to follow him. I can\\'t make myself do it.');\nif(await q('Go see what\\'s out there for me, while he\\'s at the bar.',")
r("await q('Then who have I been sitting next to?',['A visage. It\\'s wearing him']);await wait(.9);await q('A whole month I sat by him. He always looked like he wanted to ask me for something.');","await q('Then what\\'s that sitting down at the bar?',['A visage. It\\'s wearing his face']);await wait(.9);await q('So that\\'s what the walking\\'s for. He\\'s keeping him alive.');await q('I sat up here and watched him go, night after night, and I never said a word to anybody.');")
r("'Nobody\\'s still at the bar. That cabin ought to be empty.'","'Nobody\\'s still at the bar. Where does he go at night?'")
r("['The deputy\\'s favor','He wants you to look in a cabin while Nobody\\'s at the bar.'","['The deputy\\'s favor','He wants to know where Nobody goes at night.'")
# ---- a face only lasts as long as the man it came from
r("[['That\\'s my face',12,30,-.03],['he\\'s got on.',14,48,.02],['They don\\'t',12,78,.03],['last him.',16,96,-.04],['He cried when',10,126,.03],['he took it.',14,144,-.02]]","[['That\\'s my face',12,30,-.03],['he\\'s got on.',14,48,.02],['It lasts as',12,78,.03],['long as I do.',14,96,-.04],['So he brings',10,126,.03],['me water.',16,144,-.02]]")
r("cap('Then whose face is Nobody wearing?',0,6)","cap('Nobody\\'s been keeping him alive.',0,6)")
r("note('He keeps tapping the page. \"They don\\'t last him.\"')","note('He writes something else. \"He cries the whole time he\\'s here.\"')")
r("await say('','Visage. He wrote it over and over.');","await say('','Visage. Somebody wrote it over and over.');")
r("await q('It hasn\\'t got a face, so it steals one. A month later that one\\'s falling off, and it has to go steal another. Where does that get you?');","await q('It hasn\\'t got a face, so it steals one. Then it has to keep the poor fella alive, because when he goes, the face goes. What kind of a life is that?');")
# ---- Nobody, when he sends you out there
r("await say(n.name,'So you owe me. There\\'s a man hiding in a cabin past the gate. He\\'s hurt already. Go finish him.');","if(S.rip)await say(n.name,'So you owe me. There was a man in that cabin. I needed him, and you let him walk out.');else{await say(n.name,'So you owe me. There\\'s a man in a cabin past the gate. He\\'s hurt already.');await say(n.name,'I don\\'t need him anymore. Go finish him.')}")
r("cap(S.debt?'South, past the gate. A cabin out in the trees.':'',0,5)}","cap(S.debt&&!S.rip?'South, past the gate. A cabin out in the trees.':'',0,5)}")
r("'And you\\'ve been out to the cabin. So you know what I am.'","S.rip?'And you let him walk right out of that cabin. So you know what I am.':'And you\\'ve been out to the cabin. So you know what I am.'")
# ---- mud
r("draw(MS.tube,'cloth',mul(K,Sc(.115*w,.41,.125)),p.pants)","draw(MS.tube,'cloth',mul(K,Sc(.115*w,.41,.125)),p.mud||p.pants)")
r("draw(MS.hem,'cloth',mul(K,Sc(w,1,1)),p.pants);","draw(MS.hem,'cloth',mul(K,Sc(w,1,1)),p.mud||p.pants);")
r("MP[4].seam=1;MP[4].f0=MP[4].f;","MP[4].seam=1;MP[4].f0=MP[4].f;const MUD=[.42,.27,.15];MP[4].mud=MP[4].shoes=MUD;")
r("Object.assign(n,a,{f:n.f0,seam:1,sk:null,J:null});if(k)","Object.assign(n,a,{f:n.f0,seam:1,sk:null,J:null,mud:k?null:MUD,shoes:k?null:MUD});if(k)")
r("w.box(-1.9,.7,1.1,1.2,.07,.8,d,1);for(const q of[-1,1])for(const z of[.8,1.4])","""/* muddy prints, from the door to the cot and back. A jug, a cup, a plate scraped clean */
for(let i=0;i<9;i++){const u=i/8,x=.1+1.3*u*u+(i%2?.11:-.11),z=2.6-3.6*u;at(mul(T(x,.008,z),RY(-.35*u+PI)),()=>{W.box(0,0,.05,.085,.004,.15,[.5,.34,.2]);W.box(0,0,-.075,.07,.004,.07,[.5,.34,.2])})}
at(T(1.5,0,-1.95),()=>{W.lathe([[.07,0],[.1,.07],[.085,.17],[.045,.22],[.055,.26],[.05,.255],[.001,.2]],9,[.5,.47,.42]);W.box(.1,.1,0,.03,.09,.02,[.5,.47,.42])});at(T(1.36,0,-1.68),()=>W.lathe([[.035,0],[.04,.08],[.034,.078],[.001,.05]],8,[.6,.58,.52]));at(T(1.3,0,-2.02),()=>W.lathe([[.07,0],[.12,.018],[.11,.02],[.001,.008]],11,[.62,.6,.55]));
w.box(-1.9,.7,1.1,1.2,.07,.8,d,1);for(const q of[-1,1])for(const z of[.8,1.4])""")
open(p,'w').write(s)
