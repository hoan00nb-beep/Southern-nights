import re
s=open('/home/claude/con/sh.py').read().replace('_t.html','index.html').replace('CASTN();','')
open('/home/claude/con/sh3.py','w').write(s)
