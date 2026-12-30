p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ================= the bodies and the tin. Whichever one you see second, you put it together
r("await say('','They\\'re from the clearing.');S.quiet=0}","await say('','They\\'re from the clearing.');await say('','It was him.');S.quiet=0}")
r("cut(0);if(!n&&S.fam!==15)cap('Who keeps one shoe?',0,4)}","cut(0);if(S.fam===15)cap('He killed that whole family. He\\'s been lying here with their things under his bed.',0,6);else if(!n)cap('Who keeps one shoe?',0,4)}")
r("if(S.tb){A.s('sting',.5);await say('','I\\'ve seen what\\'s missing. It\\'s in his tin.')}\nif(run!==me)return;","if(S.tb){A.s('sting',.5);await say('','I\\'ve seen all of it. The watch, the ring, the ribbon and the shoe.');await say('','They\\'re in the tin under that man\\'s cot.');await say('','It was him.')}\nif(run!==me)return;")
r("if(!S.tb)cap('Somebody took a little something from every one of them.',0,5)}\n/* what's under","cap(S.tb?'That man in the bandages killed this whole family.':'Somebody took a little something from every one of them.',0,6)}\n/* what's under")
r("S.fam===15?S.tb?['That family\\'s things are in a tin under his cot. The watch, the ring, the ribbon and the shoe.'+(S.pot===2?'':' And he hasn\\'t got a face.'),'Those things in his tin came from the clearing.']","S.fam===15?S.tb?['The bandaged man killed that family in the woods. Their things are in the tin under his cot. He hasn\\'t got a face, so nobody knows who he is.','That man in the cabin killed all of them.']")
r("S.cab&&S.pot===1&&!S.sv?['The bandaged man in the cabin hasn\\'t got a face, and this bottle would give him one. There\\'s only enough for one person.'","S.cab&&S.pot===1&&!S.sv?['The bandaged man in the cabin hasn\\'t got a face, and this bottle would give him one. There\\'s only enough for one person.'+(S.fam===15&&S.tb?' He killed that whole family.':'')")
r("one shoe/.test(t)?'jack'","one shoe|family|bandages/.test(t)?'jack'")
open(p,'w').write(s)
