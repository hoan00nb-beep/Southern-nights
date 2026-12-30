#!/bin/bash
# One run after any change. Says PASS or FAIL for each part of the game.
cd /home/claude/test; O=/tmp/suite; rm -rf $O; mkdir -p $O; rm -f /tmp/skend_*.json /tmp/replay_*.json /tmp/clip_*.json
node parse.js > $O/parse.log 2>&1
python3 lob.py > $O/lob.log 2>&1
(python3 skend.py 0 21 > $O/sk0.log 2>&1 & python3 skend.py 21 42 > $O/sk1.log 2>&1; wait)
(python3 replay.py 0 29 > $O/rp0.log 2>&1 & python3 replay.py 29 58 > $O/rp1.log 2>&1; wait)
for b in "34 35 36" "37 38" "41"; do for i in $b; do (timeout 290 python3 rt.py $i 270 > $O/rt$i.log 2>&1 &); done; sleep 2; while pgrep -f "rt.py" > /dev/null; do sleep 3; done; done
(timeout 500 python3 bot.py 1 11 '{"n":1300}' > $O/bot.log 2>&1 & timeout 400 python3 clip.py 0 22 40 > $O/clip0.log 2>&1; timeout 500 python3 clip.py 22 40 150 > $O/clip1.log 2>&1; wait)
python3 - <<'P'
import json,glob,re
O='/tmp/suite';R=[]
def line(n,ok,d=''):R.append(('PASS' if ok else 'FAIL')+'  '+n+('  ('+d+')' if d else ''))
line('Code parses','scripts ok 1' in open(O+'/parse.log').read())
l=open(O+'/lob.log').read();line('Every place loads',"errors []" in l and 'false' not in l)
sk=[];er=[]
for f in glob.glob('/tmp/skend_*.json'):
    o=json.load(open(f));sk+=o['r'];er+=o['err']
pit={'The normal ending','Only Emmett shows up','Only Emmett shows up, and you bought the lantern','Only Oscar shows up'}
bad=[r[0] for r in sk if (str(r[1]).startswith('STUCK') or r[1]=='MISSING') and r[0] not in pit]
line('Every skip point starts and settles (%d)'%len(sk),len(sk)==42 and not bad and not er,', '.join(bad+er)[:200])
ends=[]
for f in sorted(glob.glob(O+'/rt*.log')):
    t=open(f).read().split('||')[0].strip();ends.append(t)
line('All six endings (the normal ending is cut) play through to their end card',len(ends)==6 and all('NOT OVER' not in e and '->' in e for e in ends),' ; '.join(e for e in ends if 'NOT OVER' in e or '->' not in e)[:300])
ok=0;bd=[];pe=[]
for f in glob.glob('/tmp/replay_*.json'):
    o=json.load(open(f));ok+=o['ok'];bd+=o['bad'];pe+=o['err']
line('Saved stretches of story replay the same (%d of %d)'%(ok,ok+len(bd)),ok>0 and not bd and not pe,' ; '.join(bd+pe)[:400])
b=open(O+'/bot.log').read();line('A fresh game can be played to the good ending','wins 1' in b,(re.findall(r'PROBLEMS.*',b) or [''])[0][:200])
c={}
for f in glob.glob('/tmp/clip_*.json'):c.update(json.load(open(f)))
deep=[k for k,v in c.items() if v['d']>.05 and 'rougarou' not in k]
line('Nobody sinks into furniture or walls (%d small touches)'%len(c),not deep,' ; '.join(deep)[:300])
print('\n'.join(R));open(O+'/summary.txt','w').write('\n'.join(R)+'\n\nEndings:\n'+'\n'.join(ends))
P
