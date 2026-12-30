p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
r("in the saloon. That\\'d get me out of here.'","in the saloon. Maybe that\\'ll buy me a couple drinks and a room at the hotel.'")
r("Has find the queen, five cheating minigames","Has five cheating minigames")
open(p,'w').write(s)
