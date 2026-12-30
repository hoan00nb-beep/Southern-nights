# The cat, upgraded: shaped pieces to hang on the points the game already moves. Blueprint: cat2_blueprint.md
# Each long piece runs down -z from its own origin (the game stretches it between two moving points); +x is the belly side of the body and the back side of a leg.
import bpy,math
from mathutils import Vector
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
LV=globals().get('LEVEL','mid');K=KM.Kit('Cat2',LV,low={'fur':(16,16)},mid={'fur':(32,32)});L=K.L;q=K.q;C=K.C
import numpy as np
def fur(img,u,v,n):
    s_=.5+.5*np.sin(u*90+6*n+v*7);return img*(.82+.3*s_*n)[...,None]
M=K.paint('fur','#2b292f',seed=3,weave=.2,blotch=.3,fn=fur)
Z=[0,-.03,-.09,-.17,-.25,-.31,-.36];XO=[0,0,.004,-.006,0,.008,.004];RA=[(.03,.028),(.066,.06),(.07,.058),(.056,.05),(.066,.053),(.074,.056),(.044,.04)]
K.ftube('Cat2 body',[(XO[i],0,Z[i]) for i in range(7)],RA,q(14,8),M,True,(2,2),xa=(1,0,0))
for s in(-1,1):
    K.ball('Cat2 blade '+'LR'[s<0],(-.045,s*.03,-.285),1,M,8,5,(.02,.02,.042));K.ball('Cat2 hipbone '+'LR'[s<0],(-.042,s*.032,-.065),1,M,8,5,(.02,.022,.036))
for i,y in enumerate((-.032,-.016,0,.016,.032)):
    K.ftube('Cat2 ruff %d'%i,[(.056,y,-.325),(.075,y*1.15,-.34),(.092+.006*(i%2),y*1.3,-.352)],[(.016,.013),(.01,.008),(.0015,.0015)],5,M,True,xa=(0,1,0))
K.ftube('Cat2 fore',[(0,0,.005),(.008,0,-.06),(.013,0,-.085),(0,0,-.13),(-.004,0,-.19)],[(.03,.026),(.024,.021),(.021,.018),(.0165,.0155),(.015,.015)],q(8,6),M,True,(1,2),xa=(1,0,0))
K.ftube('Cat2 hind',[(0,0,.012),(-.02,0,-.05),(-.028,0,-.085),(.02,0,-.135),(.012,0,-.19)],[(.05,.032),(.04,.028),(.026,.022),(.017,.016),(.0145,.0145)],q(8,6),M,True,(1,2),xa=(1,0,0))
K.ball('Cat2 paw',(0,0,0),1,M,8,5,(.02,.03,.014))
for i,x in enumerate((-.012,0,.012)):K.ball('Cat2 paw toe %d'%i,(x,-.027-.003*(i==1),-.003),1,M,6,4,(.0085,.011,.009))
K.ball('Cat2 haunch',(0,0,0),1,M,10,6,(.034,.07,.06));K.ball('Cat2 haunch knee',(.004,-.056,-.02),1,M,8,5,(.024,.03,.03))
result=K.finish(70)
def grp(name):
    n=name.lower()
    for k in('fore','hind','paw','haunch'):
        if ' '+k in n:return k,''
    return 'body',''
