# The woman in the water, version A: our own siren (siren.py), rebuilt toward Rosie's design and our concept sheet. Blueprint: siren_A_blueprint.md
# In Blender:  g=build('mid')  /  g=build('export')
import bpy,math,re,numpy as np
from mathutils import Vector,Matrix
M=r"C:\Users\YOU\Documents\SouthernNights\models"
def extras(g):
    K=g['K'];L=g['L'];C=g['C'];W=g['W'];HC=g['HC'];RX=g['RX'];RY=g['RY'];RZ=g['RZ'];TOR=g['TOR'];SX=g['SX'];SZ=g['SZ'];pi=math.pi;q=g['q'];T='SirenA '
    for o in list(C.objects):
        if 'weed mantle' in o.name or 'weed fringe' in o.name:bpy.data.objects.remove(o,do_unlink=True)
    def tor(z):
        for (z0,a0,b0,x0,y0),(z1,a1,b1,x1,y1) in zip(TOR[:-1],TOR[1:]):
            if z<=z1:
                t=max(0.,min(1.,(z-z0)/max(1e-6,z1-z0)));return a0+(a1-a0)*t,b0+(b1-b0)*t,x0+(x1-x0)*t,y0+(y1-y0)*t
        return TOR[-1][1:]
    def on(a,z,off=0.):
        rx,ry,cx,cy=tor(z);return (cx+math.sin(a)*(rx+off),cy-math.cos(a)*(ry+off),z)
    M_bone=K.flat('bone','#c9c2a0',.7);M_weed=g['M_weed'];M_fin=g['M_fin']
    # ---- the rib cage shows: five ribs a side, a breastbone, collar bones ----
    for i in range(5):
        z0=W+.135+.047*i
        for s in(-1,1):
            pts=[on(s*(.2+2.25*j/9),z0-.04*(1-j/9)**1.5,.003) for j in range(10)]
            K.tube(T+'rib %s%d'%('LR'[s<0],i),pts,[.0085+.004*math.sin(pi*j/9) for j in range(10)],6,M_bone,True,(1,2),keep=[0,3,6,9])
    K.tube(T+'breastbone',[on(0,W+.08,.004),on(0,W+.2,.006),on(0,W+.36,.005)],[.01,.016,.013],6,M_bone,True)
    for s in(-1,1):K.tube(T+'collar bone '+'LR'[s<0],[on(s*.12,W+.395,.006),(s*.1,-.085,W+.42),(s*(SX-.03),-.03,SZ-.015)],[.011,.009,.012],6,M_bone,True)
    K.lathe(T+'weed collar',[(W+.44,.13,.09,0,.014),(W+.475,.1,.075,0,.018),(W+.505,.062,.056,0,.02)],q(28,10),M_weed,lambda a,z,k:1+.06*math.sin(7*a+.6),False,False,(3,1),lown=8)
    # ---- gator scutes down her back ----
    for i in range(7):
        z=W+.06+.055*i;rx,ry,cx,cy=tor(z);y=cy+ry;h=.035+.02*math.sin(pi*i/6)
        K.grid(T+'scute %d'%i,[[(-.022,y-.004,z-.02),(.022,y-.004,z-.02)],[(0,y+h,z+.012),(0,y+h,z+.012)],[(-.016,y-.004,z+.03),(.016,y-.004,z+.03)]],M_fin,False)
    # ---- the ring of tendrils turning round her, below the waist (Rosie's swirl, ours in weed) ----
    for i in range(9):
        a0=2*pi*i/9+.3*math.sin(i*2.1);n=9;pts=[];rad=[]
        for j in range(n):
            t=j/(n-1);r=.2+.85*t**1.15;a=a0+1.75*t+.25*math.sin(i+3*t);z=W-.04-.31*t+.06*math.sin(i*1.7+4*t)
            pts.append((math.sin(a)*r,.02-math.cos(a)*r*.92,z));rad.append(.034*(1-t)**.8+.005)
        K.tube(T+'tendril %d'%i,pts,rad,6,M_weed,True,(1,5),keep=[0,2,4,6,8])
    # ---- what the drowned men left: a chain round her neck with a watch, a ring and a key on it ----
    M_br=K.flat('brass','#b08d3c',.4);M_au=K.flat('gold','#d8b24a',.3);M_fe=K.flat('iron','#4a4a48',.6)
    ch=[];nn=14
    for j in range(nn+1):
        a=-pi*.92+2*pi*.92*j/nn;front=math.cos(a);z=W+.47-.1*max(0.,front)**1.5;ch.append(on(a,z,.012 if z<W+.46 else -.03))
    K.tube(T+'neck chain',ch,[.0045]*(nn+1),4,M_br,False,(1,6),keep=list(range(0,nn+1,2)))
    c0=Vector(on(0,W+.365,.02));K.ball(T+'watch',tuple(c0),.03,M_br,10,6,(1,.4,1));K.ball(T+'watch face',tuple(c0+Vector((0,-.011,0))),.022,K.flat('watch face','#e6e0c8',.5),8,5,(1,.25,1))
    c1=Vector(on(-.42,W+.385,.016));K.lathe(T+'drowned ring',[(c1.z-.004,.014,.014,c1.x,c1.y),(c1.z+.004,.014,.014,c1.x,c1.y)],8,M_au,lown=5)
    c2=Vector(on(.42,W+.39,.016));K.tube(T+'key',[tuple(c2),tuple(c2+Vector((0,0,-.055)))],[.004,.004],4,M_fe,True);K.ball(T+'key bow',tuple(c2+Vector((0,0,.004))),.012,M_fe,6,4,(1,.35,1));K.tube(T+'key bit',[tuple(c2+Vector((0,0,-.05))),tuple(c2+Vector((.014,0,-.05)))],[.004,.004],4,M_fe,True)
    # ---- on her head (these ride the head in the game): a lily pad for a hat, and a catfish's barbels ----
    M_pad=K.flat('lily pad','#4f7a3a',.7);zt=HC+RY*.86
    def notch(a,z,k):
        d=abs(((a-2.2+pi)%(2*pi))-pi);return 1-.92*math.exp(-(d/.2)**2) if k==0 else 1
    K.lathe(T+'crown pad',[(zt,.17,.16,.01,.03),(zt+.012,.11,.1,.01,.03),(zt+.016,.001,.001,.01,.03)],q(20,10),M_pad,notch,False,False,(2,1),lown=10,keepfn=True)
    K.ball(T+'crown bud',(.05,.0,zt+.04),.028,K.flat('lily bud','#e8e2c8',.6),8,6,(1,1,1.3))
    M_ba=K.flat('barbel','#6f8a72',.7)
    for s in(-1,1):
        b=Vector((s*.045,-RZ*.93,HC-.075));K.tube(T+'crown barbel '+'LR'[s<0],[tuple(b),tuple(b+Vector((s*.05,-.03,-.06))),tuple(b+Vector((s*.1,-.02,-.2))),tuple(b+Vector((s*.12,.01,-.36)))],[.007,.006,.004,.0015],5,M_ba,True,(1,3))
    return K.finish()
def grp(name):
    n=name.lower();m=re.search(r' ([lr])\d*$',n);side='L' if m and m.group(1)=='l' else 'R' if m else ''
    if ' crown ' in n:return 'crown',''
    if any(k in n for k in(' head',' eye ',' pupil ','ear fin',' hair',' palm',' finger',' claw',' thumb',' web ',' hand ')):return None,side
    if 'upper arm' in n:return 'B',side
    if 'forearm' in n or 'arm fin' in n:return 'E',side
    if any(k in n for k in(' tail ','ridge fin','fluke')):return 'tail',''
    return 't',''
def build(level='mid'):
    src=open(M+r"\siren.py").read();assert src.count("KM.Kit('Siren'")==1
    src=src.replace("KM.Kit('Siren'","KM.Kit('SirenA'").replace("'Siren ","'SirenA ")
    g={'LEVEL':level,'APOSE':0 if level=='export' else 24}
    exec(compile(src,'siren.py','exec'),g);g['stats']=extras(g);return g
