# Mr. Sly, from his blueprint (sly_blueprint.md): the kit man first (man.py), then everything that is only his.
# In Blender:  g=build('mid')  /  g=build('mid',export=True)
import bpy,math,re,numpy as np
from mathutils import Vector,Matrix
M=r"C:\Users\YOU\Documents\SouthernNights\models"
IN=1/39.3701
def who(tag,hip_in,sh_in,head_in,**k):
    h=hip_in*IN/.86;d=dict(tag=tag,h=h,sw=sh_in*IN,hs=head_in/12.085/h,f=(.12305,.15345,.13));d.update(k);return d
SLY=who('Sly',40.29,29.0,15.52,skin='#c79a76',hair='#2a211c',facial='stub',hairstyle='balding',eyes=0,lids=0,brows=0,fat=.3,td=1.0,tw=1.0,limb=1.3,seed=23,f=(.131,.168,.134),hand=1.5,
    face=dict(age=2.5,gaunt=.1,brow=1.4,nose=1.2,chin=1.0,taper=.06,jowl=.9,nd=.03,md=.12),
    out=dict(top='jacket',coat='#15141c',shirt='#e3dccb',pants='#17161d',weave=.1,stripe=16,pstripe=9,gap=.42,hem=-.1,belly=.35,boot='shoe',bootc='#0e0c0c',hat='bowl',hatc='#0e0d10',hatband='#5a1414',acc=dict()))
def slyface(img,nx,ny,nz,X,n1,n2):
    f=(nz>0).astype(np.float32)
    k=np.clip((ny+.02)/.1,0,1)*np.clip(nz+.5,0,1);img=img*(1-.9*k)[...,None]                 # from the brow up it is all in the dark of the hat
    d=np.sqrt((nx/.17)**2+((ny+.12)/.2)**2);e=np.exp(-((d-1)/.13)**2)*f*(ny<.1);img=img*(1-.0*e)[...,None]
    sc=np.exp(-(((nx-.3)-(ny-.1)*.35)/.012)**2)*f*(ny>-.12)*(ny<.2);img=img*(1-.5*sc)[...,None]+sc[...,None]*np.array((.12,.03,.03),np.float32)*.5   # a scar through his left brow
    hw=.56;t=np.clip(1-(X/hw)**2,0,1);yu=-.47+.05*t;yl=-.47-.2*t;inside=(X<hw)&(ny<yu)&(ny>yl)&(nz>0)             # the underbite: flat on top, deep below
    img=np.where(inside[...,None],np.array((.86,.8,.6),np.float32)*(.88+.24*(n2[...,None]-.5)),img)
    TW=.14;ph=np.abs(((nx/TW)%1)-.5);gap=inside&(ph>.45)
    gold=inside&(nx>TW)&(nx<2*TW)&~gap;img=np.where(gold[...,None],np.array((.94,.75,.25),np.float32),img)        # one gold tooth, his left
    img=np.where(gap[...,None],np.array((.14,.07,.06),np.float32),img)
    edge=(np.exp(-((ny-yu)/.016)**2)+np.exp(-((ny-yl)/.016)**2))*(X<hw+.02)*f;img=img*(1-.8*np.clip(edge,0,1))[...,None]
    return np.clip(img,0,1).astype(np.float32)
def slyts(TS,HIP,H,S):
    """an anvil: the chest is as wide as the shoulders and deep, and it runs down to the waist in one straight line"""
    W=[(-.06,.5,1.0,0),(.07,.53,1.0,0),(.14,.6,1.05,-.004),(.2,.7,1.12,-.008),(.27,.84,1.22,-.012),(.34,.95,1.3,-.016),(.43,.99,1.3,-.014),(.48,.95,1.16,-.006),(.51,.66,1.12,0),(.535,.4,1.08,0),(.6,.0,1.0,0)]
    def at(u):
        for (u0,a0,b0,c0),(u1,a1,b1,c1) in zip(W[:-1],W[1:]):
            if u<=u1:
                t=max(0.,min(1.,(u-u0)/(u1-u0)));return a0+(a1-a0)*t,b0+(b1-b0)*t,c0+(c1-c0)*t
        return W[-1][1:]
    d0=TS[0][2];out=[]
    for z,rx,ry,cx,cy in TS:
        u=(z-HIP)/H;a,b,c=at(u);out.append((z,max(rx,S*a) if u>.5 else S*a,max(ry,d0*b) if u<.5 else ry,cx,cy+c*H))
    return out
def extras(g):
    L=g['L'];C=g['C'];H=g['H'];S=g['S'];SHZ=g['SHZ'];HC=g['HC'];hsH=g['hsH'];RX=g['RX'];RY=g['RY'];RZ=g['RZ'];JO=g['JO'];TAG=g['TAG'];AN=g['AN'];LX=g['LX'];P=g['P']
    on=g['on'];tor=g['tor'];bz=g['bz'];flat=g['flat'];tube=g['tube'];ball=g['ball'];strip=g['strip'];lathe=g['lathe'];swing=g['swing'];names=g['names'];pi=math.pi;th_=g['th_'];HIP=g['HIP']
    def find(suffix):
        r=[o for o in C.objects if o.name.endswith(' '+suffix)];return r[0] if r else None
    def warp(o,fn):
        if o is None:return
        for v in o.data.vertices:v.co=Vector(fn(v.co.x,v.co.y,v.co.z))
        o.data.update()
    sm=lambda t:max(0.,min(1.,t))
    # ---- the hat: a size too small ----
    zb=HC+RY*.6;cy=.012*hsH
    for n_ in('hat crown','hat brim','hat band'):warp(find(n_),lambda x,y,z:(x*.86,cy+(y-cy)*.86,zb+(z-zb)*.92+.012*hsH))
    # ---- the head: a brow shelf, a jaw that sits forward, one bad ear ----
    def skullw(x,y,z):
        v=(z-HC)/RY
        if y<0:
            y-=.035*hsH*math.exp(-((v-.1)/.1)**2)                              # brow shelf
            if v<-.2:y-=.06*hsH*sm((-.2-v)/.5)*math.exp(-(x/(RX*1.2))**2)   # the jaw comes forward
        if v<.05:x*=1+.3*sm((.05-v)/.7)                                         # and is wide: the head is a pear
        if x>0 and v<-.1:x*=1.05                                                # wider on his left
        return x,y,z
    for n_ in('head','face','skull'):warp(find(n_),skullw)
    o=find('ear L')
    if o:
        c=sum((v.co for v in o.data.vertices),Vector())/len(o.data.vertices);warp(o,lambda x,y,z:(c.x+(x-c.x)*1.7+.008*hsH,c.y+(y-c.y)*1.5,c.z+(z-c.z)*1.25))
    # ---- the coat: a hump across the upper back, a little flare at the hem ----
    z9=bz(.03)
    def coatw(x,y,z):
        if z<z9:k=1+.14*sm((z9-z)/(.12*H));x*=k;y*=k
        if y>0:y+=.085*H*math.exp(-((z-bz(.42))/(.1*H))**2)*math.exp(-(x/(S*1.1))**2)
        return x,y,z
    for n_ in('jacket','shirt'):warp(find(n_),coatw)
    # ---- the fur collar ----
    M_fur=flat('fur','#4a3626',.95);M_fur2=flat('fur dark','#2e2118',.95)
    def rough(a,z,k):return 1+.07*math.sin(7*a+2.1*k)+.04*math.sin(13*a+k)
    rows=[(bz(.43),S*1.0,.2*H,0,.012*H),(bz(.485),S*1.1,.245*H,0,.016*H),(bz(.54),S*1.0,.245*H,0,.02*H),(bz(.59),S*.74,.2*H,0,.022*H),(bz(.63),S*.5,.15*H,0,.02*H),(bz(.648),S*.36,.118*H,0,.018*H)]
    lathe(TAG+' fur collar',rows,28,M_fur,rough,False,False,(4,1),10,True,.34,2*pi-.34)
    for i in range(14):
        a=.46+(2*pi-.92)*i/13;z=bz(.43);b=Vector((math.sin(a)*S*1.02,.012*H-math.cos(a)*.205*H,z+.012*H))
        d=Vector((math.sin(a),-math.cos(a),0));tube(TAG+' fur tuft %d'%i,[b,b+d*.014*H-Vector((0,0,.035*H)),b+d*.008*H-Vector((0,0,(.065+.025*(i%3))*H))],[(.02*H,.012*H),(.013*H,.008*H),(.002*H,.002*H)],5,M_fur2 if i%2 else M_fur)
    # ---- lapels, tie and pin, pocket square, six gold buttons, the watch chain ----
    M_lap=flat('lapel','#0b0a10',.6);M_tie=flat('tie','#0d0c0f',.5);M_gold=L.mat(TAG+' gold',rgb=L.srgb2lin(L.hexrgb('#f0c040')),rough=.3);M_red=flat('pocket square','#a01c1c',.8)
    for s in(-1,1):
        P_=[on(s*.2,bz(.44),JO+.006*H),on(s*.42,bz(.4),JO+.007*H),on(s*.36,bz(.28),JO+.007*H),on(s*.3,bz(.17),JO+.006*H)]
        nr=[(math.sin(s*.3),-math.cos(s*.3),0)]*4;strip(TAG+' lapel '+'LR'[s<0],P_,[.03*H,.06*H,.045*H,.012*H],M_lap,.004,nr)
    strip(TAG+' tie',[on(0,bz(.47),.012*H),on(0,bz(.36),.014*H),on(0,bz(.22),.016*H),on(0,bz(.17),.016*H)],[.03*H,.036*H,.048*H,.008*H],M_tie,.004,[(0,-1,0)]*4)
    ball(TAG+' tie knot',on(0,bz(.475),.016*H),.02*H,M_tie,8,5,(1.1,.7,.8));ball(TAG+' tie pin',on(0,bz(.36),.022*H),.008*H,M_gold,8,5)
    for k_ in range(3):
        a=.62+.1*k_;p0=Vector(on(a,bz(.385),JO+.008*H));strip(TAG+' pocket square %d'%k_,[p0,p0+Vector((0,-.004,(.03+.012*(k_%2))*H))],[.026*H,.004*H],M_red,.002,[(math.sin(a),-math.cos(a),0)]*2)
    for s in(-1,1):
        for k_ in range(3):ball(TAG+' button %s%d'%('LR'[s<0],k_),on(s*.46,bz(.3-.085*k_),JO+.006*H),.0115*H,M_gold,10,6,(1,.5,1))
    N=q_=11;pa=Vector(on(-.5,bz(.2),JO+.008*H));pb=Vector(on(.42,bz(.19),JO+.008*H));pts=[]
    for i in range(N):
        t=i/(N-1);a=-.5+.92*t;z=bz(.2)-.045*H*math.sin(pi*t);pts.append(on(a,z,JO+.009*H))
    tube(TAG+' watch chain',pts,[.0042*H]*N,5,M_gold,False)
    ball(TAG+' watch fob',Vector(pts[5])+Vector((0,-.004,-.03*H)),.014*H,M_gold,10,6,(1,.5,1));tube(TAG+' fob link',[pts[5],Vector(pts[5])+Vector((0,-.003,-.02*H))],[.003*H,.003*H],4,M_gold,False)
    # ---- turn-ups and spats ----
    M_sp=flat('spat','#e8e2d0',.85);M_bt=flat('spat button','#1a1818',.5)
    for s in(-1,1):
        n_='LR'[s<0];x=s*LX
        lathe(TAG+' shoe spat '+n_,[(AN-.03*H,th_*1.05,th_*1.3,x,-.022*H),(AN,th_*.95,th_*1.05,x,-.006*H),(AN+.034*H,th_*.9,th_*.9,x,.002*H)],12,M_sp,lown=6)
        for k_ in range(3):ball(TAG+' shoe spat button %s%d'%(n_,k_),(x+s*th_*.95,-.004*H,AN-.018*H+.02*H*k_),.006*H,M_bt,6,4)
    # ---- sheet only (the game draws his hands): three gold rings and the cigar ----
    for s in(-1,1):
        bf=names();k=H*P.get('hand',1.05);hx,hy,hz=s*(S+.034*H),-.012*H,SHZ-.592*H
        for i in range(2 if s>0 else 1):
            lathe(TAG+' ring hand %s%d'%('LR'[s<0],i),[(hz-.066*k,.012*k,.012*k,hx+(.012*i-.006)*k*s,hy-.002*k),(hz-.058*k,.012*k,.012*k,hx+(.012*i-.006)*k*s,hy-.002*k)],8,M_gold,lown=5)
        swing(bf,s)
    L.shade_all(C)
    for o in C.objects:
        if o.type=='MESH' and hasattr(o.data,'set_sharp_from_angle'):o.data.set_sharp_from_angle(angle=math.radians(66))
    st=L.stats(C);return {k_:st[k_] for k_ in('parts','verts','tris')}
def build(level='mid',export=False):
    src=open(M+r"\man.py").read();a="    return tex('face',img)";assert src.count(a)==1
    src=src.replace(a,"    img=SLYFACE(img,nx,ny,nz,X,n1,n2)\n"+a)
    g={'WHO':SLY,'MID':level=='mid','LOW':level=='low','EXPORT':export,'SLYFACE':slyface}
    a="TS=[(z,rx*H*wf*(TW if";i=src.index(a);j=src.index("\n",i);src=src[:j+1]+"TS=SLYTS(TS,HIP,H,S)\n"+src[j+1:];g['SLYTS']=slyts
    exec(compile(src,'man.py','exec'),g);g['stats']=extras(g);return g
