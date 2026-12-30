import json
from PIL import Image,ImageDraw,ImageFont
S='/home/claude/blend/out/';B='/home/claude/bpage/img/'
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',30);Fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',22);Fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',22)
info=json.load(open(S+'info_all.json'))
PC={'hi':[49,26896],'mid':[49,6976],'low':[36,1910]}
ROWS=[('pell','Mrs. Pell','person'),('emmett','Emmett Rowe','person'),('nobody','Nobody','person'),('abel','Abel','person'),('cobb','Cobb','person'),('tully','Tully','person'),('oscar','Oscar','person'),('siren','The woman in the water','prop'),('cat','The cat','prop')]
CW,RH=640,560;TXT=(235,225,205)
def cell(W,x,y,hero,face,label,sub):
    d=ImageDraw.Draw(W)
    if hero:
        im=Image.open(hero).convert('RGBA')
        if im.width==im.height:      # the woman in the water and the cat: square pictures
            im=im.resize((360,360),Image.LANCZOS);W.alpha_composite(im,(x+4,y+120))
            if face:
                f=Image.open(face).convert('RGBA').resize((270,270),Image.LANCZOS);W.alpha_composite(f,(x+CW-280,y+170))
        else:
            h=RH-70;w=int(im.width*h/im.height);im=im.resize((w,h),Image.LANCZOS);W.alpha_composite(im,(x+10,y+60))
            if face:
                f=Image.open(face).convert('RGBA').resize((290,290),Image.LANCZOS);W.alpha_composite(f,(x+CW-300,y+150))
    else:d.text((x+40,y+RH//2),'not pictured here',fill=(150,140,125),font=Fs)
    d.text((x+14,y+8),label,fill=TXT,font=Fb);d.text((x+14,y+34),sub,fill=(190,180,160),font=Fs)
def sheet(rows,out):
    BH=RH+64;W=Image.new('RGBA',(CW*4+20,BH*len(rows)+10),(46,42,40,255));d=ImageDraw.Draw(W)
    for r,(k,nm,kind) in enumerate(rows):
        y=r*BH+64;d.rectangle([0,r*BH,W.width,r*BH+54],fill=(70,60,52));d.text((14,r*BH+10),nm,fill=TXT,font=F)
        c=info[k]['counts'] if k in info else None
        cnt=lambda lv:(PC[lv] if k=='pell' else [c[lv][0],c[lv][2]])
        old=None
        if kind=='person':
            try:
                o=Image.open(B+k+'.jpg');old=o.crop((470,0,960,870));old.save('/tmp/old_%s.png'%k);old='/tmp/old_%s.png'%k
            except Exception:old=None
        cell(W,10,y+0,old,None,'In the game now','the model the game draws today' if old else '')
        for j,(lv,sfx,lab) in enumerate((('low','L','PS1'),('mid','M','Middle'),('hi','H','Detailed'))):
            n=cnt(lv);cell(W,10+CW*(j+1),y,S+k+sfx+'_hero.png',S+k+sfx+'_face.png',lab,'%d parts, %s triangles'%(n[0],format(n[1],',')))
    W.convert('RGB').save(out,quality=86);return W
sheet(ROWS[:3],'/home/claude/blend/sheets/versions_1_pell_emmett_nobody.jpg');sheet(ROWS[3:6],'/home/claude/blend/sheets/versions_2_abel_cobb_tully.jpg');W=sheet(ROWS[6:],'/home/claude/blend/sheets/versions_3_oscar_siren_cat.jpg')
for i,n in enumerate(('versions_1_pell_emmett_nobody','versions_2_abel_cobb_tully','versions_3_oscar_siren_cat')):
    im=Image.open('/home/claude/blend/sheets/%s.jpg'%n);im.resize((1500,int(im.height*1500/im.width))).save('/tmp/v%d.jpg'%i,quality=80)
