# v106: Noah's rewrite of the hotel lady's two lines over the pennies, word for word from his list
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("await say(rec.name,'Don\\'t touch those.');await say(rec.name,'He can only count to 12.');","await say(rec.name,'The man staying in the far room left those for you.');await say(rec.name,'If you hear counting\\u2026 don\\'t open your door.');")
open(p,'w').write(s);print('p151 ok')
