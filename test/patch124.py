import json,re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
def fn(name,a,b,n=1):
    """swap inside one scene only"""
    global s
    i=s.index('async function '+name+'(');j=s.find('\nasync function ',i+10);j=len(s) if j<0 else j
    t=s[i:j];assert t.count(a)==n,(name,t.count(a),a);s=s[:i]+t.replace(a,b)+s[j:]
M=json.load(open('/home/claude/snd/sfxn.json'))
r("growl2:[65.6052,1.615]}","growl2:[65.6052,1.615],"+','.join(f'{k}:[{v[0]},{v[1]}]' for k,v in M.items())+'}')
r("crack(){rumble(350,.3,.7);","""/* every way you can get hurt has its own sound */
pop(v=.7){rumble(60,.35,.3);if(this.s(pick(['pop1','pop2','pop3','pop4']),v,R(.82,1.15)))return;this.n(.03,.4*v,R(900,3000),300,'bandpass')},
hit(k,v=1.1){if(this.s(k,v,R(.96,1.05)))return;this.n(.3,.9,700,70);this.t(62,.35,.8,'sine',32)},
crack(){rumble(350,.3,.7);""")
C='A.crack()'
fn('grinKill',C,"A.hit('chomp',1.25)")
fn('feedReal',"j=floor(t*8);A.crack()","j=floor(t*8);A.pop()")
fn('feedReal',"style.opacity=1;A.crack();A.n(.35,1.2,420,50)","style.opacity=1;A.hit('cane',1.35);A.n(.35,.5,420,50)")
fn('pullUnder',C,"A.hit('under',1.35)")
fn('skinOff' if 'async function skinOff(' in s else 'ripOff',C,"A.hit('peel',1.1)") if s.count('async function skinOff(') else None
fn('ripped',"60);A.crack();A.t(50","60);A.hit('boards',1.35);A.t(50")
fn('ripped',"A.wail();A.crack();","A.wail();")
fn('watch',C,"A.pop(.95)")
fn('freed',C,"A.pop(.95)")
fn('grab',C,"A.hit('grab',1.35)")
fn('forever',C,"A.hit('out',1.1)")
fn('nobSnap',"A.crack();setTimeout(()=>{if(run===me)A.crack()},90);","A.hit('neck',1.4);")
fn('oscAlone',"A.s('rip',1.3);A.s('splat',1.3,.9,.04);A.crack();","A.hit('slit',1.3);A.s('splat',1.2,.85,.06);")
fn('quitting',"k=floor(t*7);A.crack()","k=floor(t*7);A.pop(.95)")
fn('quitting',"'sawtooth',50);A.crack();","'sawtooth',50);A.pop(1);")
fn('quitting',"k=floor(t*6);A.crack()","k=floor(t*6);A.pop(.9)")
fn('quitting',"A.s('howl',1,.8);A.crack();await wait(.4);A.crack();A.n(.5,.9,400,60);await wait(.5);A.crack();","A.s('howl',1,.8);A.hit('claw',1.2);await wait(.4);A.hit('maul',1);await wait(.5);A.hit('claw',1);")
fn('quitting',"A.t(44,.7,.9,'sine',28);A.crack();","A.t(44,.7,.9,'sine',28);A.hit('fall',1.4);")
fn('quitting',"A.crack();A.s('sting',1);","A.hit('dig',1.4);A.s('sting',1);")
fn('turned',C,"A.hit('claw',1.35)")
fn('caught',"A.drone(0,.05);for(let","A.drone(0,.05);A.hit('claw',1.35);for(let")
fn('slyEnd',C,"A.pop(.8)")
fn('gloves',C,"A.pop(1)")
fn('jumped',C,"A.hit('scuffle',1.2)")
fn('potion',C,"A.pop(.8)")
fn('told',"S.quiet=1;A.crack();","S.quiet=1;A.pop(1);")
fn('told',"if(random()<.05)A.crack()","if(random()<.09)A.pop(.8)")
fn('morDie',"A.crack();await wait(.5);A.gulp();","A.hit('eat',1.35);await wait(.5);")
fn('heard',"style.opacity=1;A.gulp();","style.opacity=1;A.hit('maul',1.35);")
fn('opened',"style.opacity=1;A.gulp();","style.opacity=1;A.hit('maul',1.35);")
fn('killed',"A.gulp();","A.hit('choke',1.1);")
fn('cutHim',"A.n(.14,1,7200,2200,'highpass');A.n(.2,.4,900,300);","A.hit('slit',1.1);")
r("I\\'ll be in the room at the end of the hall.');A.crack();","I\\'ll be in the room at the end of the hall.');A.pop(1);")
open(p,'w').write(s)
print('left',[(re.findall(r'function (\w+)',s[:m.start()])[-1],s[m.start()-60:m.start()+30]) for m in re.finditer(r'A\.crack\(\)',s)])
s=open(p).read()
fn('jumped',"m.walk=0;\nA.n(.3,1.1,420,60);","m.walk=0;\nA.hit('grab',1.2);A.n(.3,.6,420,60);")
open(p,'w').write(s)
s=open(p).read()
r("this.get('sfx').then","this.get('sfx2').then");r("if(k!=='sfx')this.b[k]=b","if(k!=='sfx2')this.b[k]=b")
open(p,'w').write(s)
s=open(p).read()
r("LokiF, independent.nu</p>","LokiF, congusbongus, independent.nu</p>")
open(p,'w').write(s)
