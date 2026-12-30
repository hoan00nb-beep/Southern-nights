# HELD (not live; waiting on his answer about the players this leaves with no way to finish): items 9 + 19.
# The "I'm done here" choice, the last night it led to, the "What shall we do now?" choice and the burial it ended in ("Thank you for your service") are cut:
# the choice, the scenes, the end card, the achievement, the journal line and the skip-menu entry.
# The bad ending (sold everyone) used to be reached through that same path; it now starts when you walk in on him having sold everyone. Its lines are unchanged.
# An old saved game that was already in the last night: if it can still quit or say his name it gets those choices; if not, the lights come back on and it is an ordinary game again.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 1. the choice at the judge's table
rep("const O=[S.conf?'All right':'Not yet',...(ready()?['I\\'m done here']:[]),...(canQuit()?['I quit']:[]),...nm,...SH],","const O=[S.conf?'All right':'Not yet',...(canQuit()?['I quit']:[]),...nm,...SH],")
rep("if(k==='I\\'m done here')return imDone();","")
# 2. walking in on him
rep("if(S.fin){ending(named,nm);return}","if(S.fin&&!proud()&&!canQuit()&&!nm.length){S.fin=S.fc=0;S.wo=0;save()}if(S.fin||proud()){ending(named,nm);return}")
# 3. what he says then
a=s.index("async function ending(named,nm){");b=s.index("/* by the ankle, through the gate */",a)
s=s[:a]+("async function ending(named,nm){const p=rider,q=(t,o)=>say(p.name,t,o);A.drone(.2,1);await q('That\\'s everybody.');await q('I wanted to thank you for your service.');await wait(.6);\n"
 "const pr=proud(),O=[...(pr&&(canQuit()||nm.length)?['Say nothing']:[]),...(canQuit()?['I quit']:[]),...nm];if(O.length){const k0=O[await say('','',O)];if(k0==='I quit')return quitting();if(nm.length&&k0===nm[0])return named()}\n"
 "if(pr)return proudEnd()}\n")+s[b:]
# 4. the last night itself
a=s.index("/* it only comes when you tell the judge you're done */");b=s.index("const SHV=mk(g=>",a);assert 'async function lastNight()' in s[a:b] and 'async function imDone()' in s[a:b] and b-a<1500,(b-a)
s=s[:a]+"const ready=()=>!S.fin&&S.od&&S.cutr&&(S.conf||S.sv>0)&&S.nm!==1&&(S.conf||!S.debt);\n"+s[b:]
# 5. the journal and the thought that sends you upstairs
rep("ready()?docOpen()||'He\\'s still waiting on me upstairs.':","ready()?docOpen()||(canQuit()||proud()||S.jn?'He\\'s still waiting on me upstairs.':'Nobody\\'s asking for me right now. That feels worse.'):")
rep("ready()?[heUC()+' is still waiting. When I\\'ve seen everybody I want to see, go tell him I\\'m done.','He\\'s still waiting on me upstairs.']:","proud()?['He\\'s still waiting on me upstairs.']:")
assert s.count('ready()')==1 and 'imDone' not in s and 'lastNight' not in s
# 6. the end card, the achievement, the skip-menu entry, the line at the grave
rep("end:['The end','He thanked you for your service.'],","")
rep("['end',3,'Thank You for Your Service','Ended up where he had it dug.',()=>AX.end],","")
rep("[30,'The normal ending'],","")
rep("await q(card==='end'?'I had it dug the day you rode in.':'You deserve this\\u2026 after all.');","await q('You deserve this\\u2026 after all.');")
assert "buried('end')" not in s
open(p,'w').write(s);print('p195 ok',len(s))
