# v101: the old headstone scene (confront the doctor, he admits who he is) is cut. It was switched off and nothing could reach it
p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index("/* you say it, and he stops doing the voice */");j=s.index("/* reading the stones. Nobody points at any of them */")
assert s[i:j].count('async function unmask(){')==1 and s[i:j].count('function ')==1,s[i:j].count('function ')
s=s[:i]+s[j:]
rep("const p=kell,ready=REVEAL&&S.cutr&&S.stone&&!S.hyde;","const p=kell;")
rep(r"const o=[...(ready?['I saw your headstone']:[]),...L.map(([q])=>q[0]),'Thanks, Doc']","const o=[...L.map(([q])=>q[0]),'Thanks, Doc']")
rep("if(/headstone/.test(k)){unmask();return}","")
rep(r"await say(p.name,S.hyde?'There you are. How\'s that throat?':pick([","await say(p.name,pick([")
rep("if(!REVEAL)S.hyde=S.stone=S.tip=0;","S.hyde=S.stone=S.tip=0;")
i=s.index("/* nobody finds out who he is yet.");j=s.index("const REVEAL=0,PLUM=");s=s[:i]+"const PLUM="+s[j+len("const REVEAL=0,PLUM="):]
assert 'REVEAL' not in s[600000:] and 'unmask' not in s[600000:]
# Mrs. Pell, the next time you talk to her after somebody you sold is gone (Noah's line)
rep("if(await slSecret(m,slK(m))){m.yaw=y0;m.stare=0;await back(.35);cut(0);return}","if(m===MP[1]&&S.sq&&!S.sq.pb&&SLO.some(k=>k!=='pell'&&slGone(k))){S.sq.pb=1;m.known=1;await say(m.name,'Someone spilled their beans... I hope it wasn\\'t you.');save();m.yaw=y0;m.stare=0;await back(.35);cut(0);return}\nif(await slSecret(m,slK(m))){m.yaw=y0;m.stare=0;await back(.35);cut(0);return}")
open(p,'w').write(s);print('p143 ok')
