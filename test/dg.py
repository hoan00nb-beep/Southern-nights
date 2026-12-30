import re
s=open('pit.py').read()
s=s.replace("x.fillText(t.toFixed(2)","x.fillText(t.toFixed(2)+' '+(DIG.etl||0).toFixed(1)+' '+(DIG.etr||0).toFixed(1)+' tw '+DIG.tl.toFixed(1)+' '+DIG.tr.toFixed(1)")
open('pit2.py','w').write(s)
