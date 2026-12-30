import sys
from PIL import Image,ImageDraw,ImageFont
SRC='/mnt/user-data/uploads/SouthernNights/models/out/'
BG=(223,213,191);INK=(122,38,28);TXT=(58,45,32)
def font(sz,bold=True):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf','/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'):
        try:return ImageFont.truetype(f,sz)
        except Exception:pass
    return ImageFont.load_default()
def paste(W,f,xy,size=None):
    im=Image.open(SRC+f).convert('RGBA')
    if size:im=im.resize(size,Image.LANCZOS)
    W.alpha_composite(im,xy);return im
def sheet(tag,title,dims,out,scale=1.95,zc=.92):
    W=Image.new('RGBA',(2400,900),BG+(255,));d=ImageDraw.Draw(W);F=font(20);Fs=font(16)
    k=.86;paste(W,tag+'_front.png',(60,20),(602,860));ppm=1000/scale*k;cx=60+301;Y=lambda z:450-(z-zc)*ppm;X=lambda x:cx+x*ppm
    for kind,a,b,off,label,side in dims:
        if kind=='v':
            x=X(off);d.line([(x,Y(a)),(x,Y(b))],fill=INK,width=2)
            for z in(a,b):d.ellipse([x-4,Y(z)-4,x+4,Y(z)+4],fill=INK)
            d.text((x+8 if side>0 else x-8-d.textlength(label,font=Fs),(Y(a)+Y(b))/2-10),label,fill=INK,font=Fs)
        else:
            y=Y(off);d.line([(X(a),y),(X(b),y)],fill=INK,width=2)
            for x in(a,b):d.ellipse([X(x)-4,y-4,X(x)+4,y+4],fill=INK)
            d.text((X(b)+10 if side>0 else X(a)-10-d.textlength(label,font=Fs),y-10),label,fill=INK,font=Fs)
    paste(W,tag+'_hero.png',(650,60),(532,760))
    paste(W,tag+'_apart.png',(1090,110),(640,640))
    for i in range(8):
        im=Image.open(SRC+tag+'_turn%d.png'%i).convert('RGBA').crop((55,0,295,500)).resize((182,380),Image.LANCZOS);W.alpha_composite(im,(1660+(i%4)*184,50+(i//4)*400))
    for t,x in(('FRONT, MEASURED',14),('HERO',700),('TAKEN APART',1200),('TURNAROUND',1680)):d.text((x,868),t,fill=TXT,font=F)
    d.text((700,14),title,fill=TXT,font=font(26))
    W.convert('RGB').save(out,quality=88);print(out)
IN=39.3701
def inch(m):return '%.1f in'%(m*IN)
dims=[('v',0,1.7502,-.66,inch(1.7502),-1),('v',0,.774,.56,inch(.774)+' hip',1),('h',-.1935,.1935,1.2015,inch(.387)+' shoulders',-1),('h',-.2045,.2045,1.78,inch(.409)+' brim',1),('h',-.354,.354,.92,inch(.708)+' shawl',1),('h',-.339,.339,-.045,inch(.678)+' hem',1),('v',1.292,1.638,.4,inch(.346)+' head',1),('v',.03,.70,-.5,inch(.67)+' skirt',-1)]
sheet('pellH','Mrs. Pell, detailed (49 parts, 26,896 triangles)',dims,'/home/claude/blend/sheets/pell_hi.jpg')
sheet('pellL','Mrs. Pell, PS1 (36 parts, 1,910 triangles)',dims,'/home/claude/blend/sheets/pell_low.jpg')
# one picture for Noah: detailed and PS1 side by side, with the faces
W=Image.new('RGBA',(2000,1000),(46,42,40,255))
x=0
for f,sz in(('pellH_hero.png',(560,800)),('pellH_face.png',(440,440)),('pellL_hero.png',(560,800)),('pellL_face.png',(440,440))):
    im=Image.open(SRC+f).convert('RGBA').resize(sz,Image.LANCZOS);W.alpha_composite(im,(x,100 if sz[1]==800 else 280));x+=sz[0]
d=ImageDraw.Draw(W);d.text((30,24),'Mrs. Pell: detailed',fill=(235,225,205),font=font(34));d.text((1030,24),'Mrs. Pell: PS1',fill=(235,225,205),font=font(34))
W.convert('RGB').save('/home/claude/blend/sheets/pell_compare.jpg',quality=90)
