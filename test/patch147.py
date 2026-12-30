# v103: Noah's own edits from the dialogue list, brought into the game word for word
p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep(r"'Can only cheat a town so long before it\'s time to hightail it out of there.'",r"'You can only cheat a town so long before it\'s time to hightail it out of there.'")
rep(r"!S.dy?'I ought to write it down before I sleep.':",r"!S.dy?'I ought to keep a journal.':")
rep(r"await say('','I write down what happened in the last town. Then I shut it in the drawer.');",r"await say('','I write a little till my eyes get heavy. Then I shut it in the drawer.');")
rep(r"await say('','My diary. It\'s my handwriting.');",r"await say('','Nothing worth reading again\u2026');")
rep(r"'And it was my fault.'];",r"'I didn\'t know what to do, so I ran\u2026 it was my fault.'];")
rep("l:()=>S.slept?'Read the diary':'Write in the diary'","l:()=>S.slept?'Read the journal':'Write in the journal'")
# "MERCY!?!?" and the wall (Noah's scene). The words go big and red and shake; then he lifts you, and throws you
rep("#dlg p{margin:0;min-height:3.6em;font-size:23px;line-height:1.3}","#dlg p{margin:0;min-height:3.6em;font-size:23px;line-height:1.3}#dlg.yell p{font-size:40px;color:#e3322a;letter-spacing:3px;text-align:center;animation:yl .08s steps(1) infinite}@keyframes yl{0%{transform:translate(-3px,1px) rotate(-.6deg)}25%{transform:translate(3px,-2px) rotate(.5deg)}50%{transform:translate(-2px,-2px) rotate(.3deg)}75%{transform:translate(3px,2px) rotate(-.4deg)}}@media(prefers-reduced-motion:reduce){#dlg.yell p{animation:none}}")
rep("async function grab(){const p=rider;","""async function yell(p,t){const D=$('#dlg');D.classList.add('yell');let on=1;const f0=cam.fov,g0=p.gape||0;A.hit('grab',1.2);A.s('sting',1);A.t(52,2.4,.5,'sawtooth',34);rumble(900,1,1);
void tween(60,()=>{if(!on)return;p.gape=.85+.1*sin(tm*31);p.mo=1;p.smile=2.1;p.hr=calm?0:.05*sin(tm*23);shake=calm?0:.03;cam.fov=lerp(cam.fov,f0-9,.08);if(!calm)dark=floor(tm*13)%4===0?.5:1},x=>x);
await say(p.name,t);on=0;tw=tw.filter(w=>w.d!==60);D.classList.remove('yell');shake=0;dark=1;p.gape=g0}
async function grab(thr){const p=rider;""")
rep("cam.fov=lerp(cam.fov,58,.1)});A.hit('grab',1.35);$('#fade').style.opacity=1;","""cam.fov=lerp(cam.fov,58,.1)});A.hit('grab',1.35);
if(thr){/* up off the floor, higher than he is. Then the wall */const y0=cam.y,p0=cam.pitch;rumble(300,.8,.4);await tween(1.1,t=>{const e=ease(t);cam.y=y0+.95*e;cam.pitch=lerp(p0,-.42,e);cam.roll=calm?0:.05*sin(tm*17)*e;p.aL=[lerp(1.62,2.35,e),.12,-.12,0,.2,0,1];p.lean=lerp(.34,.1,e);shake=calm?0:.008});await wait(.7);
const x0=cam.x,z0=cam.z,d=hypot(cam.x-p.x,cam.z-p.z)||1,ux=(cam.x-p.x)/d,uz=(cam.z-p.z)/d,x1=clamp(x0+ux*2.2,-3.1,3.6),z1=clamp(z0+uz*2.2,-2.6,2.7);A.n(.3,.8,500,90);await tween(.26,t=>{cam.x=lerp(x0,x1,t);cam.z=lerp(z0,z1,t);cam.y=lerp(y0+.95,y0+.35,t);cam.roll=.5*t;cam.fov=lerp(58,80,t);p.aL=[lerp(2.35,1.3,t),.1,-.1,0,.2,0,0]},t=>t*t);
A.hit('fall',1.4);rumble(500,1,1);shake=calm?0:.06;await wait(.07);shake=0;cam.roll=0}
$('#fade').style.opacity=1;""")
rep("await wait(.5);await grab();if(run!==me)return;","await wait(.6);await q('You found yourself at the end of the tracks, looking for what?');await wait(.5);await yell(p,'MERCY!?!?');await wait(.3);await grab(1);if(run!==me)return;")
open(p,'w').write(s);print('p147 ok')
