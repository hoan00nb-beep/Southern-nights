p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("const STRW=[.9,.71,.28],","const STR=Array.from({length:70},()=>[R(-1,1),R(.1,.95),R(-1,1),R(0,6),R(1.2,3.4),R(.6,1.3)]),STRW=[.9,.71,.28],")
# ================= the firefly's waiting right where the path starts, and it moves when you come up to it
r("on:0,u:12,x:0,y:1.3,z:0,k:0,n:S.fam?4:0,l:S.fam?[1,1,1,1]:[0,0,0,0],t:0,w:S.fam?9:0});","on:S.fs||S.fam?0:1,u:4.7,x:4.7,y:1.35,z:fz(4.7),k:0,n:S.fs||S.fam?4:0,l:S.fs||S.fam?[1,1,1,1]:[0,0,0,0],t:0,w:S.fs||S.fam?9:0});")
r("if(S.fam&&!q.x)","if((S.fs||S.fam)&&q.x<9)")
i=s.index("/* you have to stand there and look for a while */");j=s.index("q.w+=dt;const d=hypot(q.x-pl.x,q.z-pl.z);",i)
s=s[:i]+"""if(!q.on)return;
"""+s[j:]
r("if(!q.c&&q.w>2.2&&b<.9){q.c=1;cap('Is that a firefly?',0,3.6)}","if(!q.c&&q.w>1.2&&d<17&&abs(angd(pl.yaw,atan2(q.x-pl.x,q.z-pl.z)))<.6){q.c=1;cap('Is that a firefly?',0,4)}if(!q.go&&!q.n&&d<4.4){q.go=1;A.t(1318,1.6,.035,'sine',1320);A.t(1760,1.8,.02,'sine',1760,.12);if(b<1.3)cap('It wants me to follow it.',0,4)}")
r("if(d<6.5&&q.w>1.5)q.u+=dt*(d<4.5?4.6:3.3);else if(d>15&&q.u>pl.x+13)q.u-=dt*2;q.u=max(q.u,12.5);to=[q.u,1.25+.3*sin(tm*.8),fz(min(q.u,42))+.9*sin(q.u*.35)];","if(q.go&&d<7)q.u+=dt*(d<3.4?7:d<5?5.4:3.4);else if(q.go&&d>14&&q.u>pl.x+12)q.u-=dt*2.4;q.u=max(q.u,4.7);to=[q.u,1.35+(q.go?.3*sin(tm*.8):.16*sin(tm*1.3)),fz(min(q.u,42))+(q.go?.9*sin(q.u*.35):.25*sin(tm*.7))];")
r("const sp=min(1,dt*(q.n?.9:1.5));","const sp=min(1,dt*(q.n?.9:q.go?2.6:1.5));")
r("Sc(.42*k*(.7+.3*b))","Sc((q.go||q.n?.42:.62)*k*(.7+.3*b))")
r("function flyTick(dt){if(S.rip){","function flyTick(dt){if(!S.rip&&!S.fs&&S.ff&&hypot(pl.x-FCX,pl.z-FCZ)<6.9){void famScene();return}if(S.rip){")
r("/* what's under each of them. bit, what you see */","""/* what's in the clearing. You see all of it, whether you were looking or not */
async function famScene(){const me=run,q=S.ff;S.fs=1;cut(1);S.quiet=1;A.drone(.12,2);q.on=0;q.n=1;q.t=0;[q.x,q.y,q.z]=FLYP[0];q.w=9;const see=async(c,a,f,d)=>{const C={x:c[0],y:c[1],z:c[2]};await camTo(d,{...C,...aim(C,a),fov:f,sy:-.14})},lit=(n)=>{q.n=max(q.n,n);A.t([1175,988,880][n-2]||1175,2.6,.04,'sine')};
await see([cam.x,1.62,cam.z],[43.4,.2,24],50,1.3);await wait(.7);await say('','What happened here?');
await see([42,1.0,22.8],[43.1,.15,23.5],40,1.6);await wait(.5);await say('','Somebody\\'s doll. The ribbon\\'s been pulled out of her hair.');
lit(2);await see([44.1,1.0,22.75],[45.1,.12,21.95],40,1.5);await wait(.4);await say('','One little shoe. There\\'s only the one.');
lit(3);A.s('beat',1);await see([42.1,1.25,23.5],[43,.14,24.55],44,1.6);await wait(.6);await say('','She was reaching for something. There\\'s a pale mark where her ring used to be.');
lit(4);A.s('beat',1.1);await see([43.7,1.35,25.4],[44.8,.16,26.6],46,1.6);await wait(.6);await say('','There\\'s a watch chain on his vest, and no watch on the end of it.');
await see([40.3,1.95,22.4],[44.1,.2,24.8],56,2.4);await wait(.9);await say('','Somebody just dumped them out here.');await say('','They must not have cared at all.');S.fam=15;save();if(S.tb){A.s('sting',.5);await say('','I\\'ve seen what\\'s missing. It\\'s in his tin.')}
if(run!==me)return;S.quiet=0;A.drone(.03,2);Object.assign(cam,{sy:0});await back(.8);cut(0);if(!S.tb)cap('Somebody took a little something from every one of them.',0,5)}
/* what's under each of them. bit, what you see */""")
r("fc:0,bk:0,","fc:0,fs:0,bk:0,");r("fc:S.fc,bk:S.bk","fc:S.fc,fs:S.fs,bk:S.bk")
# ================= the journal keeps hold of it
i=s.index("['jack','The man in the cabin',()=>");j=s.index("],\n['end'",i)
s=s[:i]+"""['jack','The man in the cabin',()=>S.rip?{d:'I let the bandaged man out of the cabin, and he\\'s got a face now.'}:S.cab&&S.pot===1&&!S.sv?['The bandaged man in the cabin hasn\\'t got a face, and this bottle would give him one. There\\'s only enough for one person.','That man\\'s still out in the cabin.']:S.fam===15?S.tb?['That family\\'s things are in a tin under his cot. The watch, the ring, the ribbon and the shoe.'+(S.pot===2?'':' And he hasn\\'t got a face.'),'Those things in his tin came from the clearing.']:['Somebody killed a family and dumped them in the woods, off the road to the cabin. Whoever did it kept something from each of them.'+(S.ps?' There\\'s a poster at the hotel about a man called '+RIPN+'.':' Maybe there\\'s a notice up at the hotel.')]:S.cab&&S.conf&&S.pot!==2?['The bandaged man\\'s still in the cabin, and he hasn\\'t got a face.'+(S.badge?' Mr. Sly might have something for him.':'')]:null"""+s[j:]
r("()=>S.ps&&S.rip?RIPN:'The man in the cabin',()=>S.board||S.cab,","()=>S.ps&&S.rip?RIPN:S.board||S.cab?'The man in the cabin':'The bodies in the woods',()=>S.board||S.cab,")
r("['I\\'ve got the bottle. Take it to Nobody in the saloon.'","['I\\'ve got the bottle. Take it to Nobody in the saloon, if he\\'s the one who gets it.'")
r("/Sly|cellar|fewer scruples/.test(t)?'sly':","/firefly|follow it|clearing|every one of them|one shoe/.test(t)?'jack':/Sly|cellar|fewer scruples/.test(t)?'sly':")
r("['The firefly','Off to the left of the road. Look into the trees a while.'","['The firefly','Off to the left of the road.'")
r("()=>go('out',path(17),17,PI/2-.25)]","()=>go('out',path(15),15,.35)]")
open(p,'w').write(s)
