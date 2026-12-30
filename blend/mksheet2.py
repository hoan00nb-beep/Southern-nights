import sys,json
from PIL import Image,ImageDraw,ImageFont
SRC='/home/claude/blend/out/'
BG=(223,213,191);INK=(122,38,28);TXT=(58,45,32);IN=39.3701
def font(sz,bold=True):
    try:return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',sz)
    except Exception:return ImageFont.load_default()
def paste(W,f,xy,size=None):
    im=Image.open(SRC+f).convert('RGBA')
    if size:im=im.resize(size,Image.LANCZOS)
    W.alpha_composite(im,xy);return im
def inch(m):return '%.1f in'%(m*IN)
def sheet(tag,title,dims,out,scale,zc):
    W=Image.new('RGBA',(2400,900),BG+(255,));d=ImageDraw.Draw(W);F=font(20);Fs=font(15)
    k=.8;fw,fh=int(700*k),int(1000*k);fx,fy=110,40;paste(W,tag+'_front.png',(fx,fy),(fw,fh));ppm=1000/scale*k;cx=fx+fw/2;Y=lambda z:fy+fh/2-(z-zc)*ppm;X=lambda x:cx+x*ppm
    for kind,a,b,off,label,side in dims:
        if kind=='v':
            x=X(off);d.line([(x,Y(a)),(x,Y(b))],fill=INK,width=2)
            for z in(a,b):d.ellipse([x-4,Y(z)-4,x+4,Y(z)+4],fill=INK)
            d.text((x+8 if side>0 else x-8-d.textlength(label,font=Fs),(Y(a)+Y(b))/2-9),label,fill=INK,font=Fs)
        else:
            y=Y(off);d.line([(X(a),y),(X(b),y)],fill=INK,width=2)
            for x in(a,b):d.ellipse([X(x)-4,y-4,X(x)+4,y+4],fill=INK)
            d.text((X(b)+10 if side>0 else X(a)-10-d.textlength(label,font=Fs),y-9),label,fill=INK,font=Fs)
    paste(W,tag+'_hero.png',(700,70),(518,740))
    paste(W,tag+'_face.png',(1130,60),(300,300))
    paste(W,tag+'_apart.png',(1090,330),(560,560))
    for i in range(8):
        im=Image.open(SRC+tag+'_turn%d.png'%i).convert('RGBA').crop((55,0,295,500)).resize((182,380),Image.LANCZOS);W.alpha_composite(im,(1660+(i%4)*184,50+(i//4)*400))
    for t,x in(('FRONT, MEASURED',14),('HERO',760),('TAKEN APART',1140),('TURNAROUND',1680)):d.text((x,868),t,fill=TXT,font=F)
    d.text((700,14),title,fill=TXT,font=font(26))
    W.convert('RGB').save(out,quality=88)
def man_dims(key):
    D=json.load(open(SRC+'dims_%s_mid.json'%key));P=D['dims'];top=D['top'];S=D['S'];
    xs=[v for v in P.values()];minx=min(v[0] for v in xs);maxx=max(v[1] for v in xs)
    tor=[v for n,v in P.items() if any(k in n for k in(' shirt',' coat',' jacket',' vest',' bib')) and 'button' not in n]
    bw=max(v[1] for v in tor)-min(v[0] for v in tor)
    skull=[v for n,v in P.items() if n.endswith(' head')][0]
    dm=[('v',0,top,minx-.12,inch(top),-1),('v',0,D['HIP'],maxx+.1,inch(D['HIP'])+' hip',1),('h',-S,S,D['SHZ'],inch(2*S)+' shoulders',1),
        ('v',D['HC']-D['RY'],D['HC']+D['RY'],maxx+.28,inch(2*D['RY'])+' head',1),('h',min(v[0] for v in tor),max(v[1] for v in tor),D['HIP']+.2*D['H'],inch(bw)+' body',-1)]
    return D,dm
if __name__=='__main__':
    pass

def propsheet(tag,title,dims,out,box,scale,face=True):
    W=Image.new('RGBA',(2400,900),BG+(255,));d=ImageDraw.Draw(W);F=font(20);Fs=font(15)
    S=700;fx,fy=120,90;paste(W,tag+'_front.png',(fx,fy),(S,S));ppm=S/scale;lo,hi=box['lo'],box['hi'];cx0=(lo[0]+hi[0])/2;cz0=(lo[2]+hi[2])/2
    X=lambda x:fx+S/2+(x-cx0)*ppm;Y=lambda z:fy+S/2-(z-cz0)*ppm
    for kind,a,b,off,label,side in dims:
        if kind=='v':
            x=X(off);d.line([(x,Y(a)),(x,Y(b))],fill=INK,width=2)
            for z in(a,b):d.ellipse([x-4,Y(z)-4,x+4,Y(z)+4],fill=INK)
            tl=d.textlength(label,font=Fs);d.text((max(6,x-8-tl),(Y(a)+Y(b))/2-9),label,fill=INK,font=Fs)
        else:
            y=Y(off);d.line([(X(a),y),(X(b),y)],fill=INK,width=2)
            for x in(a,b):d.ellipse([X(x)-4,y-4,X(x)+4,y+4],fill=INK)
            tl=d.textlength(label,font=Fs);d.text(((X(a)+X(b))/2-tl/2,y+6),label,fill=INK,font=Fs)
    paste(W,tag+'_hero.png',(840,50),(440,440));d.text((850,470),'HERO',fill=TXT,font=F)
    try:
        if face:paste(W,tag+'_face.png',(1300,90),(300,300))
    except FileNotFoundError:pass
    paste(W,tag+'_apart.png',(1010,470),(400,400));d.text((1420,840),'TAKEN APART',fill=TXT,font=F)
    for i in range(8):
        im=Image.open(SRC+tag+'_turn%d.png'%i).convert('RGBA').resize((190,190),Image.LANCZOS);W.alpha_composite(im,(1640+(i%4)*190,110+(i//4)*330))
    d.text((14,868),'FRONT, MEASURED',fill=TXT,font=F);d.text((1680,868),'TURNAROUND',fill=TXT,font=F)
    d.text((700,14),title,fill=TXT,font=font(26))
    W.convert('RGB').save(out,quality=88)
def ft(x):
    t=int(round(x*IN));return "%d ft %d in"%(t//12,t%12) if t>=24 else inch(x)
