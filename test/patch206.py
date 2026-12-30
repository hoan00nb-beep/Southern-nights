# HELD (Noah, 30 Dec 06:11 voice: "For the I quit part, yes."): players who can't finish any other way.
# Before: a player who was "done" but had nobody saved and no name to say got bounced back into the town with nothing left to do.
# Now "I quit" opens for them too. Nobody is left to come to the gate, so he drags them on down the street and buries them
# (the card that already exists: "The end / Nobody tried to save you.").
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 1. no more bouncing the stranded player back out
rep("if(S.fin&&!proud()&&!canQuit()&&!nm.length){S.fin=S.fc=0;S.wo=0;save()}if(S.fin||proud()){ending(named,nm);return}",
    "if(S.fin||proud()){ending(named,nm);return}")
# 2. "I quit" is offered to anyone who isn't on the proud road (the proud road has its own way out)
rep("const pr=proud(),O=[...(pr&&(canQuit()||nm.length)?['Say nothing']:[]),...(canQuit()?['I quit']:[]),...nm];",
    "const pr=proud(),O=[...(pr&&(canQuit()||nm.length)?['Say nothing']:[]),...(canQuit()||!pr?['I quit']:[]),...nm];")
# 3. down the street: if nobody is left to come, there is nobody in the gate
rep("fade(0,1.1);await walkP(p,[[5,14.65],[9.3,14.6]],1.05);\n/* somebody's standing in the gate */",
    "fade(0,1.1);await walkP(p,[[5,14.65],[9.3,14.6]],1.05);\n"
    "/* nobody is left to come. He doesn't even slow down */if(!canQuit()){on=0;let o2=1,c2=0;tween(6,()=>{if(!o2)return;by();if(p.walk>.1&&(c2+=dtNow)>.62){c2=0;A.n(.5,.3,520,150);A.step(.4)}},t=>t);await walkP(p,[[12,14.7],[14.4,14.85]],1.05);o2=0;if(run!==me)return;return buried('lone')}\n"
    "/* somebody's standing in the gate */")
open(p,'w').write(s);print('p206 ok',len(s))
