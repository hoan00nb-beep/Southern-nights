# The cat. Its look is the game's own (a dark grey cat, yellow-green eyes with slit pupils, a pink nose, a tail held up).
# Proportions checked against the reference cat: back 55% of body length, head top 72%, width 27%, tail half the body.
import bpy,math,numpy as np
from mathutils import Vector,Matrix
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
LV=globals().get('LEVEL','hi');K=KM.Kit('Cat',LV,low={'fur':(16,16)},mid={'fur':(32,32)});L=K.L;q=K.q;C=K.C
B=.54                                  # nose to rump
def fur(img,u,v,n):                     # short strokes all running the same way
    s_=.5+.5*np.sin(u*90+6*n+v*7);return img*(.82+.3*s_*n)[...,None]
M_fur=K.paint('fur','#2b292f',seed=3,weave=.2,blotch=.3,fn=fur);M_muz=K.flat('muzzle','#3a373e',.9);M_nose=K.flat('nose','#66333a',.5)
M_eye=K.flat('eye','#b8c742',.3,emit=1.2);M_pup=K.flat('pupil','#050505',.3);M_ear=K.flat('inner ear','#4a3a40',.9);M_whisk=K.flat('whisker','#c9c9c9',.5)
HD=Vector((0,-.235,.30))
K.ftube('Cat body',[(0,.215,.2),(0,.16,.205),(0,.06,.2),(0,-.05,.205),(0,-.125,.215),(0,-.175,.232)],[(.04,.045),(.068,.078),(.07,.08),(.066,.078),(.06,.072),(.042,.048)],q(18,6),M_fur,True,(2,2),keep=[0,1,4,5])
K.ftube('Cat neck',[(0,-.15,.232),(0,-.19,.262),(0,-.215,.285)],[(.046,.05),(.043,.046),(.042,.044)],q(12,5),M_fur,True)
K.ball('Cat head',tuple(HD),1,M_fur,14,10,(.066,.062,.058))
K.ball('Cat muzzle',tuple(HD+Vector((0,-.047,-.018))),1,M_muz,10,6,(.029,.026,.021))
K.ball('Cat nose',tuple(HD+Vector((0,-.073,-.007))),1,M_nose,8,5,(.0065,.004,.0045))
for s in(-1,1):
    n_='LR'[s<0]
    bf=K.names();b=HD+Vector((s*.037,.006,.036))
    K.ftube('Cat ear '+n_,[tuple(b),tuple(b+Vector((0,0,.03))),tuple(b+Vector((0,.002,.058)))],[(.024,.013),(.016,.008),(.002,.001)],q(8,4),M_fur,True,xa=(1,0,0))
    if not K.LOW:K.ftube('Cat inner ear '+n_,[tuple(b+Vector((0,-.006,.006))),tuple(b+Vector((0,-.004,.03))),tuple(b+Vector((0,-.002,.05)))],[(.017,.006),(.011,.004),(.002,.001)],q(6,3),M_ear,True)
    K.move(bf,Matrix.Translation(b)@Matrix.Rotation(s*.28,4,'Y')@Matrix.Translation(-b))
    e=HD+Vector((s*.026,-.052,.009));K.ball('Cat eye '+n_,tuple(e),1,M_eye,10,6,(.0125,.007,.0115))
    K.ball('Cat pupil '+n_,tuple(e+Vector((0,-.006,0))),1,M_pup,6,5,(.0034,.003,.0105))
    # front leg: upper, lower, paw
    K.ftube('Cat upper foreleg '+n_,[(s*.036,-.115,.19),(s*.036,-.112,.14),(s*.035,-.108,.1)],[(.026,.03),(.022,.025),(.019,.02)],q(10,4),M_fur,True)
    K.ftube('Cat lower foreleg '+n_,[(s*.035,-.108,.108),(s*.034,-.104,.06),(s*.034,-.103,.018)],[(.018,.019),(.016,.017),(.015,.016)],q(10,4),M_fur,True)
    K.ball('Cat forepaw '+n_,(s*.034,-.112,.013),1,M_fur,8,5,(.02,.028,.014))
    # hind leg: thigh, shin, foot, paw
    K.ftube('Cat thigh '+n_,[(s*.042,.15,.2),(s*.047,.135,.15),(s*.046,.118,.105)],[(.03,.044),(.027,.036),(.02,.023)],q(10,4),M_fur,True)
    K.ftube('Cat shin '+n_,[(s*.046,.118,.112),(s*.044,.155,.09),(s*.042,.185,.07)],[(.018,.02),(.016,.017),(.014,.015)],q(10,4),M_fur,True)
    K.ftube('Cat hind foot '+n_,[(s*.042,.185,.075),(s*.041,.178,.04),(s*.04,.168,.018)],[(.014,.015),(.013,.014),(.014,.014)],q(8,4),M_fur,True)
    K.ball('Cat hind paw '+n_,(s*.04,.158,.013),1,M_fur,8,5,(.02,.03,.014))
    if not K.LOW and not K.MID:
        for w in range(3):K.strip('Cat whisker %s%d'%(n_,w),[tuple(HD+Vector((s*.022,-.066,-.02))),tuple(HD+Vector((s*.085,-.07+.012*w,-.014-.012*w+.012)))],.0012,M_whisk,.0006,[(0,0,1)]*2)
# the tail, held up and curling over at the tip: six joints
T=[(0,.215+.13*math.sin(2.4*u),.21+.3*u*(1.15-.35*u)) for u in [i/6 for i in range(7)]]
K.ftube('Cat tail',T,[.0185-.0013*i for i in range(7)],q(8,4),M_fur,True,(1,3),keep=[0,2,4,6])
result=K.finish(70)
EXPLODE=[('ear',(0,-.0,.1)),('eye',(0,0,.1)),('pupil',(0,0,.1)),('head',(0,0,.1)),('muzzle',(0,0,.1)),('nose',(0,0,.1)),('whisker',(0,0,.1)),('neck',(0,0,.05)),('tail',(0,.12,.06)),
 ('foreleg',(0,0,-.08)),('forepaw',(0,0,-.13)),('thigh',(0,0,-.06)),('shin',(0,0,-.1)),('hind foot',(0,0,-.14)),('hind paw',(0,0,-.18))]
FACE=((-.25,-.75,.36),(0,-.2,.29),80)
