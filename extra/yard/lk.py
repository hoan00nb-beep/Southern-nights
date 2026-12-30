# lk.py out.jpg pre shotsfile [post]
import json,subprocess,sys
V=eval(open(sys.argv[3]).read());pre=open(sys.argv[2]).read() if sys.argv[2]!='-' else 'async()=>1'
r=subprocess.run(['python3','/home/claude/test/look11.py',json.dumps(V),pre,sys.argv[1],'/home/claude/game/index.html']+sys.argv[4:],capture_output=True,text=True,timeout=280)
print('\n'.join(l[:700] for l in (r.stdout+r.stderr).split('\n') if l and not any(w in l for w in ['proxy','accounts','llowed','README','host','Otherwise','Free plan','officially'])))
