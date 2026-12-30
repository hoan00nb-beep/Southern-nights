from kit import *
# ---------------- UNDERTAKER ----------------
s=Sheet("The undertaker's: rough idea",'The shop on the left, what is under it on the right (rings with low gaps you crouch through, so he can never trap you). Yellow = a door.',62,60,200)
s.label(5,-.8,'THE SHOP',20,bold=True);s.label(13.2,-.8,'UNDER THE SHOP',20,bold=True)
P=[(0,0),(10,0),(8,8),(2,8)];s.poly(P)
s.door((4.2,8),(5.8,8));s.label(5,8.55,'street',14);s.door((3.6,0),(5.2,0));s.label(4.4,-.3,'graveyard',14)
for i in range(5):
    t=i/4;x=1.0+t*1.55;z=1.3+t*5.5;s.box(x,z,1.5,.55,math.atan2(8,2)-math.pi/2+math.pi/2,fill=DARK if i!=2 else '#6a5546')
s.box(5.6,4.6,4.6,.7,fill=WOODD,label='counter',fs=14)
s.box(6.4,1.7,2.4,.9,.15,fill='#b99a6c',label='not finished',fs=13,lc=INK)
s.box(8.3,3.2,.9,.9,fill='#1d1512');s.label(8.3,3.2,'hatch',12,'#fff5e0')
s.circ(7.6,6.6,.3,DARK);s.circ(6.9,7.2,.15,'#efe9da')
s.mark(2.4,2.0,'The room is a wedge: narrow at the street, wide at the back. Finished coffins stand upright along one wall like a row of doors. One lid is not all the way shut.')
s.mark(6.6,2.75,'On the trestles, the one he is still building. It is about your size.')
s.mark(8.9,2.3,'The hatch and the ladder are behind the counter, so you have to walk round him to get to it.')
s.mark(5.6,.6,'A back door straight into the graveyard, and a rut worn in the floor from the trestles to it.')
s.mark(7.9,7.25,"A saucer of milk by the stove. The cat will come this far and never down the ladder.")
# the cellar: a snail shell
cx,cz=13.0,4.2;R=3.6
X,Y=s.p(cx,cz);s.d.ellipse([X-R*s.S,Y-R*s.S,X+R*s.S,Y+R*s.S],fill='#6f5d4c',outline=INK,width=7)
import math as m
def ring(r,gaps,w=9):
    # an arc of shelves at radius r with openings (in degrees) where a shelf has come down
    segs=[];a0=None
    for deg in range(0,361,2):
        open_=any(abs(((deg-g+180)%360)-180)<h for g,h in gaps)
        if not open_ and a0 is None:a0=deg
        if (open_ or deg==360) and a0 is not None:
            P=[s.p(cx+r*m.cos(m.radians(q)),cz+r*m.sin(m.radians(q))) for q in range(a0,deg+1,2)]
            if len(P)>1:s.d.line(P,fill='#2a1f19',width=w,joint='curve')
            a0=None
ring(2.75,[(200,13),(20,13)]);ring(1.95,[(110,16),(290,16)]);ring(1.15,[(200,22),(20,22)])
s.box(cx,cz,.55,.55,fill=GOLD,outline=INK);s.label(cx,cz+.75,'his jar',13,'#fff5e0')
s.box(cx+R-.75,cz-.2,.7,.7,fill='#1d1512');s.label(cx+R-.75,cz+.6,'ladder',12,'#fff5e0')
s.mark(cx-1.9,cz-2.6,'Down below, the shelves stand in rings, one inside the next, like a snail shell. There is never a long straight line to see down.')
s.mark(cx+.9,cz-.9,"The doctor's jar is at the very middle. You pass every other jar to get to it. Teeth. Fingers. Names.")
s.mark(cx-2.9,cz+1.2,'Every ring has two gaps. One is open. The other is low, where a shelf has come down: you crouch and go under. He is too tall, so he has to walk round to the open one. He can\'t trap you. You just can\'t see which way he went.')
s.now(60,985)
s.finish('undertaker.png')

# ---------------- CABIN ----------------
s=Sheet('The cabin in the woods: rough idea',"It is his house. Everything in it is his but the stool. Yellow = a door.",98,90,150)
P=[(0,1.5),(9,1.5),(9,4),(7.6,4),(7.6,6),(0,6)];s.poly(P)
s.poly([(0,6),(6,6),(6,7.25),(0,7.25)],fill='#c9b690',outline=INK,width=3);s.label(4.6,6.75,'porch',15)
s.poly([(6,1.5),(9,1.5),(9,4),(6,4)],fill=FLOOR2,outline=None);s.poly(P,fill=None)
s.dash((6,1.6),(6,3.95),RED,5,10)
s.wall([(6,4),(7.6,4)],5);s.wall([(6,4),(6,4.5)],5);s.wall([(6,5.4),(6,6)],5);s.door((6,4.5),(6,5.4));s.label(6.85,5.0,'closet',14)
s.box(7.6,2.5,2.5,1.0,fill='#9c8f7a',label='cot',fs=15,lc=INK)
s.box(.45,3.7,.9,1.7,fill=GREY,label='',fs=12);s.label(.45,3.7,'chim-\nney',12)
s.circ(5.35,2.8,.24,WOODD);s.circ(5.2,3.75,.2,'#6f7f86')
s.box(6.35,3.5,.42,.3,.25,fill='#c8c2b0')
s.box(2.7,3.2,1.3,.9,fill=WOODD,label='table',fs=13)
s.line([(2.0,1.52),(3.2,1.52)],fill='#b9c4c4',width=9)
s.door((2.4,6),(3.4,6));s.dash((2.9,5.9),(5.1,3.1),MUD,5,12)
s.box(1.0,6.65,.6,.6,.3,fill=WOODD)
s.mark(6.9,1.95,'The cot is in an alcove behind a hung blanket. Walking in, you hear him breathing before you can see him.')
s.mark(4.75,2.3,"Nobody's stool, a water bucket and two tin cups. Those are the only things in the house that are his.")
s.mark(3.55,3.9,'On the table: a pencil stub and a stack of torn paper. Every note the bandaged man has ever written is still there.')
s.mark(6.55,5.6,'The closet is locked. A red sleeve is shut in the door.')
s.mark(6.75,3.2,'The tin lies open at the foot of the cot.')
s.mark(1.3,2.9,'A stone chimney in the corner. Good boots by the fire, a razor strop, a cane hook on the wall with no cane on it.')
s.mark(2.6,2.0,'The window is boarded, with one gap. A strip of light lies across the floor and the dust hangs in it.')
s.mark(2.0,6.65,'One rocking chair on the porch, facing the trail. A boot scraper caked with mud.')
s.mark(4.0,5.0,"A track of dried mud from the door to the stool. He walks the same line every night.")
s.now(90,960)
s.finish('cabin.png')

# ---------------- SWAMP ----------------
s=Sheet('The swamp: rough idea','More to find on the way to the water. North is up.',47,40,150,W=1760)
s.poly([(0,0),(22.5,0),(22.5,17),(0,17)],fill='#b7ab84',outline=INK,width=3)
W_=[(2,5.5),(4,2.6),(8,1.6),(12.5,2.2),(15.2,4.2),(16.3,7.2),(15.6,10.6),(13,13.3),(9,14.4),(5,13.2),(2.4,10.2)]
s.poly([(x*1.07-.6,z*1.07-.5) for x,z in W_],fill=MUD,outline=None);s.poly(W_,fill=WATER,outline='#4f6058',width=3)
s.poly([(6.3,5.6),(8.4,4.9),(10.3,5.9),(10.6,8.2),(8.9,9.7),(6.7,9.2),(5.8,7.4)],fill='#55706a',outline=None);s.label(8.3,7.3,'deep',15,'#e9dcc3')
# trail and boardwalk
s.d.line([s.p(22.5,9.2),s.p(19.5,9.0),s.p(17.6,8.6)],fill='#d2b58c',width=26);s.label(20.6,9.95,'trail from town',15)
for i in range(9):
    x=17.4-i*.62
    if i in(5,7):continue
    s.box(x,8.45-.06*i,.5,1.2,.05,fill=WOODD)
s.circ(12.0,7.9,.14,DARK);s.line([(12.0,7.9),(12.0,7.2),(12.45,7.2)],width=4)
s.box(10.7,10.4,1.9,.75,.5,fill='#5b4a3d');s.label(10.7,11.35,'boat',13,'#e9dcc3')
# trestle posts
for i in range(9):s.circ(5.2+i*1.25,3.3+i*1.18,.17,DARK)
s.dash((4.4,2.6),(16.3,13.8),'#3b302b',2,26)
# the island and the roots
s.circ(4.3,9.4,1.25,'#9a9068');s.circ(4.3,9.4,.28,'#e08a3a');s.label(4.3,11.05,"his fire",14)
for x,z in[(2.2,12.3),(2.9,11.4),(3.5,10.7)]:s.circ(x,z,.22,GREY)
# cypress
for x,z in[(3.2,4.2),(6.2,2.6),(10.4,3.0),(14.2,5.4),(14.9,9.3),(12.6,12.4),(7.3,13.5),(18.2,6.2),(19.3,12.2),(1.3,7.4),(17.4,3.1),(16.9,13.6)]:s.circ(x,z,.45,'#4f5f43')
for x,z in[(16.2,9.6),(16.0,8.0),(15.2,11.7),(13.9,13.2)]:
    for k in range(4):s.line([(x+k*.16,z),(x+k*.16+.05,z-.55)],fill='#5d6a3c',width=3)
s.mark(18.6,8.1,'The trail ends in a split-log walk half sunk in the mud. Two of the boards are gone.')
s.mark(12.9,6.7,"Her husband's dock. A post at the end with an empty hook, where the lantern hung.")
s.mark(12.2,10.9,'His rowboat, sunk just off the end of the dock with the oars still in it.')
s.mark(8.3,6.2,'The deep water, where she comes up. It is the only part with no reeds and no reflection.')
s.mark(9.3,5.9+1.9-4.2,'A line of rotten posts straight across the water. This is where the railroad was going. Seven men went in the ground laying it.')
s.mark(5.6,8.5,"Hezekiah's fire is on a hump of ground out in the water. Little boot prints all round it, and a pile of straw.")
s.mark(1.7,11.2,'You get to him over tree roots and stones round the back, not through the water.')
s.mark(15.5,6.6,'Cypress knees and hanging moss close in on both sides, so you lose sight of the trail behind you.')
s.finish('swamp.png',x=1130,y=150)
