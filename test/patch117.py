p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
i=s.index("const MUM=[");j=s.index("];",i)
s=s[:i]+"""const MUM=['"Name, name, what\\'s my name?"','"Nobody knows, nobody knows."','"'+LNAME+', all alone, all alone."'"""+s[j:]
r("mumble(m===3?6:9)","mumble(m===2?8:7)");r("if(m===3&&!S.nameK)","if(m===2&&!S.nameK)")
open(p,'w').write(s)
