p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("cut(0);if(c)cap(c,0,5)};\nif(!S.badge){if(await q(pick(['Back so soon?','Go on, now.','You lost?']),['Can I ask you something?','Never mind'])===0)","""cut(0);if(c)cap(c,0,5)};
/* there's one name he won't have said down here */
const MQ=S.jn===2&&!S.aq.mal?['Who\\'s '+JNAME+'?']:[],mal=async()=>{S.aq.mal=1;S.quiet=1;A.drone(0,.03);const s0=p.smile,l0=p.lean||0;await tween(.4,t=>{p.smile=lerp(s0,0,t);p.hp=lerp(.02,-.2,t)});await wait(1.5);await q('Get out.');save();Object.assign(p,{stare:0,look:lk||[0,.8,-10],hp:.3,smile:0,lean:l0});await go('sal',-6.95,-3.75,.9,'He knew that name.')};
if(!S.badge){const i=await q(pick(['Back so soon?','Go on, now.','You lost?']),['Can I ask you something?',...MQ,'Never mind']);if(MQ.length&&i===1)return mal();if(i===0)""")
r("if(!S.bs){if(await q('Back so soon?',['Show him the badge','Never mind'])!==0)return done();","if(!S.bs){const i=await q('Back so soon?',['Show him the badge',...MQ,'Never mind']);if(MQ.length&&i===1)return mal();if(i!==0)return done();")
r("while(1){const L=[];if(S.rip&&!S.aq.rip)","while(1){const L=[];if(MQ.length)L.push([MQ[0],'mal']);if(S.rip&&!S.aq.rip)")
r("if(k==='no')break;S.aq[k]=1;","if(k==='no')break;if(k==='mal')return mal();S.aq[k]=1;")
open(p,'w').write(s)
