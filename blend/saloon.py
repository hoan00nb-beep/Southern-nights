# Noah, 29 Dec: keep the Swallow one storey. It can have the balcony, but no door up there, only windows, so it does not read as a second floor.
# ONE=True (the default) builds that: the game's own 4.7 wall and 2.2 false front, a railed porch roof, a row of small high windows, no way out onto it.
# ONE=False builds the two-storey version that was set aside.
# The Swallow, from the street. Same plot as the game's saloon (14 wide, 8.35 deep, a 4.7 ground-floor wall, six porch posts,
# bat-wing doors, four ground-floor windows at x = -4.6, -2.6, 2.6, 4.6, the 8.6 x 1.6 sign), with the upstairs the story talks about.
# Measured off the "Saloon" reference: a porch 3.1 deep, a walk-out balcony over it with a railing, two storeys, lamps on the posts.
import bpy,math,numpy as np
from mathutils import Vector,Matrix
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
LV=globals().get('LEVEL','hi');K=KM.Kit('Saloon',LV,low={'boards':(32,32),'trim':(16,16),'deck':(32,32),'roof':(32,32),'door':(16,32)},mid={'boards':(64,64),'trim':(32,32),'deck':(64,64),'roof':(64,64),'door':(32,64)});L=K.L;q=K.q;C=K.C
ONE=bool(globals().get('ONE',True))
WD,DP=14.0,8.35;PD=3.1;DK=.25
G1,G2,FF=(3.3,4.7,6.9) if ONE else (4.7,8.1,9.9)     # porch roof (the balcony floor), top of the wall, top of the false front
SZ=(4.9,6.5) if ONE else (8.2,9.8)                   # the sign, bottom and top: where the game hangs it
GW=(1.3,1.7,DK+1.75) if ONE else (1.3,1.9,DK+1.95)   # ground-floor windows: wide, tall, centre height
LZ=-.5 if ONE else 0.
def boards(img,u,v,n):      # clapboards: eight to the picture, each a little different, a shadow under every one
    b=np.floor(v*8);f=v*8-b;rng=np.random.default_rng(5).random(8)[b.astype(int)%8];img=img*(.82+.3*rng)[...,None];img=img*(1-.45*(f>.9))[...,None]*(1-.1*f)[...,None]
    return img*(1-.25*((np.abs((u*3+rng*.7)%1-.5)<.008)))[...,None]
M_wall=K.paint('boards','#854d3d',seed=3,weave=.1,blotch=.3,fn=boards)
def planks(img,u,v,n):
    b=np.floor(u*8);f=u*8-b;rng=np.random.default_rng(8).random(8)[b.astype(int)%8];return img*((.8+.35*rng)*(1-.5*(f>.93)))[...,None]
M_deck=K.paint('deck','#6b5443',seed=4,weave=.12,blotch=.35,fn=planks);M_trim=K.paint('trim','#3b2a22',seed=6,weave=.1,blotch=.3)
def shingle(img,u,v,n):
    r=np.floor(v*10);f=v*10-r;c=(u*8+.5*(r%2))%1;return img*(1-.4*(f>.88))[...,None]*(1-.3*(np.abs(c-.5)>.47))[...,None]
M_roof=K.paint('roof','#4a4038',seed=7,weave=.14,blotch=.4,fn=shingle)
def louv(img,u,v,n):return img*(1-.4*((v*12)%1>.7))[...,None]*(1-.5*((u<.08)|(u>.92)|(v<.04)|(v>.96)))[...,None]
M_door=K.paint('door','#6e3b2c',seed=9,weave=.08,blotch=.2,fn=louv)
M_glass=K.flat('window light','#e6c878',.3,emit=1.4);M_in=K.flat('door light','#94692f',.5,emit=1.);M_dark=K.flat('inside dark','#0a0806',1.);M_brass=K.flat('brass','#b8923a',.4);M_lamp=K.flat('lamp light','#ffd27a',.3,emit=5)
SG=K.picture('sign',globals().get('SIGN'),size_mid=(256,48),size_low=(128,24))
T=1.44
# ---- the building ----
K.bx('Saloon front wall',-WD/2,WD/2,0,.2,0,FF,M_wall,T)
K.bx('Saloon side wall L',WD/2-.2,WD/2,.2,DP,0,G2,M_wall,T);K.bx('Saloon side wall R',-WD/2,-WD/2+.2,.2,DP,0,G2,M_wall,T);K.bx('Saloon back wall',-WD/2+.2,WD/2-.2,DP-.2,DP,0,G2,M_wall,T)
K.bx('Saloon roof',-WD/2,WD/2,.2,DP+.3,G2,G2+.18,M_roof,2.4)
K.bx('Saloon parapet cap',-WD/2-.12,WD/2+.12,-.1,.3,FF,FF+.16,M_trim,T)
K.bx('Saloon crown',-2.6,2.6,-.02,.22,FF+.16,FF+.75,M_wall,T);K.bx('Saloon crown cap',-2.75,2.75,-.1,.3,FF+.75,FF+.9,M_trim,T)
K.bx('Saloon cornice',-WD/2-.06,WD/2+.06,-.08,0,G2-.1,G2+.12,M_trim,T)
for s in(-1,1):K.bx('Saloon corner board '+'LR'[s<0],s*WD/2-.11,s*WD/2+.11,-.04,0,0,FF,M_trim,T)
# ---- doors and windows ----
K.bx('Saloon doorway',-.95,.95,-.012,.03,DK,DK+2.5,M_in)      # lamplight from inside shows through the doorway, as the game's old front had it
K.boxes('Saloon door frame',[((-1.02,-.03,DK+1.25),(.14,.1,2.5)),((1.02,-.03,DK+1.25),(.14,.1,2.5)),((0,-.03,DK+2.57),(2.18,.1,.14))],M_trim,T)
for s in(-1,1):K.bx('Saloon batwing '+'LR'[s<0],s*.06,s*.92,-.1,-.06,DK+.5,DK+1.7,M_door,1.2)
def window(name,x,z,w,h):
    K.bx(name+' glass',x-w/2,x+w/2,-.012,.02,z-h/2,z+h/2,M_glass)
    K.boxes(name+' frame',[((x-w/2-.05,-.03,z),(.1,.09,h+.2)),((x+w/2+.05,-.03,z),(.1,.09,h+.2)),((x,-.03,z+h/2+.05),(w+.2,.09,.1)),((x,-.045,z-h/2-.06),(w+.32,.14,.12)),((x,-.02,z),(.05,.05,h)),((x,-.02,z),(w,.05,.05))],M_trim,T)
for i,x in enumerate((-4.6,-2.6,2.6,4.6)):window('Saloon window %d'%(i+1),x,GW[2],GW[0],GW[1])
if ONE:      # a row of small high windows over the porch roof, and no door: nobody walks out here
    for i,x in enumerate((-5.6,-3.6,-1.6,1.6,3.6,5.6)):window('Saloon high window %d'%(i+1),x,G1+.86,.9,.62)
else:
    for i,x in enumerate((-4.6,-2.6,2.6,4.6)):window('Saloon upper window %d'%(i+1),x,G1+1.75,1.1,1.5)
    K.bx('Saloon balcony door',-.5,.5,-.012,.03,G1,G1+2.1,M_door,1.2)
    K.boxes('Saloon balcony door frame',[((-.56,-.03,G1+1.05),(.12,.09,2.1)),((.56,-.03,G1+1.05),(.12,.09,2.1)),((0,-.03,G1+2.16),(1.24,.09,.12))],M_trim,T)
# ---- the porch, and the balcony over it ----
K.bx('Saloon porch deck',-WD/2-.2,WD/2+.2,-PD,0,0,DK,M_deck,1.6)
K.boxes('Saloon steps',[((0,-PD-.18,DK*.33),(3.2,.36,DK*.66)),((0,-PD-.5,DK*.165),(3.2,.3,DK*.33))],M_deck,1.6)
PX=[-6.6,-3.96,-1.32,1.32,3.96,6.6]
K.boxes('Saloon porch posts',[((x,-PD+.2,(DK+G1-.25)/2),(.16,.16,G1-.25-DK)) for x in PX],M_trim,T)
K.boxes('Saloon post brackets',[((x+s*.22,-PD+.2,G1-.42),(.3,.08,.08),0) for x in PX for s in(-1,1)]+[((x+s*.12,-PD+.2,G1-.6),(.08,.08,.34)) for x in PX for s in(-1,1)],M_trim,T)
K.bx('Saloon balcony floor',-WD/2-.25,WD/2+.25,-PD-.1,0,G1-.25,G1,M_deck,1.6)
K.bx('Saloon balcony fascia',-WD/2-.27,WD/2+.27,-PD-.14,-PD-.08,G1-.33,G1+.04,M_trim,T)
RT=G1+(.8 if ONE else .95)
K.boxes('Saloon rail',[((0,-PD,RT),(WD+.5,.08,.08)),((0,-PD,G1+.12),(WD+.5,.06,.06))]+[((s*(WD/2+.21),-PD/2,RT),(.08,PD,.08)) for s in(-1,1)]+[((s*(WD/2+.21),-PD/2,G1+.12),(.06,PD,.06)) for s in(-1,1)],M_trim,T)
nb=q(70,0);ns=q(15,0)
if nb:K.boxes('Saloon balusters',[((-WD/2-.2+(WD+.4)*(i+.5)/nb,-PD,(G1+RT)/2),(.045,.045,RT-G1)) for i in range(nb)]+[((s*(WD/2+.21),-PD*(i+.5)/ns,(G1+RT)/2),(.045,.045,RT-G1)) for s in(-1,1) for i in range(ns)],M_trim,T)
else:K.boxes('Saloon balusters',[((0,-PD,(G1+RT)/2),(WD+.5,.02,RT-G1-.2))]+[((s*(WD/2+.21),-PD/2,(G1+RT)/2),(.02,PD,RT-G1-.2)) for s in(-1,1)],M_trim,.5)
if not ONE:
    K.boxes('Saloon balcony posts',[((x,-PD+.2,(G1+7.45)/2),(.13,.13,7.45-G1)) for x in PX],M_trim,T)
    K.box('Saloon balcony roof',(0,-PD/2-.1,7.62),(WD+.7,PD+.5,.1),M_roof,2.4,0,-.09)
# ---- the sign, on the false front ----
K.bx('Saloon sign',-4.3,4.3,-.07,-.01,SZ[0],SZ[1],M_trim,T)
o=K.bx('Saloon sign face',-4.22,4.22,-.085,-.07,SZ[0]+.08,SZ[1]-.08,SG,1)
uv=o.data.uv_layers[0]
for p in o.data.polygons:
    for li in p.loop_indices:
        co=o.data.vertices[o.data.loops[li].vertex_index].co;uv.data[li].uv=((co.x+4.22)/8.44,(co.z-SZ[0]-.08)/1.44)
# ---- lamps on the two posts by the door, a hitching rail in the street ----
for s in(-1,1):
    x=s*1.32;y=-PD+.2-.3;bf=None
    K.boxes('Saloon lamp arm '+'LR'[s<0],[((x,-PD+.2-.17,3.2+LZ),(.03,.34,.03)),((x,y,3.1+LZ),(.012,.012,.2))],M_brass)
    K.lathe('Saloon lamp '+'LR'[s<0],[(2.62+LZ,.05,.05,x,y),(2.66+LZ,.085,.085,x,y),(2.7+LZ,.07,.07,x,y),(2.92+LZ,.085,.085,x,y),(2.96+LZ,.1,.1,x,y),(3.0+LZ,.03,.03,x,y)],8,M_brass,None,True,True,(1,1),4)
    K.lathe('Saloon lamp glass '+'LR'[s<0],[(2.705+LZ,.072,.072,x,y),(2.915+LZ,.087,.087,x,y)],8,M_lamp,None,False,False,(1,1),4)
K.boxes('Saloon hitching rail',[((-4.6,-PD-1.5,.55),(.14,.14,1.1)),((-1.9,-PD-1.5,.55),(.14,.14,1.1)),((-3.25,-PD-1.5,1.0),(3.1,.1,.1))],M_trim,T)
K.boxes('Saloon hitching rail 2',[((4.6,-PD-1.5,.55),(.14,.14,1.1)),((1.9,-PD-1.5,.55),(.14,.14,1.1)),((3.25,-PD-1.5,1.0),(3.1,.1,.1))],M_trim,T)
result=K.finish(40)
EXPLODE=[('sign',(0,-2.,1.6)),('crown',(0,0,1.2)),('parapet',(0,0,1.0)),('balcony roof',(0,-3.5,2.2)),('balcony posts',(0,-3.5,1.2)),('rail',(0,-5,.6)),('baluster',(0,-5,.6)),('balcony floor',(0,-3.5,0)),('balcony fascia',(0,-3.5,0)),
 ('porch posts',(0,-3.5,-1.4)),('bracket',(0,-3.5,-1.4)),('lamp',(0,-3.5,-1.4)),('porch deck',(0,-3.5,-2.2)),('steps',(0,-3.5,-2.2)),('hitching',(0,-3.5,-2.2)),('batwing',(0,-1.2,0)),('window',(0,-.6,0)),('door',(0,-.6,0)),('roof',(0,2,1.2)),('side wall L',(1.5,1,0)),('side wall R',(-1.5,1,0)),('back wall',(0,3,0)),('cornice',(0,-.3,0)),('corner',(0,-.3,0))]
