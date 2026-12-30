# run.py <skip name> <hook file> [EV] [option] -> /tmp/sk2.jpg
import subprocess,sys
name,hook=sys.argv[1],open(sys.argv[2]).read();ev=sys.argv[3] if len(sys.argv)>3 else '2';opt=sys.argv[4] if len(sys.argv)>4 else ''
r=subprocess.run(['python3','/home/claude/tests/sk2.py',name,hook,ev,opt],capture_output=True,text=True,timeout=285)
print('\n'.join(l[:1800] for l in (r.stdout+r.stderr).split('\n') if not any(w in l for w in ['proxy','accounts','llowed','README','host','Otherwise','Free plan','officially','CORS'])))
