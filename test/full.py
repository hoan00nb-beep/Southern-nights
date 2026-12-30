import re,sys
x=open('doc.xml').read();sess='';M={}
for m in re.finditer(r"\b(?:id|first|last)='([^']*)'",x):
    v=m.group(1)
    if v.startswith('.'): M.setdefault(v,[]).append((sess+v))
    else: sess=v.rsplit('.',1)[0]
for k in sys.argv[1:]: print(k,M.get(k))
