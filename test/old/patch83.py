p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
r("#skip{font-size:17px!important;","#credits{background:#120708;overflow-y:auto;touch-action:pan-y}#credits h2{font-weight:400;font-size:22px;color:var(--tallow);margin:16px 0 4px}#credits p{margin:0 0 8px}#credits button{margin:16px 0 20px}#cred,#skip{font-size:17px!important;")
open(p,'w').write(s)
