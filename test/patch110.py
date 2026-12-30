p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
# you saw the hat. Nobody has to say it
r("['The doctor put on Mr. Sly\\'s hat. Go down in the cellar and ask Mr. Sly about him.','That was Mr. Sly\\'s hat. Maybe he knows what the doctor\\'s up to.']","['I looked in on the doctor. Go down in the cellar and ask Mr. Sly about him.','Mr. Sly hears about everything. Maybe he knows what the doctor\\'s up to.']")
# and leave it quiet for a while after
r("cut(0);cap('Looks like the doctor\\'s busy.',0,5)}","cut(0);cap('Looks like the doctor\\'s busy.',0,5);gW=goalNow();gN=32}")
open(p,'w').write(s)
