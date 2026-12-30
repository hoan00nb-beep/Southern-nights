# hand the bottle over at the cabin and pick who gets it: 0 Nobody, 1 the bandaged man
import re,sys
s=open('jd3.py').read()
s=s.replace("dlgFull();dlgEnd(0)","dlgFull();const o=dl&&dl.opts||[],i=o.findIndex(t=>/bandaged man/.test(t));dlgEnd(i>=0&&window.PICK?i:0)")
open('jd3p.py','w').write(s)
