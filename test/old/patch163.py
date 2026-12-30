# v1.16 (Noah, 29 Dec: "all my rewrites need to go in"): every line he rewrote by hand in the dialogue list that the game
# did not have yet - the judge's. Word for word; only spelling touched (barber's, Foul, I'm, stray full stops).
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
L=[
# the button, and asking what Oscar is before you've seen it
(r"'It looks like it came off the barber\'s coat.'",r"'A button from a barber\'s coat.'"),
(r"'He\'ll be wanting it back.'",r"'He\'ll want it back.'"),
(r"'Did you see it?'",r"'What did you see?'"),
(r"'Then you\'re guessing. I\'ve got no use for a guess.'",r"'Where\'s your proof? I\'ve got no time for rumors.'"),
(r"'Go and look at him in the dark. Then come say it to me.'",r"'Find out what he\'s up to. Then come back.'"),
# reporting back about Oscar
(r"'Is he.'",r"'Just a man is he?'"),
(r"'Just a man, then. I\'ve got no use for one of those.'",r"'What use do I have with a simple barber?'"),
(r"'You did the job. I pay for a job.'",r"'Your information wasn\'t worth the coin.'"),
(r"'I know. I heard it.'",r"'I saw.'"),
(r"'I wanted him alive!'",r"'Foul beast.'"),
(r"'The next one, you bring to me.'",r"'I want this next one for myself\u2026'"),
(r"'A man wears another man\'s skin. Find out who it is.'",r"'I\'m looking for a man who wears other men like clothes. But I\'ve lost track of him. Find out why.'"),
(r"'Go talk to the deputy. He\'s seen something.'",r"'Go talk to the deputy. He might know something.'"),
# if you say what Oscar is
(r"'Did he tell you how long you had to wait?'",r"'You don\'t listen very well.'"),
(r"'It\'s been about an hour.'",r"'You found out an hour ago\u2026'"),
# what he sells
(r"'People leave things behind.'",r"'People tend to leave things behind.'"),
(r"'He came a long way to meet me.'",r"'He rode such a long way to meet me.'"),
(r"'He stopped paying. Then he stopped coming out.'",r"'His bill has run up. He\'s due for a check in.'"),
(r"'She hung it on her dock every night. She won\'t be needing it.'",r"'It\'s low on oil anyway.'"),
# Nobody at his door, and you without a name
(r"'Step aside.'",r"'Out of my way!'"),
(r"'You gave it to the little fella in the hat.'",r"'You gave it to the little gnome in the hat.'"),
(r"'Then there\'s nobody to miss.'",r"'Then no one will miss you will they?'"),
(r"await q('Are you?');",r"await q('Done?');"),
]
for a,b in L:rep(a,b,2 if 'stopped paying' in a else 1)
# the last night: you ask, and he answers
rep(r"await wait(.6);await q('They weren\'t for anything. I like to know a man before I bury him.');"+"\n"+r"const O=['What happens now?',...(canQuit()?['I quit']:[]),...nm],k0=O[await q('There\'s only one left in the ledger.',O)];if(k0==='I quit')return quitting();if(nm.length&&k0===nm[0])return named();"+"\n"+r"if(proud())return proudEnd();await grab();await buried('end')}",
r"await wait(.6);"+"\n"+r"const O=['What shall we do now?',...(canQuit()?['I quit']:[]),...nm],k0=O[await say('','',O)];if(k0==='I quit')return quitting();if(nm.length&&k0===nm[0])return named();"+"\n"+r"if(proud())return proudEnd();await q('Then your usefulness has run its course.');await grab();await buried('end')}")
# at the grave, when only one of them came for you
rep(r"await q('I had it dug the day you rode in.');",r"await q(card==='end'?'I had it dug the day you rode in.':'You deserve this\u2026 after all.');")
open(p,'w').write(s);print('p163 ok',len(s))
