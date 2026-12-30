# The man in the cabin and Crimson Jack: bodies only (the game keeps drawing their heads). Blueprint: cabin_and_jack_blueprint.md
# In Blender:  g=build('cab')  /  g=build('jack')  /  g=build('cab',export=True)
import bpy,math,re,numpy as np
from mathutils import Vector,Matrix
M=r"C:\Users\YOU\Documents\SouthernNights\models"
IN=1/39.3701
def who(tag,hip_in,sh_in,head_in,**k):
    h=hip_in*IN/.86;d=dict(tag=tag,h=h,sw=sh_in*IN,hs=head_in/12.085/h,f=(.12305,.15345,.13));d.update(k);return d
SHEETS=dict(
 cab=who('Cab',33.86,16.93,13.53,skin='#cdb9a8',hair='#1a1412',eyes=0,lids=0,brows=0,fat=0,td=.92,tw=.88,limb=.86,seed=41,hand=1.1,
    face=dict(age=2,gaunt=1.0,brow=0,nose=1,chin=.4,taper=.2),
    out=dict(top='coat',coat='#8f9aa8',stripe=14,shirt='#c9bd9f',pants='#c9bd9f',weave=.05,buttons=6,btn='#e8e2d0',hem=-.035,belly=.2,boot='shoe',leather='#bfb393',acc=dict())),
 jack=who('Jack',35.89,17.94,13.53,skin='#d6ad8e',hair='#141010',eyes=0,lids=0,brows=0,fat=0,td=1.0,tw=.86,limb=.95,seed=43,hand=1.05,
    face=dict(age=1,gaunt=.6,brow=.3,nose=1,chin=.5,taper=.3),
    out=dict(top='jacket',coat='#800b0d',shirt='#dbd4c2',pants='#131111',weave=.08,gap=.36,hem=.0,belly=.2,boot='shoe',leather='#0f0d0d',acc=dict())))
def common(g):
    L=g['L'];C=g['C']
    for o in list(C.objects):      # the game draws their heads
        n=' '+o.name.lower()+' '
        if any(k in n for k in(' head',' ear ',' eye ',' hair',' nose',' brow',' neck ')) and 'collar' not in n:bpy.data.objects.remove(o,do_unlink=True)
def cab(g):
    L=g['L'];C=g['C'];H=g['H'];S=g['S'];SHZ=g['SHZ'];JO=g['JO'];TAG=g['TAG'];AN=g['AN'];LX=g['LX'];P=g['P'];HIP=g['HIP'];th_=g['th_'];KN=g['KN']
    on=g['on'];tor=g['tor'];bz=g['bz'];flat=g['flat'];tube=g['tube'];ball=g['ball'];strip=g['strip'];lathe=g['lathe'];swing=g['swing'];names=g['names'];pi=math.pi
    M_a=flat('bandage','#c9bd9f',.95);M_b=flat('bandage dark','#a99d7c',.95);M_bl=flat('old blood','#45100e',.9);M_wet=flat('wet blood','#6a1512',.5);M_th=flat('thread','#1a1412',.9);M_pa=flat('paper','#e6dfc8',.9)
    def patch(name,a0,a1,z0,z1,m,off=.0045*H,n=4,wob=0):
        L.grid(TAG+' '+name,[[on(a0+(a1-a0)*i/(n-1)+wob*math.sin(j*2.3+i),z0+(z1-z0)*j/(n-1)+wob*.5*H*math.sin(i*1.9),JO+off) for i in range(n)] for j in range(n)],C,m,False)
    for k,(a0,a1,z0,z1) in enumerate(((-.45,.1,.3,.4),(.1,.55,.1,.2),(1.2,1.75,.16,.3),(pi-.3,pi+.35,.24,.37),(-1.15,-.7,.4,.47))):patch('stain %d'%k,a0,a1,bz(z0),bz(z1),M_bl,wob=.04)
    patch('wet stain',-.25,.2,bz(.465),bz(.5),M_wet,.0055*H,3,.03)
    for k,(a,z,tilt) in enumerate(((.5,.33,.5),(-.75,.2,-.4),(pi+.6,.3,.3))):
        p0=Vector(on(a-.1,bz(z)-tilt*.03*H,JO+.006*H));p1=Vector(on(a+.1,bz(z)+tilt*.03*H,JO+.006*H));nr=[(math.sin(a),-math.cos(a),0)]*2
        strip(TAG+' tear %d'%k,[p0,p1],.006*H,M_th,.0015,nr)
        for i in range(4):
            c=p0+(p1-p0)*((i+.5)/4);tube(TAG+' tear stitch %d%d'%(k,i),[c+Vector((0,0,.012*H)),c-Vector((0,0,.012*H))],[.0018*H]*2,4,M_th,False)
    # ---- legs: bandage wound from hip to ankle ----
    for s in(-1,1):
        n_='LR'[s<0];x=s*LX
        for seg,z0,z1,r0,r1 in(('thigh',HIP-.05*H,KN+.02*H,th_*1.12,th_*.9),('shin',KN-.03*H,AN+.03*H,th_*.85,th_*.75)):
            for i in range(7):
                t=(i+.5)/7;z=z0+(z1-z0)*t;r=(r0+(r1-r0)*t)*1.07;dz=.026*H;tl=.012*H*(1 if i%2 else -1)
                lathe(TAG+' %s wrap %s%d'%(seg,n_,i),[(z-dz,r,r,x+tl*.15,-.003*H-tl*.5),(z,r*1.03,r*1.03,x,-.003*H),(z+dz,r,r,x-tl*.15,-.003*H+tl*.5)],10,M_b if i%2 else M_a,lown=6)
        for i in range(2):lathe(TAG+' shoe wrap %s%d'%(n_,i),[(AN-.012*H+.022*H*i,th_*.8,th_*.92,x,-.012*H),(AN+.008*H+.022*H*i,th_*.78,th_*.86,x,-.008*H)],10,M_a if i else M_b,lown=6)
    tube(TAG+' shoe loose end L',[(LX+th_*.7,.01*H,AN),(LX+th_*1.3,.03*H,AN-.03*H),(LX+th_*1.6,.07*H,AN-.045*H)],[(.012*H,.003*H)]*3,4,M_a)
    # ---- forearms: four turns at each wrist; paper on a string (left), pencil stub (right) ----
    for s in(-1,1):
        n_='LR'[s<0];bf=names();wr=Vector((s*(S+.034*H),-.012*H,SHZ-.58*H));ar=.03*H
        for i in range(4):lathe(TAG+' cuff wrap %s%d'%(n_,i),[(wr.z+.004*H+.02*H*i,ar*(1.02+.04*i),ar*(1.02+.04*i),wr.x,wr.y),(wr.z+.026*H+.02*H*i,ar*(1.05+.04*i),ar*(1.05+.04*i),wr.x,wr.y)],10,M_a if i%2 else M_b,lown=6)
        if s>0:
            tube(TAG+' cuff string L',[wr+Vector((0,-ar,.01*H)),wr+Vector((0,-ar-.004,-.07*H))],[.0016*H]*2,4,M_th,False)
            c=wr+Vector((0,-ar-.005,-.11*H));L.grid(TAG+' cuff paper L',[[(c.x-.03*H+.06*H*i/2,c.y-.002*((i+j)%2),c.z-.04*H+.08*H*j/2) for i in range(3)] for j in range(3)],C,M_pa,True)
        else:
            tube(TAG+' cuff pencil R',[wr+Vector((-ar*1.1,0,.0)),wr+Vector((-ar*1.1,0,.075*H))],[.0045*H,.0045*H],5,flat('pencil','#b08a2a',.6));tube(TAG+' cuff pencil tip R',[wr+Vector((-ar*1.1,0,.075*H)),wr+Vector((-ar*1.1,0,.09*H))],[.0045*H,.0008*H],5,flat('pencil tip','#2a2420',.6))
        swing(bf,s)
def jack(g):
    L=g['L'];C=g['C'];H=g['H'];S=g['S'];SHZ=g['SHZ'];JO=g['JO'];TAG=g['TAG'];AN=g['AN'];LX=g['LX'];P=g['P'];HIP=g['HIP'];th_=g['th_'];KN=g['KN']
    on=g['on'];tor=g['tor'];bz=g['bz'];flat=g['flat'];tube=g['tube'];ball=g['ball'];strip=g['strip'];lathe=g['lathe'];swing=g['swing'];names=g['names'];pi=math.pi
    M_lap=flat('lapel','#14090a',.45);M_col=flat('high collar','#66090a',.8);M_bk=flat('black','#0d0b0b',.5);M_gold=L.mat(TAG+' gold',rgb=L.srgb2lin(L.hexrgb('#d9a83a')),rough=.3);M_red=flat('stripe','#800b0d',.8)
    for s in(-1,1):
        P_=[on(s*.16,bz(.46),JO+.006*H),on(s*.4,bz(.41),JO+.008*H),on(s*.38,bz(.27),JO+.007*H),on(s*.34,bz(.1),JO+.006*H)]
        strip(TAG+' lapel '+'LR'[s<0],P_,[.03*H,.075*H,.05*H,.012*H],M_lap,.004,[(math.sin(s*.3),-math.cos(s*.3),0)]*4)
        for k_ in range(2):ball(TAG+' button %s%d'%('LR'[s<0],k_),on(s*.44,bz(.17-.09*k_),JO+.006*H),.011*H,M_gold,10,6,(1,.5,1))
    lathe(TAG+' high collar',[(bz(.5),.085*H,.078*H,0,.014*H),(bz(.55),.082*H,.08*H,0,.02*H),(bz(.6),.1*H,.098*H,0,.03*H),(bz(.625),.118*H,.112*H,0,.038*H)],20,M_col,None,False,False,(1,1),8,False,.9,2*pi-.9)
    for s in(-1,1):ball(TAG+' bow %s'%('LR'[s<0]),on(s*.2,bz(.49),.016*H),.03*H,M_bk,8,5,(1.25,.45,.8))
    ball(TAG+' bow knot',on(0,bz(.49),.02*H),.014*H,M_bk,8,5)
    for k_ in range(3):ball(TAG+' stud %d'%k_,on(0,bz(.42-.07*k_),.006*H),.006*H,M_bk,6,4)
    for s in(-1,1):
        n_='LR'[s<0];bf=names()
        tube(TAG+' shoulder point '+n_,[(s*(S-.01*H),0,SHZ+.02*H),(s*(S+.05*H),0,SHZ+.035*H),(s*(S+.1*H),0,SHZ+.045*H)],[(.05*H,.06*H),(.03*H,.04*H),(.003*H,.003*H)],6,L.mat(TAG+' point',rgb=L.srgb2lin(L.hexrgb('#800b0d')),rough=.8))
        swing(bf,s)
        x=s*LX
        strip(TAG+' thigh stripe '+n_,[(x+s*th_*1.0,0,HIP-.06*H),(x+s*th_*.9,0,KN)],.012*H,M_red,.002,[(s,0,0)]*2)
        strip(TAG+' shin stripe '+n_,[(x+s*th_*.84,0,KN-.02*H),(x+s*th_*.74,0,AN+.03*H)],.012*H,M_red,.002,[(s,0,0)]*2)
def build(which='cab',level='mid',export=False):
    src=open(M+r"\man.py").read()
    g={'WHO':SHEETS[which],'MID':level=='mid','LOW':level=='low','EXPORT':export}
    exec(compile(src,'man.py','exec'),g);common(g);(cab if which=='cab' else jack)(g)
    L=g['L'];C=g['C'];L.shade_all(C)
    for o in C.objects:
        if o.type=='MESH' and hasattr(o.data,'set_sharp_from_angle'):o.data.set_sharp_from_angle(angle=math.radians(66))
    st=L.stats(C);g['stats']={k_:st[k_] for k_ in('parts','verts','tris')};return g
