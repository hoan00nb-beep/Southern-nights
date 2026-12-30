# v102: the dialogue sweep against the story notes. Only stand-in lines change in the game; Noah's own lines get suggestions in the list instead
p='/home/claude/game/index.html'
s=open(p).read()
lit=lambda t:t.replace("\\","\\\\").replace("'","\\'")
PAIRS=[
# his thoughts are "I", the way Noah writes them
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
# everybody keeps to themselves: she knows something's up, and she's only passing on what folks say
("When you find out who a rougarou is, you don't say it. Not to me. Not to the law. Not to that man upstairs.","Whatever you think you know about him, you don't say it. Not to me. Not to the law. Not to that man upstairs."),
("Not for a year and a day. It comes for whoever says it.","A year and a day, folks say. It comes for whoever tells."),
# everyone here came here to hide
("Everybody in Mercy is sitting on something they'd rather keep. Bring me what it is and I'll pay you for it.","Everybody in Mercy came here to hide something. Bring me what it is and I'll pay you for it."),
]
for a,b in PAIRS:
    n=s.count(lit(a));assert n>=1,(n,a);s=s.replace(lit(a),lit(b))
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# what the names were for
rep(r"await q('You never once asked me what the names were for.');",r"await q('You never once asked me what the names were for.');await wait(.6);await q('They weren\'t for anything. I like to know a man before I bury him.');")
# a bar with nobody behind it
rep(r"{x:0,z:-3.5,r:1.8,l:()=>'Look at his stool'",r"{x:1.6,z:-3.6,r:1.4,l:()=>'Look behind the bar',on:()=>pl.z>-4,f:()=>note('Nobody back there. I\'d just as soon keep it that way.')},{x:0,z:-3.5,r:1.8,l:()=>'Look at his stool'")
open(p,'w').write(s);print('p146 ok')
