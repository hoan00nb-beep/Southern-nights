# g.py "<regex>" [after=300] [before=120] [max=8] [file]
import re,sys
pat=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 300;b=int(sys.argv[3]) if len(sys.argv)>3 else 120;mx=int(sys.argv[4]) if len(sys.argv)>4 else 8
s=open(sys.argv[5] if len(sys.argv)>5 else '/home/claude/game/index.html').read()
ms=[m for m in re.finditer(pat,s) if m.start()>4300000 or len(sys.argv)>5]
print(len(ms),'hits')
for m in ms[:mx]:
    j=m.start();print('@',j,'|',s[max(0,j-b):j+n].replace('\n','\\n'));print()
