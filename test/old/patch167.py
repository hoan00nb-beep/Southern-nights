# v1.19 candidate (Noah, 29 Dec 19:24: "Go ahead and start on the first thing you said" = the rest of the sweep:
# look-at notes, ending cards, achievements). Those were already tight. The one thing off was a handful of narration
# lines still saying "you" where the rest of your own thoughts say "I".
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("'You can\\'t see the bottom. It smells like a mouth.'","'I can\\'t see the bottom. It smells like a mouth.'")
rep("'The sheets are turned down for you. There\\'s a dent in the pillow, and it\\'s cold.'","'The sheets are turned down for me. There\\'s a dent in the pillow, and it\\'s cold.'")
rep("'You can\\'t make out a word he\\'s saying. They both want it.'","'I can\\'t make out a word he\\'s saying. They both want it.'")
rep("'You lean in close.'","'I lean in close.'")
rep("'You lose the angle and deal it straight.'","'I lose the angle and deal it straight.'")
rep("'You lose the angle and take whatever is on top.'","'I lose the angle and take whatever is on top.'")
rep("'You marked this deck, so you can see both hands.'","'I marked this deck, so I can see both hands.'")
rep("'That was the last of it. There\\'s another twenty in your boot.'","'That was the last of it. There\\'s another twenty in my boot.'")
rep("'They don\\'t scare. Now they\\'re watching your hands.'","'They don\\'t scare. Now they\\'re watching my hands.'")
rep("'They looked back before you were done.'","'They looked back before I was done.'")
# achievement names, a fresh look (Noah 19:29: "If you think they need changing, go ahead and change them"). Fourteen of 45.
for a,b in [("'Hired','Took the job","'A Good One at That','Took the job"),("'Haircut','Sat down","'Just a Trim','Sat down"),("'Still Here','Made it","'Thirteen Pennies','Made it"),
 ("'Lost Button','Took Oscar","'Lots of Fellas Wear White','Took Oscar"),("'Good Dog','Cut the","'A Drop of Blood','Cut the"),("'His Name','Found out","'A Name You Don\\'t Wanna Know','Found out"),
 ("'Behind the Bottles','Met","'Welcome to Mercy','Met"),("'Sheriff Dunn','Bought","'A Braver Man','Bought"),("'Same Man','Found out","'The Good Doctor','Found out"),
 ("'South of Mercy','Heard","'That Visage Has My Face','Heard"),("'Hezekiah','Said","'Name, Name, What\\'s My Name?','Said"),("'Informant','Sold","'Spilled Beans','Sold"),
 ("'Let Him Out','Gave","'No Good Deed','Gave"),("'Good Boy','Nobody could","'Just a Man','Nobody could")]:rep(a,b)
open(p,'w').write(s);print('p167 ok',len(s))
