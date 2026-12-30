# v1.22 (Noah, 30 Dec 06:02 voice, on Sly going quiet): "Keep it that way if it doesn't break anything in the game."
# It did break one thing: asking him about the judge's name first shut him up before "What about the doctor?" could be asked,
# and that question is the only thing that starts his death. So he only goes quiet after the doctor's window.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const hush=!!(S.aq.good||S.aq.mal);","const hush=!!S.aq.good;")
rep("(the doctor's window, or that name)","(the doctor's window)")
rep('>Version 1.21</span>','>Version 1.22</span>')
open(p,'w').write(s);print('p204 ok',len(s))
