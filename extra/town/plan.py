# Rough draft: Mercy now (to scale, from the game's own numbers) beside a more spread-out, Western main-street layout. A picture only; the game is not changed.
from PIL import Image,ImageDraw,ImageFont
import math
S=13;F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n);FB=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
W,H=1760,1290;im=Image.new('RGB',(W,H),'#e9dcc3');d=ImageDraw.Draw(im)
OLD='#8a4a38';NEW='#9b958a';DIRT='#d2b58c';INK='#2c211a';YARD='#c9c0a4'
class Pan:
    def __init__(s,ox,oy,x0,z0,x1,z1):s.ox,s.oy,s.x0,s.z0,s.x1,s.z1=ox,oy,x0,z0,x1,z1;d.rectangle([ox,oy,ox+(x1-x0)*S,oy+(z1-z0)*S],fill='#dccdae',outline=INK,width=2)
    def p(s,x,z):return(s.ox+(x-s.x0)*S,s.oy+(z-s.z0)*S)
    def poly(s,pts,**k):d.polygon([s.p(*q) for q in pts],**k)
    def box(s,cx,cz,w,dp,a=0,fill=OLD,label=None,sub=None,fs=19,front=True):
        c,n=math.cos(a),math.sin(a);P=[(cx+x*c-z*n,cz+x*n+z*c) for x,z in[(-w/2,-dp/2),(w/2,-dp/2),(w/2,dp/2),(-w/2,dp/2)]];s.poly(P,fill=fill,outline=INK)
        if front:d.line([s.p(*P[2]),s.p(*P[3])],fill='#f3d27a',width=5)     # the side with the door
        if label:
            x,y=s.p(cx,cz);f=FB(fs);tw=d.textlength(label,font=f);d.text((x-tw/2,y-fs*.62-(9 if sub else 0)),label,font=f,fill='#fff5e0' if fill==OLD else INK)
            if sub:f2=F(14);tw=d.textlength(sub,font=f2);d.text((x-tw/2,y+6),sub,font=f2,fill='#fff5e0' if fill==OLD else INK)
    def road(s,pts,w):
        for a,b in zip(pts,pts[1:]):d.line([s.p(*a),s.p(*b)],fill=DIRT,width=int(w*S))
        for q in pts:x,y=s.p(*q);r=w*S/2;d.ellipse([x-r,y-r,x+r,y+r],fill=DIRT)
    def line(s,pts,fill=INK,width=2):d.line([s.p(*q) for q in pts],fill=fill,width=width)
    def fence(s,pts):
        s.line(pts,'#5a4332',3)
    def tracks(s,z,xa,xb):
        for e in(-.6,.6):s.line([(xa,z+e),(xb,z+e)],'#3b302b',3)
        x=xa
        while x<xb:s.line([(x,z-1),(x,z+1)],'#6b5444',2);x+=1.4
    def dot(s,x,z,r,fill,label=None,dx=10,dy=-10,fs=16):
        X,Y=s.p(x,z);d.ellipse([X-r,Y-r,X+r,Y+r],fill=fill,outline=INK)
        if label:d.text((X+dx,Y+dy),label,font=F(fs),fill=INK)
    def text(s,x,z,t,fs=16,bold=False,fill=INK):X,Y=s.p(x,z);d.text((X,Y),t,font=(FB if bold else F)(fs),fill=fill)
# ---------------- NOW ----------------
A=Pan(40,150,-27,-24,27,31)
A.poly([(-13.5,-13.8),(13.5,-13.8),(13.5,17),(-13.5,17)],fill=DIRT)
A.road([(0,17),(0,30)],6)
A.box(0,-17.5,14,7,0,label='The Swallow');A.box(-17,-3,7.4,7,-math.pi/2,label='Barber');A.box(17,-3,10,7,math.pi/2,label='Hotel')
A.box(-17,8.5,7,7,-math.pi/2,label='Doctor');A.box(17,9,7,7,math.pi/2,label='Undertaker',fs=16)
A.fence([(-13.5,-13.8),(-7,-13.8)]);A.fence([(7,-13.8),(13.5,-13.8)]);A.fence([(-13.5,-13.8),(-13.5,-6.6)]);A.fence([(13.5,-13.8),(13.5,-8)]);A.fence([(-13.5,.6),(-13.5,5)]);A.fence([(13.5,2),(13.5,5.5)]);A.fence([(-13.5,17),(-3,17)]);A.fence([(3,17),(13.5,17)]);A.fence([(-13.5,12),(-13.5,17)])
A.poly([(13.5,12.6),(23,12.6),(23,19.4),(13.5,19.4)],fill=YARD,outline='#5a4332');A.text(14.2,14.6,'graveyard',15)
A.poly([(-23.9,4.6),(-20.5,4.6),(-20.5,14),(-23.9,14)],fill=YARD,outline='#5a4332')
A.dot(6.8,7.5,9,'#8d8478','well');A.dot(-8.8,13.4,6,'#3b2a22','dead tree',8,2);A.dot(10.3,-21.5,10,'#6e5a4c','water tower',-48,-34)
A.line([(-3,17),(3,17)],'#7a1410',6);A.text(-6.5,18,'MERCY sign',15,True,'#7a1410');A.tracks(22,-27,27);A.text(-26,23.6,'railroad',15)
A.text(-26,27.5,'to the swamp',15);A.text(8,27.5,'to the woods and the cabin',15)
# ---------------- IDEA ----------------
BG='#e9dcc3';d.rectangle([0,150+55*S+2,760,H],fill=BG);d.rectangle([40+54*S+2,0,799,H],fill=BG)
B=Pan(800,150,-36,-56,36,31)
B.road([(0,31),(0,14),(0,-17),(6,-27),(24,-47),(30,-56)],11);B.road([(0,-19),(-9,-22)],15);B.road([(-5,-6),(-36,-8)],5);B.road([(5,2),(16,2)],4)
# west side, south to north
B.box(-9,7,7,7,-math.pi/2,label='Doctor');B.poly([(-22,2),(-12.5,2),(-12.5,12),(-22,12)],fill=YARD,outline='#5a4332');B.text(-21.5,5.5,"doctor's\nback yard",14)
B.box(-9,-1.5,6,6.5,-math.pi/2,fill=NEW,label='Sheriff',sub='locked',fs=16);B.box(-9.5,-13,8,7.5,-math.pi/2,fill=NEW,label='Store',sub='boarded up',fs=16)
# east side
B.box(9,9,7,7,math.pi/2,label='Undertaker',fs=15);B.poly([(13,-1),(27,-1),(27,13.5),(13,13.5),(13,5),(13,2)],fill=YARD,outline='#5a4332');B.text(16,9.5,'graveyard,\nbehind him',15)
B.box(9.2,-4.5,7.4,7,math.pi/2,label='Barber');B.box(10.5,-17,10,7,math.pi/2+.25,label='Hotel')
# the bend
B.box(-6,-33,14,7,-.38,label='The Swallow',sub='faces down the street')
B.dot(-4,-21,9,'#8d8478','well',-14,12);B.dot(-12,-17.5,6,'#3b2a22','dead tree',-88,-24)
B.box(27,-38,9,8,math.pi/2+.82,fill=NEW,label='Livery',sub='boarded up',fs=16);B.poly([(7,-45),(17,-52),(12,-56),(3,-50)],fill=YARD,outline='#5a4332');B.text(5.5,-52.5,'corral',15)
B.box(-10,18.2,9,3.4,0,fill=NEW,label='Depot',fs=15,front=False);B.dot(8,26,10,'#6e5a4c','water tower',12,-6)
B.line([(-3,14),(3,14)],'#7a1410',6);B.text(3.6,12.6,'MERCY sign',15,True,'#7a1410');B.tracks(22,-36,36);B.text(-35,23.6,'railroad',15)
B.text(-35,27.5,'to the swamp (same as now)',15);B.text(8,28.6,'to the woods and the cabin (same)',15)
B.text(-35,-11.5,'side trail',14);B.text(20,-55,'road out, fogged in',14)
B.fence([(-5.5,14),(-16,14),(-22,12)]);B.fence([(5.5,14),(13,13.5)])
BG='#e9dcc3';d.rectangle([0,0,W,148],fill=BG);d.rectangle([800+72*S+2,0,W,H],fill=BG);d.rectangle([762,0,798,H],fill=BG);d.rectangle([0,150+87*S+2,W,H],fill=BG)
d.rectangle([800,150,800+72*S,150+87*S],outline=INK,width=2);d.rectangle([40,150,40+54*S,150+55*S],outline=INK,width=2)
d.text((40,22),'Mercy: the town now, and a rough idea for a more Western layout',font=FB(34),fill=INK)
d.text((40,68),'Same scale on both sides. Yellow edge = the front door. Nothing in the game is changed; this is only a drawing.',font=F(20),fill=INK)
d.text((40,116),'NOW: five buildings round a square, about 27 by 31 metres',font=FB(22),fill=INK);d.text((800,116),'ROUGH IDEA: one main street with a bend, about 60 by 75 metres',font=FB(22),fill=INK)
# key
kx,ky=40,890
d.rectangle([kx,ky,kx+34,ky+24],fill=OLD,outline=INK);d.text((kx+46,ky),'A building the game has now. Same building, same inside, moved.',font=F(19),fill=INK)
d.rectangle([kx,ky+38,kx+34,ky+62],fill=NEW,outline=INK);d.text((kx+46,ky+38),'New, for looks. Boarded up or locked, no inside.',font=F(19),fill=INK)
for i,t in enumerate(['What changes:','1. The square becomes one long street with a bend in it.','2. The Swallow sits on the bend, turned to face you as you walk up.','3. Gaps and alleys between buildings instead of one fence box.','4. Three empty false fronts fill out the street: sheriff, store, livery.','5. The well and the dead tree move to the bend.','What stays: every inside, the Mercy sign, the tracks,','the graveyard by the undertaker, the roads out of town.']):
    d.text((kx,ky+86+i*31),t,font=(FB if t.endswith(':') or t.startswith('What stays') else F)(20),fill=INK)
im.save('mercy_layout_rough_draft.png');print(im.size)
