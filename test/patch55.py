p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
r("fam:0,tb:0,rip:0,","fam:0,tb:0,rip:0,jk:0,")
r("rip:S.rip};","rip:S.rip,jk:S.jk};")
r("const s=S.social,tier=s>=5?2:s>=3?1:0;m.known=1;","""/* the second time you talk to her, or the first time once you've got the job */
if(m===MP[1]&&!S.jk&&(m.known||S.ch2)){S.jk=m.known=1;await say(m.name,'Lock your door at night.');await say(m.name,RIPN+' always knocks first.');save();m.yaw=y0;m.stare=0;await back(.35);cut(0);cap('Who\\'s '+RIPN+'?',0,4);return}
const s=S.social,tier=s>=5?2:s>=3?1:0;m.known=1;""")
r("'Not in here. Too many ears.':m.t[tier])","'Not in here. Too many ears.':m===MP[1]&&S.jk&&!tier?'That\\'s all I\\'ll say about it.':m.t[tier])")
open(p,'w').write(s)
