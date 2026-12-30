# Rough concept sheets for the rooms of Southern Nights. Drawings only; the game is not changed.
from PIL import Image,ImageDraw,ImageFont
import math
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n);FB=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
INK='#2c211a';PAPER='#e9dcc3';FLOOR='#d6bd94';FLOOR2='#c8ab7e';WOODD='#8a5a3a';RED='#8a2a22';GREY='#9b958a';WATER='#7f958c';MUD='#a48f6a';DARK='#4a3a30';GOLD='#f3d27a';GREEN='#7d8a5a'
class Sheet:
    def __init__(s,title,sub,scale,ox,oy,W=1760,H=1180):
        s.im=Image.new('RGB',(W,H),PAPER);s.d=ImageDraw.Draw(s.im);s.S=scale;s.ox=ox;s.oy=oy;s.W=W;s.H=H;s.n=0;s.notes=[]
        s.d.text((40,24),title,font=FB(40),fill=INK);s.d.text((40,78),sub,font=F(21),fill=INK)
    def p(s,x,z):return(s.ox+x*s.S,s.oy+z*s.S)
    def poly(s,pts,fill=FLOOR,outline=INK,width=7):
        P=[s.p(*q) for q in pts];s.d.polygon(P,fill=fill)
        if outline:s.d.line(P+[P[0]],fill=outline,width=width,joint='curve')
    def wall(s,pts,width=6,fill=INK):s.d.line([s.p(*q) for q in pts],fill=fill,width=width,joint='curve')
    def door(s,a,b,fill=GOLD):s.d.line([s.p(*a),s.p(*b)],fill=PAPER,width=11);s.d.line([s.p(*a),s.p(*b)],fill=fill,width=5)
    def box(s,cx,cz,w,dp,a=0,fill=WOODD,label=None,fs=17,lc='#fff5e0',outline=INK):
        c,n=math.cos(a),math.sin(a);P=[(cx+x*c-z*n,cz+x*n+z*c) for x,z in[(-w/2,-dp/2),(w/2,-dp/2),(w/2,dp/2),(-w/2,dp/2)]]
        s.d.polygon([s.p(*q) for q in P],fill=fill,outline=outline)
        if label:s.label(cx,cz,label,fs,lc)
    def label(s,x,z,t,fs=17,fill=INK,bold=False):
        X,Y=s.p(x,z);f=(FB if bold else F)(fs);L=t.split('\n');y=Y-len(L)*fs*.6
        for l in L:tw=s.d.textlength(l,font=f);s.d.text((X-tw/2,y),l,font=f,fill=fill);y+=fs*1.18
    def circ(s,x,z,r,fill=WOODD,label=None,fs=16,lc=INK,dy=0):
        X,Y=s.p(x,z);R=r*s.S;s.d.ellipse([X-R,Y-R,X+R,Y+R],fill=fill,outline=INK)
        if label:s.label(x,z+r+.32+dy,label,fs,lc)
    def line(s,pts,fill=INK,width=2):s.d.line([s.p(*q) for q in pts],fill=fill,width=width)
    def dash(s,a,b,fill=INK,width=2,n=14):
        for i in range(0,n,2):
            t0,t1=i/n,(i+1)/n;s.d.line([s.p(a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0),s.p(a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1)],fill=fill,width=width)
    def steps(s,x0,z0,x1,z1,n=4,vert=False):
        for i in range(n+1):
            t=i/n
            if vert:s.line([(x0+(x1-x0)*t,z0),(x0+(x1-x0)*t,z1)],width=2)
            else:s.line([(x0,z0+(z1-z0)*t),(x1,z0+(z1-z0)*t)],width=2)
    def mark(s,x,z,note):
        s.n+=1;X,Y=s.p(x,z);r=17;s.d.ellipse([X-r,Y-r,X+r,Y+r],fill=RED,outline='#fff5e0',width=2);f=FB(20);t=str(s.n);tw=s.d.textlength(t,font=f);s.d.text((X-tw/2,Y-12),t,font=f,fill='#fff5e0');s.notes.append(note)
    def now(s,x,y,t='NOW: one square room'):
        s.d.rectangle([x,y,x+120,y+84],fill=FLOOR,outline=INK,width=4);s.d.text((x+134,y+16),t,font=FB(19),fill=INK);s.d.text((x+134,y+44),'(not to scale)',font=F(16),fill=INK)
    def finish(s,path,x=1130,y=150,w=600,head='What changes, and why'):
        d=s.d;d.text((x,y),head,font=FB(26),fill=INK);y+=46;f=F(21)
        for i,nt in enumerate(s.notes):
            r=15;d.ellipse([x,y+2,x+2*r,y+2+2*r],fill=RED);t=str(i+1);tw=d.textlength(t,font=FB(18));d.text((x+r-tw/2,y+6),t,font=FB(18),fill='#fff5e0')
            words=nt.split(' ');ln='';yy=y
            for wd in words:
                if d.textlength(ln+' '+wd,font=f)>w-48 and ln:d.text((x+44,yy),ln,font=f,fill=INK);yy+=27;ln=wd
                else:ln=(ln+' '+wd).strip()
            d.text((x+44,yy),ln,font=f,fill=INK);y=yy+40
        d.text((40,s.H-38),'Rough draft. A drawing only. Nothing in the game is changed.',font=F(17),fill='#6b5444')
        s.im.save(path);print(path,y)
