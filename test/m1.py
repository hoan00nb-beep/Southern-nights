import re
s=open('botd.py').read()
s=s.replace("let to=pk(pl0);","let to=pk(pl0);to='und';").replace("  const acts=USE[scn]","  if(scn==='und'&&S.el===1){window.DBG=1;await useAt(USE.und.find(u=>/ladder|down/i.test(u.l()+''))?.x,USE.und.find(u=>/ladder|down/i.test(u.l()+''))?.z);continue}\n  const acts=USE[scn]")
open('botm.py','w').write(s)
