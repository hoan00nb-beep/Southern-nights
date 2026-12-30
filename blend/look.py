import sys
from PIL import Image
S='/home/claude/blend/out/'
def look(names,out,h=820):
    ims=[Image.open(S+n).convert('RGBA') for n in names];ims=[i.resize((int(i.width*h/i.height),h)) for i in ims]
    W=Image.new('RGB',(sum(i.width for i in ims),h),(46,42,40));x=0
    for i in ims:W.paste(i,(x,0),i);x+=i.width
    if W.width>2000:W=W.resize((2000,int(h*2000/W.width)))
    W.save(out,quality=85)
look(sys.argv[2:],sys.argv[1])
