# v101: the diary on the first night, the mirror stays as cracked as it is, and what he says when you quit
p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the mirror doesn't crack again while you brush
rep("if(i===6){A.t(2400,.12,.25,'square',900);A.n(.12,.5,6000,1500,'highpass');S.ck=1;await wait(.9)}","")
# the diary: you write it before you sleep, and it's in the drawer from then on
rep(r"const todo=()=>!S.br?'I ought to brush my teeth.':!S.cu?'Did that curtain just move?':'I should get some sleep.';",
r"""const todo=()=>!S.br?'I ought to brush my teeth.':!S.cu?'Did that curtain just move?':!S.dy?'I ought to write it down before I sleep.':'I should get some sleep.';
/* what happened in the last town, in his own hand (Noah's telling) */
const DIARY=['The game was simple.','The bartender could see the cards of the guy I was playing against, and he would do a little tell if I should raise.','He got caught by one of the guy\'s friends, who called him out in front of the entire bar.','The guy I was playing with was so drunk that he just jumped up with his gun and shot the man at the bar in the head.','And it was my fault.'];
async function diary(){cut(1);const c={x:-.55,y:1.5,z:-1.75};await camTo(.8,{...c,...aim(c,[-1.15,.72,-2.9]),fov:48});
if(!S.slept){A.s('wood1',.3,1.3);await wait(.5);for(let i=0;i<7;i++){A.n(.16,.12,R(2600,3600),R(1500,2400),'bandpass');await wait(R(.22,.4))}await wait(.4);S.dy=1;await say('','I write down what happened in the last town. Then I shut it in the drawer.');await back(.5);cut(0);cap(todo(),0,4);return}
A.s('wood1',.3,1.3);await wait(.4);await say('','My diary. It\'s my handwriting.');for(const l of DIARY)await say('','"'+l+'"');await back(.5);cut(0)}""")
rep("{x:-1.6,z:-1.5,r:1.9,l:()=>'Go to sleep',on:()=>S.cu&&!S.slept||S.ev===2,","{x:-1.15,z:-2.75,r:1.45,l:()=>S.slept?'Read the diary':'Write in the diary',on:()=>S.slept?S.ev!==2:S.cu&&!S.dy,f:()=>diary()},{x:-1.6,z:-1.5,r:1.9,l:()=>'Go to sleep',on:()=>S.cu&&S.dy&&!S.slept||S.ev===2,")
# "I quit": he throws the last town back at you, and then whatever else you did here (Noah's lines)
rep("await q('Quit breathing?');await grab();if(run!==me)return;",r"""await q('Quit breathing?');await wait(.6);await q('You didn\'t quit when another man died for your con.');
if(S.conf){await wait(.4);await q('You didn\'t quit when a man asked for your help and then you watched him burn.')}
if(S.ros===2){await wait(.4);await q('You didn\'t quit when a man was only looking for help and you cut his throat.')}
{const n=S.sq?SLO.filter(k=>S.sq.sold[k]).length:0;if(n){await wait(.4);await q(n===SLO.length?'You didn\'t quit when a man asked for every secret in town and you gave him every single one.':'You didn\'t quit when a man asked for secrets and people disappeared.')}}
await wait(.5);await grab();if(run!==me)return;""")
open(p,'w').write(s);print('p145 ok')
