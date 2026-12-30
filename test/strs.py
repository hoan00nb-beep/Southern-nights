import re
s=open('/home/claude/game/index.html').read()
# tokenise strings in each line, print lines holding prose strings with simplified code
out=[]
def unesc(x): return x.replace("\\'","'").replace('\\"','"').replace('\\n','\n')
for n,l in enumerate(s.split('\n'),1):
    strs=[unesc(m.group(1) if m.group(1) is not None else m.group(2)) for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|`((?:[^`\\]|\\.)*)`",l)]
    pr=[x for x in strs if re.search(r"[A-Za-z]{2,}.* .*[a-z]",x) or re.search(r"^[A-Z][a-z' ]+[.?!]$",x)]
    pr=[x for x in pr if not re.search(r"\d+px|rgba|sans|gl_|vec\d|=>|<|\.style",x)]
    if pr: out.append((n,len(l),pr))
print(len(out),sum(len(' '.join(p)) for _,_,p in out))
for n,L,p in out: print(n,L,len(p),p[0][:50])
