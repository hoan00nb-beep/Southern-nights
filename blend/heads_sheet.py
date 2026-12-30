# Lay the head strips out on labelled sheets. usage: heads_sheet.py first last out_pick out_refs "Title"
import sys,json
from PIL import Image,ImageDraw,ImageFont
a,b,op,orf,title=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]
import os;D=os.environ.get('HD','/home/claude/heads_dump/pics/')
SP={h['id']:h for h in json.load(open('/home/claude/blend/heads_spec.json'))['heads']}
F=lambda sz,bold=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',sz)
ids=list(range(a,b+1));CW,CH,LB,TOP=1200,300,44,110;rows=(len(ids)+1)//2
S=Image.new('RGB',(CW*2+60,TOP+rows*(CH+LB)+40),(14,14,16));d=ImageDraw.Draw(S)
d.text((30,22),title,font=F(40),fill=(232,222,200));d.text((30,72),sys.argv[6] if len(sys.argv)>6 else 'Each one: front, three-quarter, side, and with the jaw dropped open. Every piece (skull, jaw, nose, ears, neck) is its own part.',font=F(20,0),fill=(170,162,146))
for k,i in enumerate(ids):
    x=20+(k%2)*(CW+20);y=TOP+(k//2)*(CH+LB);im=Image.open(D+'head%02d_pick.jpg'%i).resize((CW,CH),Image.LANCZOS);S.paste(im,(x,y+LB))
    d.rectangle([x,y+4,x+CW,y+LB-2],fill=(34,30,28));d.text((x+12,y+8),'%d'%i,font=F(26),fill=(236,190,90));d.text((x+62,y+8),SP[i]['nick'],font=F(26),fill=(232,222,200))
    d.text((x+330,y+13),SP[i].get('blurb',''),font=F(18,0),fill=(170,162,146))
S.save(op,quality=88)
RW,RH=1250,125*2+10;S=Image.new('RGB',(RW*2+60,TOP+rows*(RH+LB)+40),(14,14,16));d=ImageDraw.Draw(S)
d.text((30,22),title+': reference views',font=F(40),fill=(232,222,200));d.text((30,72),'Hero shot, pulled apart into its separate pieces, and the full turnaround.',font=F(20,0),fill=(170,162,146))
for k,i in enumerate(ids):
    x=20+(k%2)*(RW+20);y=TOP+(k//2)*(RH+LB);im=Image.open(D+'head%02d_refs.jpg'%i);w,h=im.size;c=h
    d.rectangle([x,y+4,x+RW,y+LB-2],fill=(34,30,28));d.text((x+12,y+8),'%d  %s'%(i,SP[i]['nick']),font=F(26),fill=(232,222,200))
    S.paste(im.crop((0,0,c,c)).resize((250,250)),(x,y+LB));S.paste(im.crop((c,0,2*c,c)).resize((250,250)),(x+250,y+LB))
    for t in range(8):S.paste(im.crop(((2+t)*c,0,(3+t)*c,c)).resize((125,125)),(x+520+(t%4)*125,y+LB+(t//4)*125))
S.save(orf,quality=86)
print('ok',op,orf)
