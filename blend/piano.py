# The saloon piano, the one nobody is playing. It fills the same space as the game's piano (1.79 wide, 1.5 tall, .83 deep).
# Layout and proportions measured off the "Saloon - Piano" reference: key tops 47.5% of the height, keyboard shelf standing out 35% of the depth,
# the lid overhanging the case 5.7% a side, a ledge for music above the keys, two turned legs under the shelf, a plinth with feet.
import bpy,math,numpy as np
from mathutils import Vector,Matrix
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
LV=globals().get('LEVEL','hi');K=KM.Kit('Piano',LV,low={'wood':(32,32),'panel':(32,32),'keys':(64,8)},mid={'wood':(64,64),'panel':(64,64),'keys':(256,16)});L=K.L;q=K.q;C=K.C
W,H,D=1.79,1.5,.83;CW=W*.888/2          # half width of the case
KY=.7125;YB=D/2;YF=YB-.54               # key tops; back of the case; front of the case (y, toward the player is -y)
def grain(img,u,v,n):
    g=.5+.5*np.sin(v*70+9*n+3*np.sin(u*6));return img*(.8+.3*g*n+.08)[...,None]
M_wood=K.paint('wood','#5e4032',seed=3,weave=.08,blotch=.3,fn=grain,rough=.55)
def panel(img,u,v,n):
    img=grain(img,u,v,n);e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));return img*((1-.35*((e>.06)&(e<.085)))*(1+.06*(e>.085)))[...,None]
M_panel=K.paint('panel','#553a2e',seed=5,weave=.08,blotch=.3,fn=panel,rough=.5)
M_ivory=K.flat('ivory','#d9c7a8',.4);M_ebony=K.flat('ebony','#1a1614',.35);M_brass=K.flat('brass','#b8923a',.35);M_felt=K.flat('felt','#7a1f1c',.95);M_wax=K.flat('candle','#e6dcc0',.6);M_flame=K.flat('flame','#ffcf70',.4,emit=4)
# ---- the case ----
K.bx('Piano plinth',-CW-.02,CW+.02,YF-.03,YB,0,.09,M_wood,1.2)
for s in(-1,1):K.bx('Piano foot '+'LR'[s<0],s*CW-.07,s*CW+.07,YF-.29,YF-.02,0,.075,M_wood,1.2)
K.bx('Piano lower panel',-CW+.07,CW-.07,YF+.03,YF+.06,.09,.56,M_panel,(CW-.07)*2)
for s in(-1,1):K.bx('Piano side '+'LR'[s<0],s*CW-.035*(1+s),s*CW+.035*(1-s),YF,YB,.09,1.31,M_wood,1.2)
K.bx('Piano back',-CW,CW,YB-.03,YB,.09,1.31,M_wood,1.2)
K.bx('Piano keybed',-CW,CW,YF-.29,YF+.03,.56,KY-.022,M_wood,1.2)
for s in(-1,1):
    K.bx('Piano cheek '+'LR'[s<0],s*(CW-.035)-.035,s*(CW-.035)+.035,YF-.29,YF,KY-.022,KY+.07,M_wood,1.2)
    K.lathe('Piano leg '+'LR'[s<0],[(.075,.04,.04,s*(CW-.07),YF-.22),(.12,.05,.05,s*(CW-.07),YF-.22),(.2,.028,.028,s*(CW-.07),YF-.22),(.32,.045,.045,s*(CW-.07),YF-.22),(.44,.03,.03,s*(CW-.07),YF-.22),(.52,.05,.05,s*(CW-.07),YF-.22),(.56,.045,.045,s*(CW-.07),YF-.22)],12,M_wood,None,False,False,(1,1),6)
K.bx('Piano upper panel',-CW+.07,CW-.07,YF+.02,YF+.05,KY+.09,1.31,M_panel,(CW-.07)*2)
K.bx('Piano music ledge',-CW*.82,CW*.82,YF-.035,YF+.03,1.03,1.06,M_wood,1.2)
K.bx('Piano frieze',-CW-.01,CW+.01,YF-.01,YB,1.31,1.44,M_wood,1.2)
K.bx('Piano lid',-W/2,W/2,YF-.05,YB+.02,1.44,1.5,M_wood,1.2)
K.box('Piano fallboard',(0,YF+.012,KY+.045),(CW*2-.14,.02,.1),M_wood,1.2,0,-.18)
K.bx('Piano felt strip',-CW+.07,CW-.07,YF-.012,YF+.004,KY-.004,KY+.004,M_felt)
# ---- 52 white keys and 36 black ----
KW=(CW*2-.14)/52;x0=-CW+.07;whites=[];blacks=[]
for i in range(52):whites.append(((x0+KW*(i+.5),YF-.105,KY-.011),(KW*.94,.2,.022)))
for i in range(51):
    if (i%7) in(1,4):continue          # no black key between B-C and E-F (the keyboard starts on A)
    blacks.append(((x0+KW*(i+1),YF-.062,KY+.006),(KW*.55,.115,.02)))
if K.LOW:
    def keys(img,u,v,n):
        img=np.ones_like(img)*np.array(L.hexrgb('#d9c7a8'),np.float32);k=(u*52)%1;img=img*(1-.6*((k<.06)|(k>.94)))[...,None]
        for i in range(51):
            if (i%7) in(1,4):continue
            m_=(np.abs(u*52-(i+1))<.28)&(v<.6);img=np.where(m_[...,None],np.array(L.hexrgb('#1a1614'),np.float32),img)
        return img
    K.bx('Piano keys',x0,x0+KW*52,YF-.205,YF-.005,KY-.022,KY,K.paint('keys','#d9c7a8',fn=keys,w=512,h=64),100)
    o=bpy.data.objects[L.NAME('Piano keys')];uv=o.data.uv_layers[0]
    for p in o.data.polygons:      # the top face shows the whole keyboard once
        if p.normal.z>.9:
            for li in p.loop_indices:
                co=o.data.vertices[o.data.loops[li].vertex_index].co;uv.data[li].uv=((co.x-x0)/(KW*52),(co.y-(YF-.205))/.2)
else:
    K.boxes('Piano white keys',whites,M_ivory);K.boxes('Piano black keys',blacks,M_ebony)
# ---- pedals, sconces with candles ----
for s in(-1,1):
    K.box('Piano pedal '+'LR'[s<0],(s*.07,YF-.1,.05),(.05,.12,.014),M_brass,1,0,.25)
    bf=K.names();px=s*CW*.62;py=YF-.02
    K.tube('Piano sconce arm '+'LR'[s<0],[(px,YF+.02,1.16),(px,py-.06,1.15),(px,py-.1,1.18)],[.008,.008,.008],8,M_brass,True)
    K.lathe('Piano sconce cup '+'LR'[s<0],[(1.18,.012,.012,px,py-.1),(1.19,.03,.03,px,py-.1),(1.2,.032,.032,px,py-.1)],10,M_brass,None,True,False,(1,1),5)
    K.lathe('Piano candle '+'LR'[s<0],[(1.2,.011,.011,px,py-.1),(1.3,.011,.011,px,py-.1)],8,M_wax,None,False,True,(1,1),4)
    K.ball('Piano flame '+'LR'[s<0],(px,py-.1,1.325),1,M_flame,8,6,(.009,.009,.022))
result=K.finish(40)
EXPLODE=[('lid',(0,0,.3)),('frieze',(0,0,.18)),('upper panel',(0,-.5,.0)),('music ledge',(0,-.7,0)),('fallboard',(0,-.5,.12)),('white keys',(0,-.45,0)),('black keys',(0,-.45,.12)),('keys',(0,-.45,0)),('felt',(0,-.3,.06)),
 ('keybed',(0,-.25,0)),('cheek',(0,-.25,0)),('leg',(0,-.35,-.0)),('lower panel',(0,-.5,0)),('pedal',(0,-.5,0)),('foot',(0,-.3,0)),('sconce',(0,-.75,.1)),('candle',(0,-.75,.16)),('flame',(0,-.75,.2)),('side L',(.3,0,0)),('side R',(-.3,0,0)),('back',(0,.3,0))]
