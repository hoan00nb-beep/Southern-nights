# v1.25 (Noah, 30 Dec 15:35 voice, asked "Do the cabin and the barber's back room go live?": "Yes, go with both.")
# The two rooms themselves are patch169b (the cabin: chimney and hearth, the cot in a nook, the boarded window) and
# patch177 (the barber's back room, through the east wall). They were on the held line; now they are live.
# This patch only turns the version on the title screen over.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep('>Version 1.24</span>','>Version 1.25</span>')
open(p,'w').write(s);print('p209 ok',len(s))
