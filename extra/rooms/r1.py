from kit import *
s=Sheet('The Swallow: rough idea','A saloon with corners to hide in. Yellow = a door.',58,60,170)
s.poly([(0,3.5),(3.5,0),(11.5,0),(11.5,2),(17,2),(17,8),(12.5,8),(12.5,11),(11.3,12.6),(8.7,12.6),(7.5,11),(0,11)])
# card room, raised
s.poly([(12.5,2),(17,2),(17,8),(12.5,8)],fill=FLOOR2,outline=None);s.wall([(12.5,2),(12.5,4.4)],4,WOODD);s.wall([(12.5,6),(12.5,8)],4,WOODD);s.steps(12.0,4.4,12.5,6,2,True)
s.poly([(0,3.5),(3.5,0),(11.5,0),(11.5,2),(17,2),(17,8),(12.5,8),(12.5,11),(11.3,12.6),(8.7,12.6),(7.5,11),(0,11)],fill=None)
s.label(14.9,2.55,'card room, two steps up',16)
s.circ(14.9,5,1.0,GREEN,None);s.label(14.9,5,'your\ntable',15,'#fff5e0')
for a in(0.3,1.9,3.5,5.1):s.box(14.9+1.45*math.cos(a),5+1.45*math.sin(a),.5,.5,a,fill=WOODD)
# bar on the slant, mirror behind it
s.line([(.35,3.6),(3.6,.35)],fill='#b9c4c4',width=9);s.box(2.55,2.55,5.0,.75,-math.pi/4,fill=WOODD)
s.label(3.9,3.75,'the bar',16)
s.circ(4.75,1.55,.28,DARK);s.circ(1.5,4.85,.28,DARK)
# snug
s.wall([(0,7.9),(2.7,7.9),(2.7,9.3)],5);s.wall([(2.7,10.3),(2.7,11)],5);s.box(1.2,9.6,1.1,1.1,fill=WOODD);s.door((0,9.0),(0,10.2));s.label(1.35,8.35,'snug',15)
# tables in the hall
for x,z in[(5.4,5.6),(8.3,3.2),(8.6,8.3)]:s.circ(x,z,.8,GREEN)
s.box(5.4,4.5,.5,.5,fill=WOODD);s.box(6.6,5.9,.5,.5,.5,fill='#b99a6c')   # one chair tipped
# stove and bench
s.circ(10.6,5.6,.45,DARK);s.label(10.6,4.75,'stove',14);s.box(10.9,7.0,1.9,.55,fill=WOODD);s.label(10.9,7.75,'bench',14)
# piano bay
s.box(10.0,11.75,1.9,.8,fill=DARK,label='piano',fs=15)
# doors, pegs
s.door((3.4,11),(5.6,11));s.line([(6.0,10.9),(7.2,10.9)],fill=WOODD,width=6)
s.mark(1.3,1.3,'The bar runs on a slant across the corner, with a long cracked mirror behind it. Everybody at the bar shows in the glass but him.')
s.mark(5.3,.95,'His end of the bar. One clean ring on the wood where his glass sits. It never goes down.')
s.mark(.75,5.6,"Nobody's stool is at the dark end. Dried mud on the boards from the stool to the door.")
s.mark(1.6,10.55,'The man in the corner sits boxed in a little snug, out of sight of the bar. The cellar door is in there with him.')
s.mark(13.4,7.2,'You deal in a card room two steps up, behind a rail. As people go missing, their chairs get tipped against the tables.')
s.mark(11.9,6.2,'Hezekiah sleeps on a bench by the stove. There is loose straw under it before anybody knows why.')
s.mark(8.2,11.8,'The piano sits in a bay window by itself, so the keys going down are the first thing you see walking in.')
s.mark(6.6,10.2,"Hat pegs by the door. When somebody's gone, the hat stays.")
s.now(60,960)
s.finish('swallow.png')
