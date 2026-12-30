# v1.18, part 2 (Noah: "do a sweep of the dialogue... stuff we can cut... rewrite [the AI's lines] in reference to what we've already written").
# Only Claude's stand-in lines are touched here. Noah's own lines are never changed in the game without him.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the judge
rep("'You\\'re on the wrong side of that bar, friend. Since you\\'re there. Pour me a drink?'","'You\\'re on the wrong side of that bar. Pour me a drink?'")
rep("'He works at the barber shop. Get a haircut. Ask him questions. Listen to how he answers.'","'He\\'s the barber. Get a haircut. Ask him questions.'")
rep("await q('I wanted to thank you for your service.');await q('You never once asked me what the names were for.');await wait(.6);","await q('I wanted to thank you for your service.');await wait(.6);")
# Oscar
rep("'Come in, come in. Have a seat and I\\'ll fix you right up.'","'Have a seat. I\\'ll fix you right up.'")
rep("'Just a trim? You\\'ve got nice thick hair. Tip your chin down for me.'","'Just a trim? Tip your chin down for me.'")
rep("'There you go. You look like a new man. No charge. It\\'s just nice to have the company.'","'There you go. No charge. It\\'s nice to have the company.'")
# the man in the corner
rep("'Don\\'t turn around. Don\\'t look at him. He\\'s staring right at us, so please, just leave me be.'","'Don\\'t turn around. He\\'s staring right at us.'")
# the deputy
rep("await q('He\\'ll sell it to you. He\\'ll sell anything.');","await q('He\\'ll sell anything.');")
rep("'Thank you. I never had any courage till you came along.'","'Thank you.'")
# Nobody, when he asks for help anywhere else: the same words Noah gave him at the cabin
rep("await say(n.name,'I need something to replace them. The faces. They don\\'t last long, and then I have to go find another one.');await tween(.4,t=>n.hp=.22*(1-t));await say(n.name,'I don\\'t want to do that anymore.');await say(n.name,'Maybe ask the doctor.');S.hp=1;S.debt=0;n.open=0;",
    "await say(n.name,'I\\'m cursed\\u2026 without new skin I\\'ll die.');await tween(.4,t=>n.hp=.22*(1-t));await say(n.name,'I hear there\\'s an elixir that can give a man a new face.');await say(n.name,'Maybe ask the doctor.');S.hp=1;S.debt=0;n.open=0;")
# Hezekiah: Noah's line from the fire, here too
rep("'But the one name you don\\'t want to know is his, upstairs. You know what he does to people who know it?'","'But here\\'s a name you don\\'t wanna know.'")
# Mr. Sly
rep("'Poking around. Looking in windows. Asking after folks who\\'ve got nothing to do with you.'","'Looking in windows. Asking after folks.'")
rep("'Thankfully, nobody\\'s seen him in a good long while.'","'Nobody\\'s seen him in a good long while.'")
open(p,'w').write(s);print('p166 ok',len(s))
