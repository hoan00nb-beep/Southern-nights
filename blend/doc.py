# Doctor Abrams, from his blueprint (doctor_blueprint.md): the kit man first (man.py), then what is only his. Two sizes: himself, and after a dose.
# In Blender:  g=build('mid')  /  g=build('mid',export=True)  /  g=build('mid',dose=True)
import bpy,math,re,numpy as np
from mathutils import Vector,Matrix
M=r"C:\Users\YOU\Documents\SouthernNights\models"
IN=1/39.3701
def who(tag,hip_in,sh_in,head_in,**k):
    h=hip_in*IN/.86;d=dict(tag=tag,h=h,sw=sh_in*IN,hs=head_in/13.228/h,f=(.116,.168,.134));d.update(k);return d
def sheet(dose):
    a=(34.2,15.73,13.67) if dose else (32.17,12.93,13.21)
    return who('Doc2' if dose else 'Doc',*a,skin='#d9b596',hair='#b9b1a2',hairstyle='balding',eyes=0,lids=0,brows=0,fat=.25 if dose else 0,td=1.0,tw=1.0,limb=1.0 if dose else .85,seed=31,hand=1.0,
        face=dict(age=4,gaunt=.2,brow=.5 if dose else -.3,nose=1.2,chin=.65,taper=.5,jowl=.2),
        out=dict(top='coat',coat='#4f463e',shirt='#e6dfcc',pants='#2b2725',weave=.09,buttons=0,hem=-.12,belly=.3,boot='shoe',bootc='#141110',acc=dict(standcollar='#e6dfcc',bowtie='#2f6b3f')))
def docface(dose):
    def f_(img,nx,ny,nz,X,n1,n2):
        f=(nz>0).astype(np.float32)
        for k,y0 in enumerate((.42,.5,.58)):img=img*(1-.16*np.exp(-((ny-y0-.02*np.cos(nx*3))/.012)**2)*f*(X<.55))[...,None]      # forehead lines
        cf=sum(np.exp(-(((ny-.12)-s_*(X-.62)*.6)/.01)**2) for s_ in(-1,0,1))*f*(X>.6)*(X<.82);img=img*(1-.14*np.clip(cf,0,1))[...,None]     # crow's feet
        br=np.exp(-((ny-.24+.05*(X-.35)**2*4)/.02)**2)*f*(X>.14)*(X<.6);img=img*(1-.5*br)[...,None]+br[...,None]*np.array((.85,.83,.78),np.float32)*.5   # white brows
        so=np.exp(-((X-.36)/.2)**2-((ny-.1)/.1)**2)*f;img=img*(1-(.5 if dose else .18)*so)[...,None]                                 # the eyes sit a little back (a lot, after a dose)
        return np.clip(img,0,1).astype(np.float32)
    return f_
def docts(TS,HIP,H,S):
    """a bottle: straight sides, no waist, shoulders that slope"""
    out=[]
    for z,rx,ry,cx,cy in TS:
        u=(z-HIP)/H
        if u<.42:rx=S*.97;ry=TS[5][2]*1.02
        elif u<.47:rx=S*.9
        elif u<.5:rx=S*.66
        out.append((z,rx,ry,cx,cy))
    return out
def extras(g,dose):
    L=g['L'];C=g['C'];H=g['H'];S=g['S'];SHZ=g['SHZ'];HC=g['HC'];hsH=g['hsH'];JO=g['JO'];TAG=g['TAG'];AN=g['AN'];LX=g['LX'];P=g['P']
    on=g['on'];tor=g['tor'];bz=g['bz'];flat=g['flat'];tube=g['tube'];ball=g['ball'];strip=g['strip'];lathe=g['lathe'];swing=g['swing'];names=g['names'];pi=math.pi
    M_btn=flat('coat button','#1c1816',.4);M_gold=L.mat(TAG+' gold',rgb=L.srgb2lin(L.hexrgb('#c9a54a')),rough=.3);M_fl=flat('pocket flap','#453d36',.9);M_wh=flat('white','#e6dfcc',.9)
    # nine buttons in a perfectly straight row. After a dose the row pulls into a zig-zag and one is gone
    for k in range(9):
        if dose and k==5:continue
        a=(.07 if k%2 else -.07) if dose else 0;ball(TAG+' button %d'%k,on(a,bz(.02+.47*k/8),JO+.004*H),.0085*H,M_btn,8,5,(1,.5,1))
    if dose:
        for k in range(8):
            a0=(.07 if k%2 else -.07);z0=bz(.02+.47*k/8);z1=bz(.02+.47*(k+1)/8);strip(TAG+' pull %d'%k,[on(a0,z0+.01*H,JO+.003*H),on(-a0,z1-.01*H,JO+.003*H)],.006*H,flat('pull','#39322c',.9),.0015,[(0,-1,0)]*2)
    def patch(name,a0,a1,z0,z1,m,off=.005*H,n=3):
        L.grid(TAG+' '+name,[[on(a0+(a1-a0)*i/(n-1),z0+(z1-z0)*j/(n-1),JO+off) for i in range(n)] for j in range(n)],C,m,False)
    patch('pocket flap L',.5,.95,bz(.05),bz(.09),M_fl);patch('pocket flap R',-.95,-.5,bz(.05),bz(.09),M_fl);patch('breast pocket',.42,.78,bz(.345),bz(.352),M_fl,.0045*H)
    p0=Vector(on(.6,bz(.35),JO+.007*H));tube(TAG+' pen',[p0,p0+Vector((0,0,.05*H))],[.004*H,.004*H],5,flat('pen','#101014',.4));strip(TAG+' pen clip',[p0+Vector((0,-.004,.01*H)),p0+Vector((0,-.004,.045*H))],.004*H,M_gold,.001,[(math.sin(.6),-math.cos(.6),0)]*2)
    N=9;pts=[on(.0+.5*i/(N-1),bz(.2)-.03*H*math.sin(pi*i/(N-1))-.11*H*i/(N-1),JO+.007*H) for i in range(N)];tube(TAG+' watch chain',pts,[.0028*H]*N,4,M_gold,False)
    lathe(TAG+' tall collar',[(bz(.535),.064*H,.066*H,0,.012*H),(bz(.575),.058*H,.062*H,0,.014*H),(bz(.612),.057*H,.061*H,0,.015*H)],20,M_wh,None,False,False,(1,1),8,False,.22,2*pi-.22)
    if dose:      # the collar tips bent
        for s in(-1,1):strip(TAG+' collar tip '+'LR'[s<0],[on(s*.28,bz(.565),.004*H),on(s*.4,bz(.545),.02*H)],.022*H,M_wh,.002,[(s*.3,-1,0)]*2)
    # sheet only: his bag, in his right hand (the game draws hands itself; the bag is not placed in the game yet)
    bf=names();k=H*P.get('hand',1.05);hx,hy,hz=-(S+.034*H),-.012*H-.01*k,SHZ-.592*H-.085*k;M_bag=flat('bag','#3a2418',.7)
    lathe(TAG+' bag hand R',[(hz-.2,.1,.05,hx,hy),(hz-.19,.115,.06,hx,hy),(hz-.07,.11,.058,hx,hy),(hz-.03,.085,.03,hx,hy),(hz-.02,.07,.012,hx,hy)],12,M_bag,cap0=True,cap1=True,lown=6)
    tube(TAG+' bag handle hand R',[(hx-.045,hy,hz-.022),(hx-.03,hy,hz+.012),(hx+.03,hy,hz+.012),(hx+.045,hy,hz-.022)],[.007]*4,5,M_bag,False);ball(TAG+' bag clasp hand R',(hx,hy-.022,hz-.03),.012,M_gold,8,5,(1,.5,1))
    swing(bf,-1)
    L.shade_all(C)
    for o in C.objects:
        if o.type=='MESH' and hasattr(o.data,'set_sharp_from_angle'):o.data.set_sharp_from_angle(angle=math.radians(66))
    st=L.stats(C);return {k_:st[k_] for k_ in('parts','verts','tris')}
def build(level='mid',export=False,dose=False):
    src=open(M+r"\man.py").read();a="    return tex('face',img)";assert src.count(a)==1
    src=src.replace(a,"    img=DOCFACE(img,nx,ny,nz,X,n1,n2)\n"+a)
    a="TS=[(z,rx*H*wf*(TW if";i=src.index(a);j=src.index("\n",i);src=src[:j+1]+"TS=DOCTS(TS,HIP,H,S)\n"+src[j+1:]
    g={'WHO':sheet(dose),'MID':level=='mid','LOW':level=='low','EXPORT':export,'DOCFACE':docface(dose),'DOCTS':docts}
    exec(compile(src,'man.py','exec'),g);g['stats']=extras(g,dose);return g
