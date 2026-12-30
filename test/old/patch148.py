# v104: the bed in the man upstairs' room is cold (Noah)
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("There\\'s a dent in the pillow, and it\\'s still warm.","There\\'s a dent in the pillow, and it\\'s cold.")
open(p,'w').write(s);print('p148 ok')
