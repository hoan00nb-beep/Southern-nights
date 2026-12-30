# The alligator, built from refs/blue/gator_room_blueprint.md. One build at the old bull's size (L = 3.60 m);
# the game scales it for the young bull (x 0.694) and the little one (x 0.375) and tints the hide.
# Blender axes: nose toward -y, tail toward +y, z up, z = 0 is the WATER LINE. Origin = middle of the trunk.
# Every piece is its own object, and the names carry the group the game moves it by:
#   body / head / jaw / tail0..tail3 / band0..band3 (her yellow bands) / eyeL / eyeR / scar (his, only) .
import bpy,math
from mathutils import Vector
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
LV=globals().get('LEVEL','mid');K=KM.Kit('Gator',LV,low={'hide':(64,64),'belly':(32,32)},mid={'hide':(128,128),'belly':(64,64)});L=K.L;q=K.q;C=K.C
import numpy as np
Y0=1.2                               # the origin sits this far back from the nose tip
def Y(y):return y-Y0
# ---- paint
def scales(img,u,v,n):               # rows of plates: a grid of darker seams, lighter in the middle of each plate
    gx=np.abs(((u*14)%1)-.5)*2;gy=np.abs(((v*10)%1)-.5)*2;seam=np.maximum(gx,gy)**6
    return img*(1.08-.42*seam)[...,None]*(.9+.25*n)[...,None]
HIDE=K.paint('hide','#232a1c',seed=5,weave=.18,blotch=.5,fn=scales,w=256,h=256,rough=.55)
def plates(img,u,v,n):
    gx=np.abs(((u*8)%1)-.5)*2;return img*(1.04-.2*gx**5)[...,None]
def under(img,u,v,n):                # the jaw: hide on the sides, pale underneath
    k=np.clip(1-np.abs(((v*2)%1)-.5)*4,0,1);return img*(.34+.66*k)[...,None]
JAWM=K.paint('belly','#b3ab86',seed=9,weave=.1,blotch=.25,fn=lambda i,u,v,n:under(plates(i,u,v,n),u,v,n),w=128,h=128,rough=.6)
MOUTH=K.flat('mouth','#b98b78',rough=.5);TOOTH=K.flat('tooth','#e6dfc4',rough=.4);EYE=K.flat('eye','#b8921f',rough=.25)
SCAR=K.flat('scar','#8a8576',rough=.7);BAND=K.flat('band','#b9a24a',rough=.7);SCUTE=K.flat('scute','#161a12',rough=.6)
# ---- the skull: broad and flat, the snout a U
SK=[(0.00,.098,-.025,.020),(0.04,.115,-.0225,.0275),(0.15,.120,-.030,.025),(0.28,.138,-.030,.030),(0.36,.160,-.025,.040),(0.43,.175,-.025,.045),(0.50,.176,-.0275,.0475)]
K.ftube('Gator head skull',[(0,Y(y),zc) for y,rx,zc,rz in SK],[(rx,rz) for y,rx,zc,rz in SK],q(12,6),HIDE,True,(2,2),xa=(1,0,0))
JW=[(0.01,.090,-.060,.012),(0.15,.112,-.075,.020),(0.30,.129,-.085,.027),(0.43,.161,-.100,.035),(0.52,.168,-.105,.040)]
K.ftube('Gator jaw bone',[(0,Y(y),zc) for y,rx,zc,rz in JW],[(rx,rz) for y,rx,zc,rz in JW],q(10,6),JAWM,True,(2,2),xa=(1,0,0))
def interp(T_,y,k):
    for a,b in zip(T_,T_[1:]):
        if a[0]<=y<=b[0]:
            t=(y-a[0])/(b[0]-a[0]);return a[k]+(b[k]-a[k])*t
    return T_[-1][k] if y>T_[-1][0] else T_[0][k]
# ---- teeth: three-sided spikes. Upper ones hang from the skull's edge, lower ones stand on the jaw's
def spikes(name,items,mat):
    V=[];F=[]
    for (x,y,z),(dx,dy,dz),r in items:
        b=len(V);c=Vector((x,y,z));d=Vector((dx,dy,dz));n=d.normalized();a=n.cross(Vector((0,1,0)));a=a.normalized() if a.length>1e-4 else Vector((1,0,0));b2=n.cross(a)
        for k in range(3):
            ang=2*pi*k/3;V.append(tuple(c+a*math.cos(ang)*r+b2*math.sin(ang)*r))
        V.append(tuple(c+d));F+=[(b,b+1,b+3),(b+1,b+2,b+3),(b+2,b,b+3),(b+2,b+1,b)]
    return L.obj(name,V,F,C,mat,smooth=False)
NT=q(11,6)
up=[];lo=[]
for s in(-1,1):
    for i in range(NT):
        y=.02+.40*i/(NT-1);rx=interp(SK,y,1);zc=interp(SK,y,2);rz=interp(SK,y,3);big=1.5 if i in(1,3) else 1
        up.append(((s*(rx-.012),Y(y),zc-rz*.55),(s*.004,0,-.026*big),.0085*big))
    for i in range(NT-1):
        y=.045+.37*i/(NT-2);rx=interp(JW,y,1);zc=interp(JW,y,2);rz=interp(JW,y,3);big=1.6 if i==2 else 1
        lo.append(((s*(rx-.014),Y(y),zc+rz*.5),(s*.004,0,.024*big),.008*big))
for i in range(q(4,2)):                # and across the front
    x=-.05+.1*i/max(1,q(4,2)-1);up.append(((x,Y(.012),-.04),(0,-.004,-.024),.008));lo.append(((x*.9,Y(.022),-.052),(0,-.004,.022),.0075))
spikes('Gator head teeth',up,TOOTH);spikes('Gator jaw teeth',lo,TOOTH)
# ---- the roof and the floor of the mouth (seen only when it's open)
def fan(name,T_,zoff,shrink,mat,flip):
    P=[];n=6
    for j in range(n+1):
        y=.03+.44*j/n;rx=interp(T_,y,1)*shrink;P.append([(-rx,Y(y),interp(T_,y,2)+zoff),(rx,Y(y),interp(T_,y,2)+zoff)])
    if flip:P=[r[::-1] for r in P]
    return L.grid(name,P,C,mat,False,False,False,False)
fan('Gator head roof',SK,-.028,.86,MOUTH,True);fan('Gator jaw floor',JW,.016,.84,MOUTH,False)
# ---- eye ridges, eyes, nostril bump
for s,n in((-1,'R'),(1,'L')):
    K.ball('Gator head ridge '+n,(s*.108,Y(.40),.018),1,HIDE,8,5,(.034,.055,.034))
    K.ball('Gator eye'+n+' ball',(s*.134,Y(.40),.026),1,EYE,6,4,(.012,.025,.019))
K.ball('Gator head nostril',(0,Y(.035),.010),1,HIDE,8,4,(.05,.036,.022))
# ---- neck and trunk
TR=[(0.48,.172,-.075,.085),(0.62,.200,-.090,.100),(0.80,.290,-.145,.155),(1.05,.330,-.180,.180),(1.35,.325,-.180,.180),(1.62,.290,-.165,.160),(1.87,.172,-.108,.108)]
K.ftube('Gator body trunk',[(0,Y(y),zc) for y,rx,zc,rz in TR],[(rx,rz) for y,rx,zc,rz in TR],q(14,7),HIDE,True,(3,4),xa=(1,0,0),keep=[0,2,3,5,6])
# ---- the tail: four pieces, round at the root, a blade at the end
TL=[(1.87,.172,-.108,.108),(2.085,.140,-.104,.104),(2.30,.112,-.100,.100),(2.515,.082,-.096,.096),(2.73,.060,-.092,.092),(2.945,.045,-.086,.084),(3.16,.032,-.080,.075),(3.38,.019,-.075,.053),(3.60,.007,-.070,.030)]
for k in range(4):
    seg=TL[k*2:k*2+3];K.ftube('Gator tail%d bone'%k,[(0,Y(y),zc) for y,rx,zc,rz in seg],[(rx,rz) for y,rx,zc,rz in seg],q(10,6),HIDE,True,(2,1),xa=(1,0,0))
# ---- scutes: keeled plates. Three rows down the back, two on the first half of the tail, one crest to the tip
def top(T_,y,x):
    rx=interp(T_,y,1);zc=interp(T_,y,2);rz=interp(T_,y,3);t=min(.98,abs(x)/rx);return zc+rz*math.sqrt(1-t*t)
def keel(V,F,x,y,z,w,l,h):
    b=len(V);V+=[(x-w/2,y-l/2,z-.004),(x+w/2,y-l/2,z-.004),(x+w/2,y+l/2,z-.004),(x-w/2,y+l/2,z-.004),(x,y+l*.15,z+h)];F+=[(b,b+4,b+1),(b+1,b+4,b+2),(b+2,b+4,b+3),(b+3,b+4,b)]
V=[];F=[];nb=q(11,5)
for i in range(nb):
    y=.70+1.13*i/(nb-1)
    for x,h,w in((0,.042,.095),(-.155,.03,.08),(.155,.03,.08)):
        if (i,x) in((3,.155),(6,.155)):continue          # the old bull is missing two on his right (the game hides nothing: everybody's missing them, he's the one you'd notice)
        keel(V,F,x,Y(y),top(TR,y,x),w,.085,h)
L.obj('Gator body scutes',V,F,C,SCUTE,smooth=False)
for k in range(4):
    V=[];F=[];y0=TL[k*2][0];y1=TL[k*2+2][0];n=q(4,2)
    for i in range(n):
        y=y0+(y1-y0)*(i+.5)/n
        if y<2.73:
            for s in(-1,1):
                x=s*interp(TL,y,1)*.45;keel(V,F,x,Y(y),top(TL,y,x),.05,.075,.048)
        else:keel(V,F,0,Y(y),top(TL,y,0),.022,.085,.05*(1-.55*(y-2.73)/.87))
    L.obj('Gator tail%d scutes'%k,V,F,C,SCUTE,smooth=False)
# ---- legs: splayed out and back
def leg(n,s,yy,up,lo,ft,ru,rl,fs):
    K.ftube('Gator body %s upper %s'%(n,'L' if s>0 else 'R'),[(s*up[0][0],Y(up[0][1]),up[0][2]),(s*up[1][0],Y(up[1][1]),up[1][2])],[ru,ru*.85],q(7,4),HIDE,True,xa=(0,0,1))
    K.ftube('Gator body %s lower %s'%(n,'L' if s>0 else 'R'),[(s*up[1][0],Y(up[1][1]),up[1][2]),(s*lo[0],Y(lo[1]),lo[2])],[rl,rl*.8],q(7,4),HIDE,True,xa=(0,0,1))
    K.ball('Gator body %s foot %s'%(n,'L' if s>0 else 'R'),(s*ft[0],Y(ft[1]),ft[2]),1,HIDE,6,4,fs)
for s in(-1,1):
    leg('fore',s,.88,[(.29,.88,-.20),(.45,.98,-.28)],(.52,.84,-.33),(.55,.80,-.34),.058,.046,(.075,.095,.024))
    leg('hind',s,1.70,[(.27,1.70,-.20),(.45,1.62,-.30)],(.51,1.80,-.34),(.55,1.86,-.35),.074,.052,(.085,.115,.026))
# ---- his: three claw scars across the snout, and what's left of the left eye
for i,(ya,yb) in enumerate(((.10,.19),(.135,.225),(.17,.26))):
    pts=[(-.098+.0*i,Y(ya),interp(SK,ya,2)+interp(SK,ya,3)*.86),(0,Y((ya+yb)/2),interp(SK,(ya+yb)/2,2)+interp(SK,(ya+yb)/2,3)+.002),(.098,Y(yb),interp(SK,yb,2)+interp(SK,yb,3)*.86)]
    K.strip('Gator scar claw %d'%i,pts,.013,SCAR,th=.003,nrm=[(0,0,1)]*3)
K.ball('Gator scar eye',(.130,Y(.40),.024),1,SCAR,6,4,(.018,.034,.024))
# ---- hers: five yellow bands round the tail
for i,y in enumerate((1.98,2.24,2.50,2.80,3.10)):
    k=min(3,int((y-1.87)/.4325));rx=interp(TL,y,1)+.006;rz=interp(TL,y,3)+.006;zc=interp(TL,y,2)
    K.ftube('Gator band%d ring %d'%(k,i),[(0,Y(y-.03),zc),(0,Y(y+.03),zc)],[(rx,rz),(rx*.97,rz*.97)],q(10,6),BAND,False,xa=(1,0,0))
result=K.finish(60)
def gname(name):
    p=name.split(' ');return p[2] if p[1] in('md','lo','ex') else p[1]
def grp(name):return gname(name),''
PIV={'jaw':(0,Y(.50),-.06),'head':(0,Y(.50),-.04),'tail0':(0,Y(1.87),-.108),'tail1':(0,Y(2.30),-.10),'tail2':(0,Y(2.73),-.092),'tail3':(0,Y(3.16),-.08),'eyeL':(.134,Y(.40),.026),'eyeR':(-.134,Y(.40),.026)}
