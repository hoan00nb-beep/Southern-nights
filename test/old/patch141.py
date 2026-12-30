# the dialogue test copy: v99 -> /home/claude/gamedlg/index.html. Only stand-in lines change; none of Noah's.
s=open('/home/claude/game/index.html').read()
PAIRS=[
("You take them with you.","I take them with me."),
("You put the button on the desk.","I put the button on the desk."),
("You hold out the button.","I hold out the button."),
("You get down low behind the stones and wait.","I get down low behind the stones and wait."),
("There's a hole already dug. Something about it stops you. You dig another one.","There's a hole already dug. Something about it stops me. I dig another one."),
('"Oscar Laboux." You didn\'t put that there.','"Oscar Laboux." I didn\'t put that there.'),
("He writes it down for you.","He writes it down for me."),
("You hold out the bottle.","I hold out the bottle."),
("Four scratches, deep as your finger. They start higher up than you can reach.","Four scratches, deep as my finger. They start higher up than I can reach."),
("He left a gap at the bottom. You can see the whole south road from here.","He left a gap at the bottom. I can see the whole south road from here."),
("His whole head is wrapped up. He's watching you anyway. He's pointing at the wall.","His whole head is wrapped up. He's watching me anyway. He's pointing at the wall."),
("Your room is upstairs.","My room is upstairs."),
("The sheriff ran a medicine man out of town with that badge. Fella would've known all about your visage.","The sheriff ran a medicine man out of town with that badge. That fella would've known what a visage is."),
]
lit=lambda t:t.replace("\\","\\\\").replace("'","\\'")
for a,b in PAIRS:
    n=s.count(lit(a));assert n>=1,(n,a)
    s=s.replace(lit(a),lit(b));print(n,'|',a[:50])
s=s.replace("<title>Southern Nights</title>","<title>Southern Nights (dialogue test)</title>")
open('/home/claude/gamedlg/index.html','w').write(s);print('ok',len(s))
