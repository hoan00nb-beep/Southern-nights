p='/home/claude/game/index.html';s=open(p).read()
q=lambda t:t.replace("'","\\'")
def L(a,b,n=1):
    global s
    a,b="'"+q(a)+"'","'"+q(b)+"'"; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
G=[("Go back up when you're ready.","Nothing else down here for me."),
("Get inside the saloon.","I don't want to be out here when he gets closer."),
("Go talk to the man at the bar.","A hundred dollars, and now the man at the bar won't stop looking at me."),
("Go through the door behind his table.","That door behind his table is still open."),
("Get to $100. Dolores and Tully can teach you a few things.","I'm still short of a hundred. Dolores and Tully know some tricks I don't."),
("Sit down at the empty chair. You need $100.","There's an empty chair at that table. A hundred dollars would get me a long way from here."),
("Go back to the saloon. Look at Nobody's neck.","Nobody was always scratching at his neck."),
("Go out the south gate. The cabin is through the trees.","South, past the gate, he said. A cabin out in the trees."),
("He's upstairs at the hotel.","Upstairs at the hotel, he said. I already told him yes."),
("Get a haircut. Ask Oscar some questions.","I could use a haircut. Barbers like to talk."),
("Ask at the hotel desk about that button.","Somebody at this hotel has to know whose button this is."),
("Go see Oscar about his button.","Oscar's coat. I ought to give him his button back."),
("He left his razor on the counter in the shop.","What kind of barber leaves his razor on the counter?"),
("He went to sit with his dog. Beat him to the graveyard, and bring the pennies.","That dog is dead. He's going to the graveyard. And I've still got those pennies."),
("The judge wants to know what Oscar is. He's upstairs at the hotel.","The judge is going to want an answer. What do I tell him?"),
("The doctor's lamp is lit. His office is across from the undertaker's.","There's a light on across from the undertaker's. That place has been dark since I got here."),
("The doctor wants a case of the clear stuff. Ask the man in the corner of the saloon.","A whole case of the clear stuff. The man in the corner of the saloon has a lot of keys."),
("Nobody's asking for you right now. Look around.","Nobody's asking for me right now. That feels worse."),
("Take the stairs up.","It's always upstairs."),
("He's behind the door at the end of the hall.","He's behind the door at the end. I can hear him not moving."),
("Look at your door.","What happened to my door?"),
("Your room is the first door on the left.","First door on the left, she said."),
("Sit in the chair when you're ready.","That chair looks comfortable. He seems nice enough."),
("Talk to the doctor.","He looks like he's been waiting for somebody."),
("Talk to the man on the cot.","The man on the cot is awake."),
("Look at the board.","What's all that string for?"),
("Follow the path to the lit window.","There's a light on out there."),
("Get close to Nobody. Look at his neck.","Nobody keeps scratching at his neck."),
("Go through the door in the corner.","He left that door in the corner open."),
("Talk to the man in the corner.","The man in the corner has a lot of keys."),
("Somebody is humming behind the back wall. Look at the bottles.","Somebody's humming behind those bottles."),
("Brush your teeth.","I ought to brush my teeth."),("Check the bathroom curtain.","Did that curtain just move?"),("Go to sleep for the night.","I should get some sleep."),
("An empty chair. A deck of cards. $20 to your name.","An empty chair, a deck of cards, and twenty dollars to my name."),
("Behind you, the man on the cot is trying to sit up.","Something just moved on the cot behind me."),
("Go back to the saloon. Get close to Nobody. Look at his neck.","Then whose face is Nobody wearing?"),
("A cabin, south, past the gate.","South, past the gate. A cabin out in the trees."),
("Your room. Step over them.","I'd better step over them."),
("He has to count them. Move while he counts. Stop when he looks up.","He has to count them all. I can move while he's counting. Not when he looks up."),
("The barber is open now.","The barber's open now. I could use a haircut."),
("Down the street, somebody just lit the doctor's lamp.","There's a light on down the street now."),
("He left his razor on the counter.","He forgot his razor."),
("They don't trust you. Social 3 might loosen them up.","They don't trust me yet. Social 3 might loosen them up."),
("You'll remember that.","I'll remember that."),
("A hundred dollars. Go talk to the man at the bar.","A hundred dollars. The man at the bar is looking at me.")]
for a,b in G:L(a,b)
L("Get back to town.","I need to get back to town.",2)
L("It's late. You've got a room at the hotel.","It's getting late. At least the room's paid for.",2)
L("Something was at your door last night. Look out in the hall.","Something was at my door last night.",2)
s=s.replace("/* what to do next, in words. It shows","/* what's on your mind. A thought that points somewhere, never an order. It shows")
open(p,'w').write(s)
