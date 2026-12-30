# v105 (Noah): the doctor asks his favor right away the first time you talk to him; your door locks behind you the first night until you've slept
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("async function docTalk(){if(S.nm===1)return whoAre(kell);cut(1);const p=kell;","async function docTalk(){if(S.nm===1)return whoAre(kell);cut(1);const p=kell,first=!S.doc;")
rep("await say(p.name,'Well, you\\'re tired and you\\'re scared. So you\\'re healthy. No charge.')}","await say(p.name,'Well, you\\'re tired and you\\'re scared. So you\\'re healthy. No charge.');S.doc=1;await say(p.name,'Do me a kindness? Tell the fella in the corner of the saloon I need another case of the clear stuff. For the wounds.');save()}")
rep("if(S.hp===1&&!S.pot&&!S.hd&&S.doc&&await say(","if(S.hp===1&&!S.pot&&!S.hd&&!first&&await say(")
rep("if(S.doc&&S.cutr&&!S.hyde&&S.el<3&&await elixir(p))return;","if(!first&&S.cutr&&!S.hyde&&S.el<3&&await elixir(p))return;")
rep("if(!S.doc){S.doc=1;await say(p.name,'Do me a kindness? Tell the fella in the corner of the saloon I need another case of the clear stuff. For the wounds.');save();await back(.45);await say('','He seems like a good man. That\\'s what bothers me.')}","if(first){save();await back(.45);await say('','He seems like a good man. That\\'s what bothers me.')}")
# the door
rep("go('my',1.5,2.1,PI,S.slept?'':todo())","go('my',1.5,2.1,PI,S.slept?'':todo()).then(()=>{if(!S.slept&&scn==='my')setTimeout(()=>{if(scn==='my'&&!S.slept)A.lock()},500)})")
rep("my:[{x:1.5,z:2.95,r:1.5,l:()=>'Go out',f:()=>go('hall',-.2,-2,PI/2)","my:[{x:1.5,z:2.95,r:1.5,l:()=>'Go out',f:()=>!S.slept?(A.lock(),note('It locked behind me.')):go('hall',-.2,-2,PI/2)")
open(p,'w').write(s);print('p150 ok')
