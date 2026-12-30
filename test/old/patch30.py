p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
i=s.index("tex('dip',");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("w.box(2.55,1.5,-3.36,1.1,.62,.05,[.5,.36,.2]);G('dip').quad([2.06,1.55,-3.32],[3.04,1.55,-3.32],[3.04,2.07,-3.32],[2.06,2.07,-3.32]);","")
i=s.index("{x:2.55,z:-3.3,y:1.8,r:2.1,l:()=>'Look at the diploma'");j=s.index("')},",i);s=s[:i]+s[j+4:]
r(", and the paper with his name on it */"," */")
assert 'diploma' not in s.lower() and "'dip'" not in s
open(p,'w').write(s)
