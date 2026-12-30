p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
# the deputy's star hung in the air after he left
r("if(p.star)draw(MS.cube,'white',mul(bodyM(p).t,T(.09,.36","if(p.star&&!p.hide)draw(MS.cube,'white',mul(bodyM(p).t,T(.09,.36")
# the man with the keys says no three times and means it, till you've got the job
r("on:()=>!S.door,f:corner}","on:()=>!S.door&&(S.ch2||S.corner<3),f:corner}")
i=s.index("await say(p.name,L[S.corner]);S.corner++;");j=s.index("async function shoot(p,fate)",i)
s=s[:i]+"await say(p.name,L[S.corner]);S.corner++;await back();S.quiet=0;cut(0);if(S.corner===2)cap('At the bar, a head is turning.')}\n"+s[j:]
r("if(S.corner||S.door){S.door=4;S.dr=1;PE.cor.hide=1}/* you've met him, so from here on he stays down in the cellar */","")
# a smirk opens where the smirk is, from the middle, and the high corner stays shut on the cigar
r("dr(MS.ball,'white',mul(hd,T(e[0]+(p.f.smirk?.012:0),e[1]-.003-.006*J.m,e[2]-.002),Sc(.021-.006*J.m,.0025+.0115*J.m,.006)),[.07,.018,.016])}",
"""if(p.f.smirk){for(const[a,b,c,k]of smkL(p.f)){const h=.0115*J.m*k;if(h<.0012)continue;dr(MS.ball,'white',mul(hd,T(a,b-h*.8,c-.0035),Sc(.0058,h+.0012,.0055)),[.075,.018,.016])}}
else dr(MS.ball,'white',mul(hd,T(e[0],e[1]-.003-.006*J.m,e[2]-.002),Sc(.021-.006*J.m,.0025+.0115*J.m,.006)),[.07,.018,.016])}""")
# the smirk itself: one clean line, high on his left, and the cigar's stuck in the high corner
r("function skull(","""const smkY=x=>x<.02?-.475:x<.2?lerp(-.475,-.425,((x-.02)/.18)**1.3):lerp(-.425,-.35,(x-.2)/.1),smkP=(f,x)=>{const y=smkY(x);return skull(f,{gape:0,smile:1},x,y,sqrt(1-x*x-y*y))},
smkL=f=>f.smk||(f.smk=Array.from({length:25},(_,i)=>{const x=lerp(-.19,.3,i/24);return[...smkP(f,x).slice(0,3),x<-.18||x>.17?0:sin(PI*(x+.18)/.35)**.6,x]}));
function skull(""")
r("dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);","dr(p.f.m,p.f.t,hd,p.tn||(p.ill?[.86,.93,.88]:ONE),p===rider?.12:0);if(p.f.smirk&&!(p.wrapK>0))for(const[a,b,c,,x]of smkL(p.f))dr(MS.ball,'white',mul(hd,T(a,b,c-.0012),Sc(.0062,.0019*(1-.45*abs(x-.05)/.25),.0026)),[.13,.055,.045]);")
i=s.index("cigar:(p,t,hd,k)=>{");j=s.index("m=mul(hd,T(.034,-.078,.128),RY(.42),RX(PI/2-.12-.16*c));",i)
r("m=mul(hd,T(.034,-.078,.128),RY(.42),RX(PI/2-.12-.16*c));","q=p.f.cgP||(p.f.cgP=smkP(p.f,.225)),m=mul(hd,T(q[0]-.004,q[1]-.002,q[2]-.012),RY(.5),RX(PI/2+.1-.16*c));")
# his words: just say he talks in his sleep
r("?'He talks in his sleep. Get close and listen.':''","?'He talks in his sleep.':''")
r("['The little man in the saloon talks in his sleep. Get close and listen.',","['The little man in the saloon talks in his sleep.',")
# Nobody: you know the name and that's all, till something tells you what to do about him
r("()=>S.debt||S.cab||S.sv||S.conf?'':more('name',MP[4].t,'He'),","()=>'',")
r("const know2=know().filter(Boolean),","const know2=id==='nob'&&!o.todo.length&&!o.done.length?['???']:know().filter(Boolean),")
# a phone only sends a click for the first finger. The run and use buttons have to work with the other thumb on the stick
r("if(!ok)RUN.tg=0;RUN.on=0;","if(!ok)RUN.tg=max(0,RUN.tg-dt);else if(RUN.tg)RUN.tg=.3;RUN.on=0;")
r("$('#run').addEventListener('click',()=>{RUN.tg=RUN.tg||RUN.out?0:1;$('#run').blur()});","const thumb=(e,f)=>{let t0=-1e9;e.style.touchAction='none';e.addEventListener('pointerdown',v=>{if(v.pointerType!=='touch')return;v.preventDefault();t0=v.timeStamp;f()});e.addEventListener('click',v=>{if(v.timeStamp-t0>900)f();e.blur()})};thumb($('#run'),()=>{RUN.tg=RUN.tg||RUN.out?0:2.5});")
r("if(b)$('#run').className=RUN.on?'on':''}","if(b)$('#run').className=RUN.on||RUN.tg?'on':''}")
r("$('#act').addEventListener('click',useIt);","setTimeout(()=>thumb($('#act'),useIt));")
# just a door at the top of the hotel stairs
i=s.index("/* the way through at the top, and a bit of the hall you can see from down here */");j=s.index("G('rug').quad([-2,.01,3.6]",i)
s=s[:i]+"""/* the door at the top of the stairs */
{const P=G('paper'),k=[.72,.56,.3],q=(x0,x1,y0,y1)=>P.quad([x0,y0,-5],[x1,y0,-5],[x1,y1,-5],[x0,y1,-5],k,(x1-x0)*.7,(y1-y0)*.7);q(4,6,0,3.2);q(4,6,3.2,6.4);
w.box(5,3.2,-4.98,1.12,2.2,.04,d);w.box(5,3.215,-4.955,1.0,2.14,.05,[.44,.25,.15],1.4);
for(const x of[4.77,5.23])for(const[y,h]of[[3.36,.72],[4.32,.86]]){w.box(x,y,-4.93,.34,h,.025,[.3,.17,.1],1);w.box(x,y+.05,-4.918,.24,h-.1,.025,[.5,.29,.175],1)}
W.box(5.41,4.17,-4.925,.07,.17,.02,[.62,.46,.2]);at(mul(T(5.41,4.27,-4.92),RX(PI/2)),()=>W.lathe([[.014,0],[.014,.03],[.036,.045],[.04,.065],[.001,.09]],8,[.88,.68,.32]));for(const y of[3.5,4.95])W.box(4.52,y,-4.925,.03,.14,.03,[.5,.38,.18]);
for(const x of[4.42,5.58])w.box(x,3.2,-4.95,.14,2.26,.12,d,1);w.box(5,5.4,-4.95,1.46,.16,.14,d,1);w.box(5,5.56,-4.95,1.6,.05,.2,[.36,.22,.14]);
W.box(5,5.76,-4.95,.1,.22,.05,[.3,.24,.14]);W.box(5,5.78,-4.88,.03,.03,.12,[.3,.24,.14]);at(T(5,5.8,-4.82),()=>W.lathe([[.03,0],[.055,.07],[.035,.17],[.001,.2]],7,[2.7,2.05,1.15]))}
"""+s[j:]
r("[5,4.75,-6.2,4.6,1.5*fl,1.05*fl,.55*fl]","[5,5.6,-4.45,4.4,1.35*fl,.95*fl,.5*fl]")
open(p,'w').write(s)
