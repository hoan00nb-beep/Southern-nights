p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
r("${S.ch2?'':' of $100'}<br>${S.ch2?`Sleight ${S.sleight}`:S.money>=100?'Talk to the man at the bar':'Win $100 at the card table'}`","${S.ch2||S.demo?'':` of $100<br>${S.money>=100?'Talk to the man at the bar':'Win $100 at the card table'}`}`")
r("`<b>${p.name}</b><span>Sleight ${S.sleight}</span>`","`<b>${p.name}</b>`")
r("S.sleight++;hud();A.t(520,.12,.12,'triangle',760);talk(`Your hands are getting steadier. Sleight is ${S.sleight} now.`)};","S.sleight++};")
r("sleight:['Your Sleight',2,1,6]","sleight:['How steady your hands are',2,1,6]")
open(p,'w').write(s)
import re
print('left',re.findall(r".{30}Sleight.{20}",s))
s=open(p).read()
r("if(S.money<100){A.t(62,.5,.4,'sawtooth',44);","if(S.money<100&&S.grunt>2)return ateFill();if(S.money<100){A.t(62,.5,.4,'sawtooth',44);")
r("else await say(rider.name,pick(['Hrm.','Mmh.','Hnh.']));await back(.3);cut(0);return}","await back(.3);cut(0);return}")
r("deny:['Dead','Nobody has told him no in a long time.'],","deny:['Dead','Nobody has told him no in a long time.'],ate:['Eaten','He was still hungry.'],")
r("async function talkRider(){","""/* you kept bothering him. He's older than he looks */
async function ateFill(){const p=rider,me=run;S.quiet=1;A.drone(.22,1.5);p.still=1;await camTo(1,{...aim(cam,headPos(p)),fov:44,sy:-.12});await wait(.5);
await say(p.name,'In the garden, I ate my fill.');if(run!==me)return;const h0=p.hy,th=clamp(angd(p.yaw,atan2(cam.x-p.x,cam.z-p.z)),-2.9,2.9);A.t(1180,3,.03,'sine',1240);
/* only his head comes around */
await tween(2.8,t=>{p.hy=lerp(h0,th*.55,t);track(p,.08)()});await say(p.name,'When there was only dust, I ate my fill.');if(run!==me)return;await tween(2.2,t=>{p.hy=lerp(th*.55,th,t);p.smile=lerp(.1,.35,t);cam.fov=lerp(44,36,t);track(p,.12)()});await wait(.4);
await say(p.name,'And I think now I\\'ll...');if(run!==me)return;await tween(1.6,t=>{p.smile=lerp(.35,1.1,t);track(p,.14)()});await wait(.5);await say(p.name,'I\\'ll eat you.');if(run!==me)return;p.still=0;if(CK&&CK.f)CK.f.grunt=0;
void grinKill('ate',{hold:.25,open:2.2,lean0:0,lean:.3,roll:.7})}
async function talkRider(){""")
open(p,'w').write(s)
s=open(p).read()
# twenty dollars in your pocket. Nobody hands you anything
r("money:0,ec:","money:20,ec:")
i=s.index("/* somebody wants you playing */");j=s.index("async function table(){",i)
s=s[:i]+"/* so you're never stuck with nothing to bet */\nconst stake=m=>{S.money=20;A.cash();mkHud(m);talk('That was the last of it. There\\'s another twenty in your boot.')};\n"+s[j:]
r("'I don\\'t have any money. There\\'s an empty chair at that card table.',0,5","'I\\'ve got twenty dollars to my name. There\\'s an empty chair at that card table.',0,5")
r("'I don\\'t have any money. There\\'s an empty chair at that card table.'","S.money<=20?'I\\'ve got twenty dollars to my name. There\\'s an empty chair at that card table.':'I\\'m still short of a hundred.'")
open(p,'w').write(s)
s=open(p).read()
r("'I took his money'","'I took a job from him'")
open(p,'w').write(s)
