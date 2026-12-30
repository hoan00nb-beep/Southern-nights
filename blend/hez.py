# Hezekiah Nettlebone, from his blueprint (hezekiah_blueprint.md): the kit man first (man.py), then everything that is only his.
# In Blender:  g=build('mid')  /  g=build('mid',export=True)
import bpy,math,re,numpy as np
from mathutils import Vector,Matrix
M=r"C:\Users\YOU\Documents\SouthernNights\models"
IN=1/39.3701
def who(tag,hip_in,sh_in,head_in,**k):
    h=hip_in*IN/.86;d=dict(tag=tag,h=h,sw=sh_in*IN,hs=head_in/12.085/h,f=(.12305,.15345,.13));d.update(k);return d
HEZ=who('Hez',24.38,13.65,13.5,skin='#b39a78',hair='#8a7a5a',facial='stub',hairstyle='balding',eyes=0,lids=0,brows=0,fat=1,td=1.12,tw=1.1,seed=17,f=(.12412,.1488,.128),hand=1.25,
    face=dict(age=3,gaunt=.15,brow=0,nose=2.0,chin=.3,taper=.12,jowl=.7,nd=.02,md=.09),
    out=dict(top='coat',coat='#96701c',shirt='#421714',pants='#2b3021',weave=.16,buttons=0,hem=-.09,belly=.8,boot='tall',bootc='#1c1410',mud=.35,hat='stet',hatc='#261a16',hatband='#3a2a1c',acc=dict(kerch='#6e2a22')))
def hezface(img,nx,ny,nz,X,n1,n2):
    f=(nz>0).astype(np.float32)
    k=np.clip((ny-.02)/.16,0,1)*np.clip(nz+.5,0,1);img=img*(1-.8*k)[...,None]                 # the brim's shadow: from the brow up it is all dark, so the eyes never show
    d=np.sqrt((nx/.15)**2+((ny+.1)/.2)**2);e=np.exp(-((d-1)/.13)**2)*f*(ny<.12);img=img*(1-.42*e)[...,None]   # the nose has an edge
    hw=.5;t=np.clip(1-(X/hw)**2,0,1);yu=-.4-.07*t;yl=-.4-.27*t;inside=(X<hw)&(ny<yu)&(ny>yl)&(nz>0)             # the grin
    img=np.where(inside[...,None],np.array((.82,.72,.42),np.float32)*(.9+.2*(n2[...,None]-.5)),img)
    ym=(yu+yl)/2;TW=.1;ph=np.abs(((nx/TW)%1)-.5);gap=inside&((ph>.44)|(np.abs(ny-ym)<.012))
    gold=inside&(nx>TW)&(nx<2*TW)&(ny<ym)&~gap;img=np.where(gold[...,None],np.array((.9,.745,.235),np.float32),img)    # one gold tooth, his left lower
    img=np.where(gap[...,None],np.array((.16,.09,.07),np.float32),img)
    edge=(np.exp(-((ny-yu)/.014)**2)+np.exp(-((ny-yl)/.014)**2))*(X<hw+.02)*f;img=img*(1-.75*np.clip(edge,0,1))[...,None]
    return np.clip(img,0,1).astype(np.float32)
def extras(g):
    L=g['L'];C=g['C'];H=g['H'];S=g['S'];SHZ=g['SHZ'];HC=g['HC'];hsH=g['hsH'];RX=g['RX'];RY=g['RY'];RZ=g['RZ'];JO=g['JO'];TAG=g['TAG'];AN=g['AN'];LX=g['LX'];P=g['P']
    on=g['on'];tor=g['tor'];bz=g['bz'];flat=g['flat'];tube=g['tube'];ball=g['ball'];strip=g['strip'];lathe=g['lathe'];swing=g['swing'];names=g['names'];pi=math.pi;th_=g['th_']
    def find(suffix):
        r=[o for o in C.objects if o.name.endswith(' '+suffix)];return r[0] if r else None
    def warp(o,fn):
        if o is None:return
        for v in o.data.vertices:v.co=Vector(fn(v.co.x,v.co.y,v.co.z))
        o.data.update()
    # ---- the hat: a taller crown, and a wide brim that has given up ----
    zb=HC+RY*.6;cy=.012*hsH;rx=RX*.9;ry=RZ*.94
    warp(find('hat crown'),lambda x,y,z:(x,y,zb+(z-zb)*1.35 if z>zb else z))
    def brim(x,y,z):
        dx,dy=x,y-cy;rr=math.hypot(dx/rx,dy/ry)
        if rr<=1.001:return x,y,z
        u=min(1.,(rr-1)/1.1);k=1+.3*u;a=math.atan2(dx,-dy);return dx*k,cy+dy*k,z-.04*hsH*u**1.6+.012*hsH*math.sin(3*a+1)*u
    warp(find('hat brim'),brim)
    M_hole=flat('hat hole','#0e0906',.95);M_fe=flat('feather','#1e1e24',.55);M_st=flat('straw','#ceb45a',.8);M_gold=L.mat(TAG+' gold straw',rgb=L.srgb2lin(L.hexrgb('#f0c83c')),rough=.35,emit=.6)
    a=.75;zc=zb+.1*1.35*hsH;cr=find('hat crown')      # the hole lies flat on the felt, wherever the felt is at that spot
    if cr:
        o0=Vector((math.sin(a)*.6,cy-math.cos(a)*.6,zc));from mathutils.bvhtree import BVHTree;loc=BVHTree.FromPolygons([v.co.copy() for v in cr.data.vertices],[tuple(p_.vertices) for p_ in cr.data.polygons]).ray_cast(o0,(Vector((0,cy,zc))-o0).normalized())[0]
        if loc is not None:
            hh=ball(TAG+' hat hole',(0,0,0),.022*hsH,M_hole,8,5,(1,.1,.85));hh.data.transform(Matrix.Translation(loc)@Matrix.Rotation(a,4,'Z'));hh.data.update()
    a=-.95;p0=Vector((math.sin(a)*rx*1.03,cy-math.cos(a)*ry*1.03,zb+.015*hsH));nr=(math.sin(a),-math.cos(a),0)
    strip(TAG+' hat feather',[p0,p0+Vector((-.012,0,.07)),p0+Vector((-.035,.004,.15)),p0+Vector((-.07,.01,.22))],[.006,.03,.024,.004],M_fe,.002,[nr]*4)
    for i in range(3):
        a=.95+.2*i;b=Vector((math.sin(a)*rx*1.03,cy-math.cos(a)*ry*1.03,zb+.01*hsH));tube(TAG+' hat straw %d'%i,[b,b+Vector((math.sin(a)*(.03+.02*i),-math.cos(a)*.03,.09+.03*i))],[.0045,.003],4,M_st)
    # ---- ears that stick out ----
    for s in(-1,1):
        o=find('ear '+'LR'[s<0])
        if o:
            c=sum((v.co for v in o.data.vertices),Vector())/len(o.data.vertices);warp(o,lambda x,y,z:(c.x+(x-c.x)*1.6+s*.012*hsH,c.y+(y-c.y)*1.3,c.z+(z-c.z)*1.5))
    # ---- the coat: a little flare at the hem ----
    z9=bz(.03);warp(find('coat'),lambda x,y,z:(x*(1+.2*min(1.,(z9-z)/(.12*H))),y*(1+.2*min(1.,(z9-z)/(.12*H))),z) if z<z9 else (x,y,z))
    # ---- patches, each sewn on with four stitches ----
    M_pa=flat('patch','#6c5114',.95);M_th=flat('thread','#2a1e12',.9)
    def patch(name,a0,a1,z0,z1,m,off=.006*H,n=4):
        L.grid(TAG+' '+name,[[on(a0+(a1-a0)*i/(n-1),z0+(z1-z0)*j/(n-1),JO+off) for i in range(n)] for j in range(n)],C,m,False)
    for k,(a0,a1,z0,z1) in enumerate(((-.78,-.3,bz(.2),bz(.33)),(.18,.62,bz(-.02),bz(.1)),(pi-.35,pi+.25,bz(.2),bz(.34)))):
        patch('patch %d'%k,a0,a1,z0,z1,M_pa)
        for i in range(4):
            aa=a0+(a1-a0)*(i+.5)/4;tube(TAG+' stitch %d%d'%(k,i),[on(aa,z1-.012*H,JO+.009*H),on(aa,z1+.014*H,JO+.006*H)],[.0022,.0022],4,M_th)
    # ---- a name tag with the name scratched out ----
    patch('name tag',.26,.64,bz(.36),bz(.45),flat('name tag','#785a16',.9),.007*H,3);M_sc=flat('scratch','#1e140e',.9);am=.45;nr=(math.sin(am),-math.cos(am),0)
    strip(TAG+' tag scratch 0',[on(.3,bz(.372),JO+.011*H),on(.6,bz(.438),JO+.011*H)],.007*H,M_sc,.0015,[nr]*2);strip(TAG+' tag scratch 1',[on(.6,bz(.372),JO+.011*H),on(.3,bz(.438),JO+.011*H)],.007*H,M_sc,.0015,[nr]*2)
    # ---- three buttons that do not match ----
    for k,(z,r,hx) in enumerate(((bz(.44),.012,'#bea046'),(bz(.33),.009,'#281e1a'),(bz(.22),.0135,'#aa2822'))):ball(TAG+' button %d'%k,on(0,z,JO+.005*H),r,flat('button %d'%k,hx,.4),10,6,(1,.5,1))
    # ---- a rope for a belt ----
    M_ro=flat('rope','#96825a',.95);z=bz(.125);rxx,ryy,cx,cyy=tor(z);o_=JO+.011*H
    lathe(TAG+' rope',[(z-.009*H,rxx+o_,ryy+o_,cx,cyy),(z,rxx+o_+.004*H,ryy+o_+.004*H,cx,cyy),(z+.009*H,rxx+o_,ryy+o_,cx,cyy)],24,M_ro,lown=8)
    kn=Vector(on(.16,z,o_+.012*H));ball(TAG+' rope knot',kn,.016,M_ro,8,5)
    tube(TAG+' rope end 0',[kn,kn+Vector((.006,-.012,-.05)),kn+Vector((.0,-.008,-.105))],[.0065,.006,.0075],5,M_ro);tube(TAG+' rope end 1',[kn,kn+Vector((.02,-.01,-.04)),kn+Vector((.03,-.004,-.08))],[.0065,.006,.0075],5,M_ro)
    # ---- straw: out of his right pocket, and out of both cuffs. One at the right cuff has turned to gold ----
    patch('pocket',-.82,-.4,bz(.0),bz(.055),M_pa,.008*H,3)
    for i in range(3):
        aa=-.72+.12*i;b=Vector(on(aa,bz(.05),JO+.012*H));tube(TAG+' pocket straw %d'%i,[b,b+Vector((math.sin(aa)*.03-.01*i,-math.cos(aa)*.035,.07+.025*(i%2)))],[.0045,.003],4,M_st)
    for s in(-1,1):
        n_='LR'[s<0];bf=names();wr=Vector((s*(S+.034*H),-.012*H,SHZ-.58*H))
        for i in range(4):
            aa=.5+1.57*i;d=Vector((math.sin(aa),-math.cos(aa),0));tube(TAG+' straw cuff %s%d'%(n_,i),[wr+d*.012+Vector((0,0,.012)),wr+d*.05+Vector((0,0,-.05-.014*(i%2)))],[.0045,.003],4,M_gold if (s<0 and i==1) else M_st)
        swing(bf,s)
    # ---- trousers turned up, and the right boot has split ----
    M_tu=flat('turn-up','#bea046',.9)
    for s in(-1,1):
        n_='LR'[s<0];x=s*LX;lathe(TAG+' shoe turnup '+n_,[(AN+.03*H,th_*.9,th_*.9,x,.002*H),(AN+.075*H,th_*.94,th_*.94,x,.001*H)],12,M_tu,lown=6)
    x=-LX;M_sk=flat('toe skin',P['skin'],.8)
    ball(TAG+' shoe split R',(x,-.143*H,AN-.024*H),.03*H,flat('split','#0c0806',.9),8,5,(1,.45,.5))
    for i in range(3):ball(TAG+' shoe toe R%d'%i,(x+(-.014+.014*i)*H/.72*.72,-.158*H-.002*(i==1),AN-.027*H),.0085,M_sk,8,5)
    # ---- the bottle he never lets go of (sheet only: the game draws hands itself) ----
    bf=names();k=H*P.get('hand',1.05);hx,hy,hz=-(S+.034*H),-.012*H-.02*k,SHZ-.592*H-.07*k;z0=hz-.16
    M_gl=L.mat(TAG+' bottle glass',rgb=L.srgb2lin(L.hexrgb('#466446')),rough=.2)
    lathe(TAG+' bottle hand R',[(z0,.026,.026,hx,hy),(z0+.004,.03,.03,hx,hy),(z0+.1,.03,.03,hx,hy),(z0+.125,.013,.013,hx,hy),(z0+.17,.012,.012,hx,hy)],12,M_gl,cap0=True,lown=6)
    lathe(TAG+' bottle label hand R',[(z0+.025,.0308,.0308,hx,hy),(z0+.075,.0308,.0308,hx,hy)],12,flat('bottle label','#d6ceb4',.9),lown=6)
    lathe(TAG+' bottle cork hand R',[(z0+.168,.0105,.0105,hx,hy),(z0+.185,.0095,.0095,hx,hy)],8,flat('cork','#8a6a44',.9),cap1=True,lown=5)
    swing(bf,-1)
    L.shade_all(C)
    for o in C.objects:
        if o.type=='MESH' and hasattr(o.data,'set_sharp_from_angle'):o.data.set_sharp_from_angle(angle=math.radians(66))
    st=L.stats(C);return {k_:st[k_] for k_ in('parts','verts','tris')}
def build(level='mid',export=False):
    src=open(M+r"\man.py").read();a="    return tex('face',img)";assert src.count(a)==1
    src=src.replace(a,"    img=HEZFACE(img,nx,ny,nz,X,n1,n2)\n"+a)
    g={'WHO':HEZ,'MID':level=='mid','LOW':level=='low','EXPORT':export,'HEZFACE':hezface}
    exec(compile(src,'man.py','exec'),g);g['stats']=extras(g);return g
