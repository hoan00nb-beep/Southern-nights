p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
R="say(rider.name,'"
# ===== Noah's lines for the judge
r(R+"There you are.');const a=rider.yaw",R+"Going somewhere?');const a=rider.yaw")
r(R+"Excuse me.')",R+"Pardon.')")
r("'A hundred dollars. All of it other people\\'s.'","'A con man. A good one at that.'")
r("'Meet me at the hotel. Upstairs. It\\'s open now.'","'Meet me at the hotel. Upstairs. I\\'ll be in the room at the end of the hall.'")
r("'You came. Shut the door.'","'Excellent. Come in. Lock the door.'")
r("'He\\'s suspected of being a rougarou.'","'I believe there is something curious about him.'")
i=s.index("'You have a question.',o),k=o[i];if(/rougarou/.test(k))")
r("'You have a question.',o),k=o[i];if(/rougarou/.test(k))","'You have a question.',o),k=o[i];if(/Curious/.test(k))")
j=s.index("const",i-400);L0=s.rfind('\n',0,i);seg=s[L0-900:L0]
assert seg.count("'What\\'s a rougarou?'")==1
s=s[:L0-900]+seg.replace("'What\\'s a rougarou?'","'Curious?'")+s[L0:]
r("await say(rider.name,'A man, most days. Some nights he\\'s something with a mouth on it. It wears a friendly face, and it eats whoever lets it in.');await say(rider.name,'Can you imagine.');",
"await say(rider.name,'Curious, yes. There\\'s a beast in this swamp that changes at night. His face like a wolf, with clawlike hands.');await say(rider.name,'Folks down here call it a rougarou.');await say(rider.name,'Just as I think I\\'ve got his scent, I find nothing but a broken man and no beast.');")
r("'You\\'ve got dirt on your knees.'","'You look like you\\'ve seen a true beast.'")
r("'You saw it. So say it. What is he?'","'You saw something. So say it. What is he?'")
r("There was something in that man, and you let it out on the ground.'","There was something in that man, and you let it out.'")
r("'There\\'ll be another one. There\\'s always another one.'","'A man wears another man\\'s skin. Find out who it is.'")
r("'I know. I heard it stop.'","'I know. I heard it.'")
r("'I wanted him walking.'","'I wanted him alive!'")
r("'The next one, you bring me whole.'","'The next one, you bring to me.'")
# he does the counting. He's only messing with you
r("await say(p.name,'Count for me.');await say('','One. Two.","await say(p.name,'Count with me.');await say(p.name,'One. Two.")
r("await wait(.7);await say('','One.');await tween(.9,t=>{S.cl=1-t;","await wait(.7);await tween(.9,t=>{S.cl=1-t;")
r("S.cl=0;await say(p.name,'There you are.');if(run===me)","S.cl=0;await wait(.4);await say(p.name,'And again.');if(run===me)")
r("'That\\'s one.'","'Skin-walking demon.'")
r("['Nobody','Not yet'])!==0)","['Nobody','I need more time'])!==0)")
r("await q('Then go on outside.')","await q('Then go.')")
# ===== Noah's lines for Oscar, and Cobb backs them up
r("'It was Mrs. Pell\\'s cat. I say it was the razor. Nobody wants a shave from a man who lost to a cat.'","'It was my razor... but I say it was the cat. No one wants a shave from a man cut with his own razor.'")
r("'Sweep. Eat beans. Read the same four books. I might be the dullest man you ever paid.'","'Eat, read the same four books, sleep. I\\'m not much for going out...'")
r("Tells everybody it was the razor.'","Tells everybody it was the cat.'")
r("'Razor cuts run straight. I saw that hand unwrapped. Something bit him.'","'I saw that hand unwrapped. Something bit him, and it wasn\\'t any cat.'")
r("'Something bit his hand. It wasn\\'t the razor.'","'Something bit his hand. It wasn\\'t any cat.'")
# ===== the judge's second job. You can't answer it. He only gets Nobody at the gate
r("const O=['All right',...(ready()","const O=[S.conf?'All right':'Not yet',...(ready()")
r("k=O[await say(rider.name,'I\\'ll send for you.',O)]","k=O[await say(rider.name,S.conf?'I\\'ll send for you.':'Did you find him?',O)]")
r("if(k!=='All right')await shop()","if(k!==O[0])await shop()")
r("ready()?['The judge said he\\'d send for me. When I\\'ve seen everybody I want to see, go tell him I\\'m done.','The judge never did send for me.']:null]",
"ready()?['The judge is still waiting upstairs. When I\\'ve seen everybody I want to see, go tell him I\\'m done.','The judge is still waiting on me.']:S.od&&!S.conf&&!S.sv?[S.cab?'The judge wants to know who\\'s wearing another man\\'s skin. It\\'s Nobody. I haven\\'t told him.':'The judge says somebody in town is wearing another man\\'s skin. He wants me to find out who.','Somebody in this town is wearing another man\\'s skin.']:null]")
r("'The judge never did send for me.'","'The judge is still waiting on me.'")
r("'He said he\\'d send for me.'","'The judge is waiting on me.'")
open(p,'w').write(s)
