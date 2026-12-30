import re
s=open('jd5.py').read()
s=s.replace("if(PRE.includes('/*ch1*/')){run2=null;$('#start')&&0;}","if(PRE.includes('/*ch1*/')){run2=null;start();}")
open('jc1.py','w').write(s)
