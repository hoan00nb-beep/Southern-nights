import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]));n=int(sys.argv[2]);w=int(sys.argv[3]);I=[Image.open(x) for x in f];h=int(I[0].height*w/I[0].width);o=Image.new('RGB',(n*w,-(-len(I)//n)*h))
for k,i in enumerate(I): o.paste(i.resize((w,h)),((k%n)*w,k//n*h))
o.save(sys.argv[4]);print(f)
