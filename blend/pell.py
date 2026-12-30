# Mrs. Pell, the detailed version. Built from her blueprint numbers (Southern Nights blueprints page) and the face proportions measured off the "Grandma" reference scan.
import bpy,math,numpy as np
from mathutils import Vector
L=bpy.data.texts['snlib'].as_module();gs=L.gs;pi=math.pi
LOW=bool(globals().get('LOW',False))          # the same build, cut down to PS1: a few triangles a part, a few pixels a picture
MID=bool(globals().get('MID',False)) and not LOW   # the middle ground: the detailed build's shapes with fewer sides, and small sharp pictures
def q(hi,lo):
    if LOW:return lo
    if MID:return hi if lo==0 else max(lo,int(round(math.sqrt(hi*lo))))
    return hi
fq=lambda f:max(1,int(round(f*.5))) if MID else f      # how many folds go round: half as many at the middle level
if LOW:L.NAME=lambda n:n.replace('Pell','Pl',1)
if MID:L.NAME=lambda n:n.replace('Pell','Pm',1)
EXPORT=bool(globals().get('EXPORT',False))
if EXPORT:L.NAME=lambda n:n.replace('Pell','Pell ex',1)
C=L.coll('Pell export' if EXPORT else 'Pell low' if LOW else 'Pell mid' if MID else 'Pell hi',clear=True)
MSIZE={'pell face':(256,128),'pell dress':(32,32),'pell bodice':(32,32),'pell shawl':(64,32),'pell bonnet':(32,32),'pell lace':(16,16)}
SIZE={'pell face':(64,64),'pell dress':(16,16),'pell bodice':(16,16),'pell shawl':(32,16),'pell bonnet':(16,16),'pell lace':(8,8)}
def tex(name,arr):
    if not LOW and not MID:return L.image(name,arr)
    w,h=(SIZE if LOW else MSIZE)[name];arr=np.asarray(arr,np.float32);Hh,W=arr.shape[:2];a=arr[:Hh//h*h,:W//w*w].reshape(h,Hh//h,w,W//w,3).mean((1,3));return L.image(('low ' if LOW else 'mid ')+name,np.round(a*31)/31)
def mt(name,**k):return L.mat(('LOW ' if LOW else 'MID ' if MID else '')+name,closest=LOW or MID,**k)
H=.9                      # her body scale in the game
HIP=.86*H                 # .774
SH=(.1935,HIP+float(globals().get('SHY',.475))*H)     # shoulder joint: x, z (the game hangs her arms at .5: SHY=.5 for the export)
HC=1.471                  # centre of her skull
RX,RY,RZ=.134,.167,.1416  # half width, half height, half depth of the skull
lin=lambda h:L.srgb2lin(L.hexrgb(h))
# ---------- paint ----------
def cloth(name,hexc,w=256,h=256,seed=1,stripe=0,weave=.06,dark=.0):
    base=np.array(L.hexrgb(hexc),np.float32);n=L.noise2(h,w,seed);fine=np.random.default_rng(seed+7).random((h,w)).astype(np.float32)
    v=1+weave*(fine-.5)*2+.22*(n-.5)-dark
    if stripe:
        x=np.arange(w)[None,:];v=v*(1-.16*((x%stripe)<max(1,stripe//4)))
    yy=(np.arange(h)[:,None]%4<1)*.03;v=v-yy
    return tex(name,base[None,None,:]*v[...,None])
M_dress=mt('Pell dress',img=cloth('pell dress','#241f2b',seed=3,weave=.09))
M_bod=mt('Pell bodice',img=cloth('pell bodice','#26212e',seed=4,weave=.09))
M_shawl=mt('Pell shawl',img=cloth('pell shawl','#66616b',seed=5,stripe=16,weave=.1))
M_bon=mt('Pell bonnet',img=cloth('pell bonnet','#3d384d',seed=6,weave=.08))
M_lace=mt('Pell lace',img=cloth('pell lace','#dbd6c7',w=128,h=128,seed=8,weave=.14))
M_gold=L.mat('Pell gold',rgb=lin('#b8923a'),rough=.45);M_gem=L.mat('Pell gem',rgb=lin('#801417'),rough=.25)
M_shoe=L.mat('Pell shoe',rgb=lin('#17110f'),rough=.6);M_eye=L.mat('Pell eye',rgb=(.004,.004,.004),rough=.35)
M_btn=L.mat('Pell button',rgb=lin('#0f0d12'),rough=.4);M_rib=L.mat('Pell ribbon',rgb=lin('#2b2738'),rough=.7)
# ---------- the head ----------
def skull(nx,ny,nz):
    f=max(0.,nz);X=abs(nx);x=nx*RX;y=ny*RY;z=nz*RZ
    z+=f*(.036*gs(nx,ny,0,-.03,.085,.13)+.024*gs(nx,ny,0,.16,.06,.17)+.015*gs(nx,ny,0,-.11,.095,.055)+.009*gs(X,ny,.115,-.14,.05,.045)   # nose: bridge, tip, wings
        -.034*gs(X,ny,.36,.165,.15,.085)+.016*gs(X,ny,.34,.34,.24,.065)+.006*gs(X,ny,.36,.2,.13,.03)   # sockets, brow, the lid over the eye
        +.008*gs(X,ny,.36,.06,.14,.05)                                                   # the bag under the eye
        +.014*gs(X,ny,.62,-.02,.16,.12)-.022*gs(X,ny,.6,-.33,.16,.16)                    # cheekbone, the hollow under it
        +.022*gs(X,ny,.45,-.67,.18,.15)                                                  # jowls
        -.012*gs(X,ny,.9,.25,.25,.5)                                                     # temples in a little
        +.006*gs(nx,ny,0,-.47,.26,.07)-.007*gs(nx,ny,0,-.475,.34,.014)                    # lips, and the line between them
        +.016*gs(nx,ny,0,-.84,.22,.13))                                                  # chin
    # the fold from the nose to the corner of the mouth
    ax,ay,bx,by=.15,-.14,.33,-.56;t=max(0.,min(1.,((X-ax)*(bx-ax)+(ny-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)));d=math.hypot(X-(ax+t*(bx-ax)),ny-(ay+t*(by-ay)))
    z-=f*.011*math.exp(-(d/.04)**2)
    low=max(0.,min(1.,-ny*1.2-.1));x*=1-.3*low*.42;y-=.2*low*low*.06
    y-=f*.012*gs(X,ny,.46,-.62,.24,.2)            # the jowls hang
    if ny<-.72:                                   # a soft second chin running into the neck
        k=min(1.,(-.72-ny)/.28);x*=1+.1*k*(1-X);z+=.012*k*f
    return x,y,z
THM=1.92 if LOW else pi        # the low face picture only covers the front 220 degrees, so the features get the pixels
def head():
    if LOW:
        THS=[math.radians(d) for d in(-180,-140,-105,-78,-56,-38,-22,-9,0,9,22,38,56,78,105,140)]
        NYS=[1,.93,.74,.52,.36,.21,.08,-.05,-.14,-.3,-.47,-.62,-.8,-.93,-1]
    elif MID:     # 40 columns, closer together across the face than round the back; 26 rows
        m,n=26,40;US=[2*i/n-1 for i in range(n)];THS=[pi*(.55*u+.45*u**3) for u in US];NYS=[math.cos(pi*j/m) for j in range(m+1)]
    else:
        m,n=72,112;THS=[2*pi*i/n-pi for i in range(n)];NYS=[math.cos(pi*j/m) for j in range(m+1)]
    n=len(THS);m=len(NYS)-1;P=[]
    for ny in NYS:
        sp=math.sqrt(max(0.,1-ny*ny));row=[]
        for th in THS:
            nx=math.sin(th)*sp;nz=math.cos(th)*sp;x,y,z=skull(nx,ny,nz);row.append((x,-z,HC+y))
        P.append(row)
    o=L.grid('Pell head',P[::-1],C,None,True,False,False)
    uv=o.data.uv_layers[0]
    def U(i):return min(1.,max(0.,.5+THS[i]/(2*THM)))
    for p_ in o.data.polygons:
        for li in p_.loop_indices:
            vi=o.data.loops[li].vertex_index;j=m-vi//n;i=vi%n;uv.data[li].uv=(U(i),1-math.acos(max(-1.,min(1.,NYS[j])))/pi)
    if not LOW:
        for p_ in o.data.polygons:      # the seam at the back: the last column wraps to 1, not 0
            us=[uv.data[li].uv[0] for li in p_.loop_indices]
            if max(us)-min(us)>.5:
                for li in p_.loop_indices:
                    if uv.data[li].uv[0]<.5:uv.data[li].uv[0]+=1
    return o
def face_paint(W=1024,Hh=1024 if LOW else 512):
    skin=np.array(L.hexrgb('#d8b29a'),np.float32);hair=np.array(L.hexrgb('#8d8780'),np.float32)
    v,u=np.mgrid[0:Hh,0:W];th=((u+.5)/W-.5)*2*THM;ph=(v+.5)/Hh*pi;nx=np.sin(th)*np.sin(ph);ny=np.cos(ph);nz=np.cos(th)*np.sin(ph);X=np.abs(nx);front=np.clip(nz,0,1)
    img=np.broadcast_to(skin,(Hh,W,3)).copy();n1=L.noise2(Hh,W,11);n2=L.noise2(Hh,W,12,((24,1.),(48,.6),(96,.3)))
    img*=(1+.1*(n1-.5)+.06*(n2-.5))[...,None]
    def g(x0,y0,sx,sy,XX=X):return np.exp(-((XX-x0)/sx)**2-((ny-y0)/sy)**2)*(nz>0)
    def dark(mask,amt,tint=(.55,.36,.3)):
        nonlocal img;k=np.clip(mask*amt,0,1)[...,None];img=img*(1-k)+img*np.array(tint,np.float32)*k
    dark(g(.36,.15,.2,.12),.75)                     # the sockets
    dark(g(.6,-.33,.2,.2),.35)                      # under the cheekbones
    k=(g(.58,-.08,.16,.1)*.28)[...,None];img=img*(1-k)+np.array((.82,.5,.46),np.float32)*k   # a little colour high on the cheeks
    # lines. Each one wavers, thins toward its ends and comes and goes, so nothing looks ruled
    def line(pts,wd,amt,sym=True,wob=.012):
        XX=X if sym else nx;d=np.full(XX.shape,9.,np.float32);tt=np.zeros(XX.shape,np.float32);N=len(pts)-1
        wy=ny+wob*(n2-.5)*2;wx=XX+wob*(n1-.5)
        for k_,((ax,ay),(bx,by)) in enumerate(zip(pts[:-1],pts[1:])):
            t=np.clip(((wx-ax)*(bx-ax)+(wy-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2+1e-9),0,1);dd=np.hypot(wx-(ax+t*(bx-ax)),wy-(ay+t*(by-ay)));m_=dd<d;d=np.where(m_,dd,d);tt=np.where(m_,(k_+t)/N,tt)
        taper=np.sin(np.clip(tt,0,1)*pi)**.6;wv=wd*(.45+.55*taper)
        dark(np.exp(-(d/wv)**2)*(nz>0)*(.55+.45*taper)*(.6+.8*np.clip(n2,0,1)),amt,(.52,.33,.29))
    for yy,amp,xe in((.47,.38,.52),(.545,.34,.56),(.62,.26,.5)):line([(0,yy+.014),(.14,yy+.006),(.3,yy-.012),(xe,yy-.05)],.011,amp)
    line([(.14,-.13),(.2,-.26),(.26,-.4),(.33,-.57)],.022,.5,wob=.008);line([(.35,-.6),(.37,-.7),(.36,-.8)],.016,.36)   # nose to mouth, mouth to jaw
    for k_ in range(3):line([(.535,.19-.035*k_),(.6,.2-.05*k_),(.67,.2-.075*k_)],.006,.26,wob=.006)                    # by the eyes
    line([(.2,.085),(.3,.05),(.42,.045),(.52,.09)],.02,.34,wob=.006);line([(.26,.0),(.38,-.035),(.5,.0)],.012,.2)      # under the eyes
    for xx in(-.13,-.045,.045,.13):line([(xx,-.385),(xx*1.04,-.445)],.006,.2,False,.004)                               # above the lip
    for yy in(-.9,-.955):line([(0,yy),(.16,yy+.006),(.32,yy+.03)],.012,.24)
    line([(.2,.2),(.28,.228),(.38,.232),(.5,.195)],.012,.6,wob=.004)                                                  # the crease of the lid
    dark(g(.36,.19,.11,.03),.5,(.5,.32,.3))                                                                           # the lid itself, a shade darker
    k=(np.exp(-(nx/.11)**2-((ny+.09)/.08)**2)*(nz>0)*.22)[...,None];img=img*(1-k)+np.array((.8,.5,.45),np.float32)*k   # the end of the nose, a little red
    # brows: thin and grey
    b=np.exp(-((X-.36)/.15)**2-((ny-(.33-.25*(X-.36)**2))/.022)**2)*(nz>0);k=(np.clip(b*.75,0,1)*(.6+.8*n2))[...,None];img=img*(1-np.clip(k,0,1))+np.array((.5,.47,.44),np.float32)*np.clip(k,0,1)
    # lips: thin, turned down at the corners
    yc=-.475-.12*X*X;lip=np.exp(-((ny-yc)/.028)**2)*(X<.3)*(nz>0);k=np.clip(lip*.8,0,1)[...,None];img=img*(1-k)+np.array((.62,.36,.34),np.float32)*k
    dark(np.exp(-((ny-yc)/.008)**2)*(X<.3)*(nz>0),.8,(.25,.12,.12))
    # a few age spots
    r=np.random.default_rng(5)
    for _ in range(14):
        x0,y0=r.uniform(-.8,.8),r.uniform(-.3,.7);img_k=np.exp(-((nx-x0)/.03)**2-((ny-y0)/.03)**2)*(nz>0)*r.uniform(.15,.4);dark(img_k,1,(.6,.42,.3))
    # hair: grey, parted in the middle, pulled back. The hairline is high and uneven
    hl=.56+.035*np.sin(th*4.3+1)+.12*(n1-.5)+.05*(n2-.5)-.2*np.clip(X-.38,0,1);side=(np.abs(th)>1.25+.12*(n1-.5)+.5*np.clip(-ny,0,1));hm=((ny>hl)&(nz>-.2))|side|(nz<-.25)
    hm=hm&~((np.abs(th)<1.9)&(ny<-.05)&(np.abs(th)>1.25)&(ny>-.55)&(np.abs(th)<1.62))   # leave the ears' skin
    flow=X*34+ny*9+7*n1+2.5*np.sin(ny*11+X*5);st=.8+.1*np.sin(flow)+.05*np.sin(flow*2.7+1)+.34*(n2-.5)+.1*(n1-.5);hc=hair[None,None,:]*st[...,None]*(1-.35*np.exp(-(nx/.02)**2)*(nz>0))[...,None]
    img=np.where(hm[...,None],hc,img)
    return tex('pell face',img)
hd=head();hd.data.materials.append(mt('Pell skin',img=face_paint(),rough=.8))
sk=lin('#d8b29a');M_skin=L.mat('Pell hand skin',rgb=sk,rough=.8)
def ball(name,c0,r,mt,n=12,m=8,sq=(1,1,1)):
    if LOW:n,m=min(n,5),min(m,3)
    if MID:n,m=min(n,8),min(m,5)
    P=[[(c0[0]+math.sin(2*pi*i/n)*math.sin(pi*j/m)*r*sq[0],c0[1]-math.cos(2*pi*i/n)*math.sin(pi*j/m)*r*sq[1],c0[2]-math.cos(pi*j/m)*r*sq[2]) for i in range(n)] for j in range(m+1)]
    return L.grid(name,P,C,mt,True)
for s in(-1,1):
    if LOW:      # on the low head the eye sits right on the corner of the mesh that makes the socket
        th_=s*math.radians(22);x,y,z=skull(math.sin(th_)*math.sqrt(1-.21**2),.21,math.cos(th_)*math.sqrt(1-.21**2));ball('Pell eye '+'LR'[s<0],(x,-z-.002,HC+y-.004),.0075,M_eye)
    else:
        x,y,z=skull(s*.36*.93,.2,.905);ball('Pell eye '+'LR'[s<0],(x,-z+(.001 if MID else .0035),HC+y-.007),.0068 if MID else .0062,M_eye)
    # ears: a flattened shell with a lobe
    ex=s*RX*.9;P=[]
    for j in range(q(9,3)):
        t=j/(q(9,3)-1);row=[]
        for i in range(q(10,4)):
            a=2*pi*i/q(10,4);rr=.008+.017*math.sin(pi*t)**.7;row.append((ex+s*(.002+.007*math.sin(pi*t)+.004*math.cos(a)),.014+rr*.9*math.sin(a)*.6+.008*t,HC-.07+.07*t+rr*math.cos(a)*.25))
        P.append(row)
    L.grid('Pell ear '+'LR'[s<0],P,C,M_skin,True,True,True)
# ---------- neck and body ----------
def lathe(name,spec,n,mt,fn=None,cap0=False,cap1=False,uvs=(1,1),lown=None,keepfn=False):
    if LOW:
        n=lown or max(6,n//4);spec=spec[::2]+([spec[-1]] if (len(spec)-1)%2 else [])
        if not keepfn:fn=None
    if MID:n=max(8,int(round(math.sqrt(n*(lown or max(6,n//4))))))
    return L.grid(name,L.rings(spec,n,fn),C,mt,True,cap0,cap1,True,uvs)
def tube(name,pts,radii,n,mt,cap=True,uvs=(1,1)):
    if LOW:
        n=max(4,n//3)
        if len(pts)>3:
            keep=sorted(set([0,len(pts)//2,len(pts)-1]));pts=[pts[i] for i in keep];radii=[radii[i] for i in keep]
    if MID:n=max(5,int(round(math.sqrt(n*max(4,n//3)))))
    return L.tube(name,pts,radii,n,C,mt,cap,1.0,True,uvs)
lathe('Pell neck',[(1.24,.062,.06,0,.012),(1.29,.052,.054,0,.014),(1.325,.05,.055,0,.012)],20,M_skin,lown=6)
lathe('Pell bodice',[(.70,.168,.137,0,.004),(.74,.192,.158,0,0),(.80,.222,.184,0,-.006),(.88,.243,.202,0,-.012),(.96,.246,.2,0,-.012),(1.04,.238,.186,0,-.006),(1.12,.224,.166,0,.004),(1.19,.204,.142,0,.012),(1.24,.15,.11,0,.014),(1.275,.085,.078,0,.014),(1.3,.058,.06,0,.013)],40,M_bod,None,True,False,(3,3),lown=12)
lathe('Pell waistband',[(.688,.172,.141,0,.004),(.7,.176,.145,0,.004),(.722,.176,.145,0,.004),(.734,.172,.141,0,.004)],40,M_rib,lown=12)
for k in range(q(4,0)):ball('Pell button %d'%k,(0,-.186-.016*min(k,2)+.006*k*k/3,.775+.058*k),.011,M_btn,10,6,(1,.5,1))
# the skirt: a bell with folds that deepen toward the hem
def fold(a,z,k):
    t=max(0.,min(1.,(.7-z)/.67));return 1+t**1.3*(.05*math.sin(fq(14)*a)+.02*math.sin(fq(29)*a+1.3))
lathe('Pell skirt',[(.03,.318,.31,0,.0),(.045,.322,.314,0,0),(.12,.312,.302,0,0),(.24,.296,.284,0,0),(.38,.276,.26,0,0),(.5,.256,.236,0,0),(.6,.232,.206,0,.002),(.66,.2,.168,0,.004),(.7,.172,.141,0,.004)],96,M_dress,fold,False,False,(5,3),lown=12)
lathe('Pell hem',[(.022,.326,.318,0,0),(.03,.33,.322,0,0),(.05,.328,.32,0,0)],96,M_rib,lambda a,z,k:1+.05*math.sin(fq(14)*a)+.02*math.sin(fq(29)*a+1.3),lown=12)
# the shawl: draped off the shoulders, pinned at the throat, a fringe along the bottom
def drape(a,z,k):
    t=max(0.,min(1.,(1.3-z)/.32));return 1+t*(.035*math.sin(fq(9)*a+.6)+.02*math.sin(fq(17)*a))
SHW=[(.985,.338,.236,0,.0),(1.0,.336,.234,0,0),(1.05,.326,.226,0,0),(1.11,.308,.212,0,.002),(1.17,.292,.192,0,.006),(1.215,.272,.166,0,.01),(1.25,.2,.124,0,.013),(1.27,.098,.086,0,.014),(1.292,.066,.068,0,.014)]
if float(globals().get('SHY',.475))>.48:      # in the game her arms hang a little higher than the blueprint drew them: the shawl rides up over the sleeve tops
    SHW=[(z+(.024 if 1.16<z<1.26 else 0),rx*(1.05 if 1.16<z<1.26 else 1),ry*(1.1 if 1.16<z<1.26 else 1),cx,cy) for z,rx,ry,cx,cy in SHW]
lathe('Pell shawl',SHW,72,M_shawl,drape,False,False,(4,1),lown=14)
n=q(144,28);n+=n%2;P=[[],[]]
for i in range(n):
    a=2*pi*i/n;s=1 if LOW else drape(a,.985,0);P[1].append((math.sin(a)*.338*s,-math.cos(a)*.236*s,.987));dz=(.03+.022*abs(math.sin(i*1.7))) if i%2 else .008;P[0].append((math.sin(a)*.342*s,-math.cos(a)*.24*s,.987-dz))
L.grid('Pell shawl fringe',P,C,M_shawl,True,False,False,False,(8,.2))
# the lace collar and the brooch
def scal(a,z,k):return 1+(.12*abs(math.sin(fq(7)*a)) if k==0 else 0)
lathe('Pell collar',[(1.268,.118,.104,0,.012),(1.283,.094,.086,0,.013),(1.3,.064,.066,0,.014),(1.312,.056,.06,0,.014)],56,M_lace,scal,lown=10)
ball('Pell brooch gem',(0,-.094,1.262),.017,M_gem,14,8,(.9,.45,1.15))
if not LOW:ball('Pell brooch rim',(0,-.09,1.262),.0215,M_gold,14,8,(.9,.3,1.15))
# ---------- arms ----------
for s in(-1,1):
    n_='LR'[s<0];sx,sz=s*SH[0],SH[1];el=(s*.212,.0,sz-.27);wr=(s*.224,-.012,sz-.522)
    L.tube('Pell sleeve '+n_,[(sx,0,sz+.012),(sx+s*.006,0,sz-.06),(s*.207,0,sz-.16),el,(s*.218,-.006,sz-.4),(s*.223,-.011,sz-.505)],[.058,.066,.062,.054,.046,.037],q(20,6),C,M_bod,True,1.0,True,(2,3))
    lathe('Pell cuff '+n_,[(wr[2]-.012,.041,.041,wr[0],wr[1]),(wr[2]+.002,.043,.043,wr[0],wr[1]),(wr[2]+.03,.042,.042,wr[0],wr[1])],20,M_rib)
    lathe('Pell cuff lace '+n_,[(wr[2]-.03,.047,.047,wr[0],wr[1]),(wr[2]-.012,.04,.04,wr[0],wr[1])],28,M_lace,lambda a,z,k:1+(.1*abs(math.sin(fq(7)*a)) if k==0 else 0))
    # the hand: a palm, four fingers, a thumb. Bony, with the knuckles showing
    hx,hy,hz=wr[0],wr[1],wr[2]-.012
    if LOW:L.tube('Pell hand '+n_,[(hx,hy,hz),(hx,hy-.003,hz-.045),(hx,hy-.008,hz-.1),(hx-s*.003,hy-.012,hz-.135)],[(.02,.013),(.033,.0125),(.03,.011),(.016,.007)],6,C,M_skin,True)
    else:L.tube('Pell palm '+n_,[(hx,hy,hz),(hx,hy-.002,hz-.03),(hx,hy-.004,hz-.062),(hx,hy-.006,hz-.078)],[(.02,.013),(.031,.0125),(.034,.012),(.03,.01)],q(14,6),C,M_skin,True)
    for f in range(q(4,0)):
        fy=hy-.006+(-.024+.016*f);ln=(.058,.068,.063,.05)[f]
        L.tube('Pell finger %s%d'%(n_,f),[(hx+s*.002,fy,hz-.07),(hx+s*.004,fy,hz-.07-ln*.42),(hx+s*.002,fy-.002,hz-.07-ln*.75),(hx-s*.004,fy-.004,hz-.07-ln)],[.0074,.0082,.0066,.0052],q(8,4),C,M_skin,True)
    L.tube('Pell thumb '+n_,[(hx-s*.004,hy-.022,hz-.022),(hx-s*.012,hy-.04,hz-.048),(hx-s*.014,hy-.048,hz-.07)],[.0095,.0085,.006],q(8,4),C,M_skin,True)
# ---------- shoes: just the toes show ----------
for s in(-1,1):
    L.tube('Pell shoe '+'LR'[s<0],[(s*.085,-.2,.03),(s*.088,-.28,.031),(s*.09,-.318,.027),(s*.09,-.336,.02)],[(.042,.03),(.045,.03),(.04,.024),(.025,.014)],q(12,5),C,M_shoe,True)
# ---------- the bonnet ----------
# the brim: a hood that flares forward and up around the face, open under the chin
m_,n_b=q(10,3),q(60,12);P=[]
for j in range(m_+1):
    t=j/m_;row=[]
    for i in range(n_b+1):
        a=-2.42+4.84*i/n_b               # around the top of the head, from under one ear to under the other
        r=.15+.05*t**1.2+.062*max(0.,math.cos(a))*t;yy=.05-.165*t-.03*t*math.cos(a);row.append((math.sin(a)*r*.98,yy,HC+.012+math.cos(a)*r*1.02))
    P.append(row)
L.grid('Pell bonnet brim',P,C,M_bon,False,False,False,True,(3,1))
# the crown at the back, holding her hair
P=[]
for j in range(q(9,4)):
    t=j/(q(9,4)-1);row=[]
    for i in range(q(40,10)):
        a=2*pi*i/q(40,10);r=.151*math.cos(t*pi/2*.96)+.004;row.append((math.sin(a)*r*.98,.05+.125*math.sin(t*pi/2),HC+.012+math.cos(a)*r*1.02))
    P.append(row)
L.grid('Pell bonnet crown',P,C,M_bon,True,False,True,True,(3,1))
lathe_band=[]
for j in range(2):
    row=[]
    for i in range(q(40,10)):
        a=2*pi*i/q(40,10);r=.1535;row.append((math.sin(a)*r*.98,.04+.03*j,HC+.012+math.cos(a)*r*1.02))
    lathe_band.append(row)
L.grid('Pell bonnet band',lathe_band,C,M_rib,True)
# ribbons down to a bow under the chin
for s in(-1,1):
    L.tube('Pell tie '+'LR'[s<0],[(s*.1,-.02,HC-.1),(s*.085,-.06,HC-.15),(s*.05,-.1,HC-.185),(s*.012,-.118,HC-.2)],[(.012,.003)]*4,q(8,4),C,M_rib,True)
    L.tube('Pell bow '+'LR'[s<0],[(0,-.12,HC-.2),(s*.03,-.126,HC-.19),(s*.05,-.124,HC-.205),(s*.028,-.122,HC-.215),(0,-.12,HC-.202)],[(.004,.011)]*5,q(8,4),C,M_rib,True)
    L.tube('Pell bow tail '+'LR'[s<0],[(s*.004,-.121,HC-.203),(s*.018,-.126,HC-.245),(s*.024,-.128,HC-.28)],[(.01,.003),(.012,.003),(.014,.003)],q(8,4),C,M_rib,True)
ball('Pell bow knot',(0,-.123,HC-.202),.011,M_rib,10,6)
L.shade_all(C)
st_=L.stats(C);result={k:st_[k] for k in('parts','verts','tris')}

BONES=dict(H=H,HIP=HIP,S=SH[0],SHZ=SH[1],LX=.085*SH[0]/.215,HC=HC,hsH=1.21*H*1.0,RX=RX,RY=RY,RZ=RZ,MD=0.)
