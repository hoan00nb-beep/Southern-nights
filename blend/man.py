# A man of Mercy, built from his blueprint numbers. WHO is his sheet of parameters; LOW=True cuts the same build down to PS1.
import bpy,math,numpy as np
from mathutils import Vector
L=bpy.data.texts['snlib'].as_module();gs=L.gs;pi=math.pi
LOW=bool(globals().get('LOW',False));P=globals()['WHO'];TAG=P['tag']
MID=bool(globals().get('MID',False)) and not LOW   # the middle ground: the detailed shapes with fewer sides, small sharp pictures
def q(hi,lo):
    if LOW:return lo
    if MID:return hi if lo==0 else max(lo,int(round(math.sqrt(hi*lo))))
    return hi
if LOW:L.NAME=lambda n:n.replace(TAG,TAG+' lo',1)
if MID:L.NAME=lambda n:n.replace(TAG,TAG+' md',1)
EXPORT=bool(globals().get('EXPORT',False))      # for the game: arms straight down, legs under the game's hip joints, in a collection of its own
if EXPORT:L.NAME=lambda n:n.replace(TAG,TAG+' ex',1)
C=L.coll(TAG+(' export' if EXPORT else ' low' if LOW else ' mid' if MID else ' hi'),clear=True)
MIDSZ={'face':(256,128)}
lin=lambda h:L.srgb2lin(L.hexrgb(h))
H=P['h'];HIP=.86*H;S=P['sw']/2;SHZ=HIP+P.get('shy',.5)*H;hsH=P['hs']*H      # the game hangs everybody's arms .5 body-heights above the hip (.475 is the judge only)
RX,RY,RZ=P['f'][0]*hsH,P['f'][1]*hsH,P['f'][2]*hsH;HC=HIP+.6*H+.94*RY
fat=P.get('fat',0);lb=P.get('limb',1.0);wf=S/(.2*H);O=P['out']
LOWSZ={'face':(64,64),'coat':(16,16),'shirt':(16,16),'pants':(16,16),'hat':(16,16),'towel':(16,16),'boot':(16,16),'bib':(16,16),'vest':(16,16)}
def tex(name,arr):
    if not LOW and not MID:return L.image(TAG+' '+name,arr)
    w,h=LOWSZ[name] if LOW else MIDSZ.get(name,(32,32));arr=np.asarray(arr,np.float32);Hh,W=arr.shape[:2];a=arr[:Hh//h*h,:W//w*w].reshape(h,Hh//h,w,W//w,3).mean((1,3));return L.image(TAG+(' low ' if LOW else ' mid ')+name,np.round(a*31)/31)
def mt(name,**k):return L.mat(TAG+(' LOW ' if LOW else ' MID ' if MID else ' ')+name,closest=LOW or MID,**k)
def flat(name,hexc,rough=.8):return L.mat(TAG+' '+name,rgb=lin(hexc),rough=rough)
def cloth(name,hexc,seed=1,stripe=0,weave=.08,mud=0,w=256,h=256,bands=None):
    base=np.array(L.hexrgb(hexc),np.float32);n=L.noise2(h,w,seed);fine=np.random.default_rng(seed+7).random((h,w)).astype(np.float32)
    v=1+weave*(fine-.5)*2+.24*(n-.5);img=base[None,None,:]*v[...,None]
    if stripe:
        x=np.arange(w)[None,:];img=img*(1-.14*((x%stripe)<max(1,stripe//4)))[...,None]
    if bands:   # coloured bands across (a towel's stripes): list of (v0,v1,hex)
        yy=(np.arange(h)[:,None]+.5)/h
        for v0,v1,hx in bands:
            m_=((yy>v0)&(yy<v1))[...,None];img=np.where(m_,np.array(L.hexrgb(hx),np.float32)[None,None,:]*v[...,None],img)
    if mud:     # dried mud climbing up from the bottom edge
        yy=(np.arange(h)[:,None]+.5)/h;k=np.clip((yy-(1-mud)+.25*(n-.5))/.2,0,1)[...,None];img=img*(1-k)+np.array(L.hexrgb('#6b5a45'),np.float32)*(.8+.4*n[...,None])*k
    return tex(name,img)
def lathe(name,spec,n,m,fn=None,cap0=False,cap1=False,uvs=(1,1),lown=None,keepfn=False,a0=None,a1=None):
    """rings (z,rx,ry,cx,cy), bottom first. a0..a1 leaves the ring open (a garment's front)."""
    if LOW:
        n=lown or max(6,n//4);spec=spec[::2]+([spec[-1]] if (len(spec)-1)%2 else [])
        if not keepfn:fn=None
    if MID:n=max(8,int(round(math.sqrt(n*(lown or max(6,n//4))))))
    if a0 is None:return L.grid(name,L.rings(spec,n,fn,pi),C,m,True,cap0,cap1,True,uvs)
    R=[]
    for k,(z,rx,ry,cx,cy) in enumerate(spec):
        g0=a0(z) if callable(a0) else a0;g1=a1(z) if callable(a1) else a1;row=[]
        for i in range(n+1):
            a=g0+(g1-g0)*i/n;s=fn(a,z,k) if fn else 1.;row.append((cx+math.sin(a)*rx*s,cy-math.cos(a)*ry*s,z))
        R.append(row)
    return L.grid(name,R,C,m,False,False,False,True,uvs)
def tube(name,pts,radii,n,m,cap=True,uvs=(1,1),keep=None):
    if LOW:
        n=max(4,n//3)
        if len(pts)>3:
            kp=keep or sorted(set([0,len(pts)//2,len(pts)-1]));pts=[pts[i] for i in kp];radii=[radii[i] for i in kp]
    if MID:n=max(5,int(round(math.sqrt(n*max(4,n//3)))))
    return L.tube(name,pts,radii,n,C,m,cap,1.0,True,uvs)
def ball(name,c0,r,m,n=12,mm=8,sq=(1,1,1)):
    if LOW:n,mm=min(n,5),min(mm,3)
    if MID:n,mm=min(n,8),min(mm,5)
    Pp=[[(c0[0]+math.sin(2*pi*i/n)*math.sin(pi*j/mm)*r*sq[0],c0[1]-math.cos(2*pi*i/n)*math.sin(pi*j/mm)*r*sq[1],c0[2]-math.cos(pi*j/mm)*r*sq[2]) for i in range(n)] for j in range(mm+1)]
    return L.grid(name,Pp,C,m,True)
def strip(name,pts,wd,m,th=.004,nrm=None):
    """A flat band through the points (a strap, a tie end). nrm: which way its face looks."""
    pts=[Vector(p) for p in pts];R=[]
    for k,p in enumerate(pts):
        d=(pts[min(k+1,len(pts)-1)]-pts[max(k-1,0)]).normalized();nn=Vector(nrm[k] if nrm else (0,-1,0));x=d.cross(nn)
        if x.length<1e-5:x=Vector((1,0,0))
        x.normalize();y=x.cross(d).normalized();w_=wd[k] if isinstance(wd,(list,tuple)) else wd
        R.append([tuple(p+x*w_/2+y*th),tuple(p+x*w_/2-y*th),tuple(p-x*w_/2-y*th),tuple(p-x*w_/2+y*th)])
    return L.grid(name,R,C,m,True,True,True,False)
# ---------------- the head ----------------
F=P.get('face',{});AGE=F.get('age',1)/5.;ND=F.get('nd',0.);MD=F.get('md',0.)
def skull(nx,ny,nz):
    f=max(0.,nz);X=abs(nx);x=nx*RX;y=ny*RY;z=nz*RZ;k=hsH
    z+=f*k*(F.get('nose',1)*(.03*gs(nx,ny,0,-.03-ND*.6,.085,.13+ND*.5)+.02*gs(nx,ny,0,.16,.06,.17)+.012*gs(nx,ny,0,-.11-ND,.095,.055)+.007*gs(X,ny,.115,-.14-ND,.05,.045))
        -.028*gs(X,ny,.36,.165,.15,.085)+(.012+.006*F.get('brow',.5))*gs(X,ny,.34,.34,.24,.065)+.004*gs(X,ny,.36,.2,.13,.03)
        +.011*gs(X,ny,.62,-.02,.16,.12)-F.get('gaunt',.4)*.018*gs(X,ny,.6,-.33,.16,.16)
        +F.get('jowl',0)*.02*gs(X,ny,.45,-.67,.18,.15)-.008*gs(X,ny,.9,.25,.25,.5)
        +.005*gs(nx,ny,0,-.47-MD,.26,.07)-.006*gs(nx,ny,0,-.475-MD,.34,.014)
        +(.012+.012*F.get('chin',.5))*gs(nx,ny,0,-.84,.22,.13)
        +F.get('beardv',0)*.012*gs(nx,ny,0,-.7,.75,.35))
    ax,ay,bx,by=.15,-.14,.33,-.56;t=max(0.,min(1.,((X-ax)*(bx-ax)+(ny-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)));d=math.hypot(X-(ax+t*(bx-ax)),ny-(ay+t*(by-ay)))
    z-=f*k*(.004+.007*AGE)*math.exp(-(d/.04)**2)
    low=max(0.,min(1.,-ny*1.2-.1));x*=1-F.get('taper',.3)*low*.42;y-=F.get('chin',.5)*low*low*.03*k
    if F.get('jowl',0) and ny<-.72:
        kk=min(1.,(-.72-ny)/.28);x*=1+.1*kk*(1-X);z+=.012*kk*f*k
    return x,y,z
THM=1.92 if LOW else pi
def head():
    if LOW:
        THS=[math.radians(d) for d in(-180,-140,-105,-78,-56,-38,-22,-9,0,9,22,38,56,78,105,140)];NYS=[1,.93,.74,.52,.36,.21,.08,-.05,-.14,-.3,-.47,-.62,-.8,-.93,-1]
    elif MID:
        m,n=26,40;THS=[pi*(.55*u+.45*u**3) for u in [2*i/n-1 for i in range(n)]];NYS=[math.cos(pi*j/m) for j in range(m+1)]
    else:
        m,n=64,96;THS=[2*pi*i/n-pi for i in range(n)];NYS=[math.cos(pi*j/m) for j in range(m+1)]
    n=len(THS);m=len(NYS)-1;Pp=[]
    for ny in NYS:
        sp=math.sqrt(max(0.,1-ny*ny));Pp.append([(lambda v:(v[0],-v[2],HC+v[1]))(skull(math.sin(th)*sp,ny,math.cos(th)*sp)) for th in THS])
    o=L.grid(TAG+' head',Pp[::-1],C,None,True,False,False);uv=o.data.uv_layers[0]
    for p_ in o.data.polygons:
        for li in p_.loop_indices:
            vi=o.data.loops[li].vertex_index;j=m-vi//n;i=vi%n;uv.data[li].uv=(min(1.,max(0.,.5+THS[i]/(2*THM))),1-math.acos(max(-1.,min(1.,NYS[j])))/pi)
    if not LOW:
        for p_ in o.data.polygons:
            us=[uv.data[li].uv[0] for li in p_.loop_indices]
            if max(us)-min(us)>.5:
                for li in p_.loop_indices:
                    if uv.data[li].uv[0]<.5:uv.data[li].uv[0]+=1
    return o
def face_paint(W=1024,Hh=None):
    Hh=Hh or (1024 if LOW else 512);skin=np.array(L.hexrgb(P['skin']),np.float32);hair=np.array(L.hexrgb(P['hair']),np.float32)
    v,u=np.mgrid[0:Hh,0:W];th=((u+.5)/W-.5)*2*THM;ph=(v+.5)/Hh*pi;nx=np.sin(th)*np.sin(ph);ny=np.cos(ph);nz=np.cos(th)*np.sin(ph);X=np.abs(nx)
    img=np.broadcast_to(skin,(Hh,W,3)).copy();n1=L.noise2(Hh,W,P.get('seed',3)+11);n2=L.noise2(Hh,W,P.get('seed',3)+12,((24,1.),(48,.6),(96,.3)))
    img*=(1+.1*(n1-.5)+.06*(n2-.5))[...,None];sh=skin*np.array((.5,.34,.3),np.float32)/np.maximum(skin,.01)
    def g(x0,y0,sx,sy,XX=X):return np.exp(-((XX-x0)/sx)**2-((ny-y0)/sy)**2)*(nz>0)
    def dark(mask,amt,tint=None):
        nonlocal img;k=np.clip(mask*amt,0,1)[...,None];img=img*(1-k)+img*np.array(tint or (.55,.38,.33),np.float32)*k
    dark(g(.36,.15,.2,.12),.55+.2*AGE+.3*F.get('hollow',0));dark(g(.6,-.33,.2,.2),.2+.2*F.get('gaunt',.4))
    def line(pts,wd,amt,sym=True,wob=.012):
        XX=X if sym else nx;d=np.full(XX.shape,9.,np.float32);tt=np.zeros(XX.shape,np.float32);N=len(pts)-1;wy=ny+wob*(n2-.5)*2;wx=XX+wob*(n1-.5)
        for k_,((ax,ay),(bx,by)) in enumerate(zip(pts[:-1],pts[1:])):
            t=np.clip(((wx-ax)*(bx-ax)+(wy-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2+1e-9),0,1);dd=np.hypot(wx-(ax+t*(bx-ax)),wy-(ay+t*(by-ay)));m_=dd<d;d=np.where(m_,dd,d);tt=np.where(m_,(k_+t)/N,tt)
        taper=np.sin(np.clip(tt,0,1)*pi)**.6;dark(np.exp(-(d/(wd*(.45+.55*taper)))**2)*(nz>0)*(.55+.45*taper)*(.6+.8*np.clip(n2,0,1)),amt,(.52,.35,.31))
    if AGE>.15:
        for yy,amp,xe in((.47,.38,.52),(.545,.34,.56),(.62,.26,.5)):line([(0,yy+.014),(.14,yy+.006),(.3,yy-.012),(xe,yy-.05)],.011,amp*AGE)
        for k_ in range(3):line([(.535,.19-.035*k_),(.6,.2-.05*k_),(.67,.2-.075*k_)],.006,.26*AGE,wob=.006)
        line([(.2,.085),(.3,.05),(.42,.045),(.52,.09)],.02,.34*AGE,wob=.006)
    line([(.14,-.13),(.2,-.26),(.26,-.4),(.33,-.57)],.022,.2+.35*AGE,wob=.008)
    if P.get('eyes',1) or P.get('lids',0):
        line([(.2,.2),(.28,.228),(.38,.232),(.5,.195)],.012,.5,wob=.004);dark(g(.36,.19,.11,.03),.4)
    hc=lambda sc=1.:hair[None,None,:]*((.8+.12*np.sin(X*34+ny*9+7*n1)+.34*(n2-.5))*sc)[...,None]
    def put(mask,col,a=1.):
        nonlocal img;k=np.clip(mask*a,0,1)[...,None];img=img*(1-k)+col*k
    if P.get('brows',1):
        b=np.exp(-((X-.36)/.16)**2-((ny-(.33-.25*(X-.36)**2+.06*F.get('brow',.5)*(X-.36)))/(.02+.012*F.get('brow',.5)))**2)*(nz>0);put(b*(.5+.8*n2),hc(.8),.85)
    yc=-.475-MD-.05*X*X
    def mouth():
        lip=np.exp(-((ny-yc)/.024)**2)*(X<.28)*(nz>0);put(lip,skin[None,None,:]*np.array((.8,.55,.52),np.float32),.55)
        dark(np.exp(-((ny-yc)/.008)**2)*(X<.28)*(nz>0),.75,(.28,.14,.13))
    if P.get('facial')!='beard':mouth()
    put(np.exp(-(nx/.11)**2-((ny+.09+ND)/.08)**2)*(nz>0),skin[None,None,:]*np.array((1,.72,.66),np.float32),.2+.2*F.get('red',0))
    # ---- hair ----
    st=P.get('hairstyle','short');athn=np.abs(th)
    if st=='short':hl=.6+.03*np.sin(th*4.3+1)+.1*(n1-.5)-.16*np.clip(X-.4,0,1);hm=((ny>hl)&(nz>-.2))|(athn>1.3+.1*(n1-.5)+.55*np.clip(-ny-.1,0,1))|(nz<-.3)
    elif st=='balding':hm=((athn>1.25+.1*(n1-.5))&(ny<.5+.1*n2)&(ny>-.5-athn*.12+.3))|((nz<-.35)&(ny<.55)&(ny>-.45))
    elif st=='bald':hm=((nz<-.5)&(ny<.3)&(ny>-.35)&(n2>.62))
    else:hm=np.zeros(nx.shape,bool)
    ear=(athn>1.3)&(athn<1.62)&(ny<-.02)&(ny>-.5)
    img=np.where((hm&~ear)[...,None],hc(),img)
    # ---- on the face ----
    fh=P.get('facial')
    if fh=='stash':
        m_=np.exp(-((ny-(-.33-MD*.85-.42*X*X))/.05)**2)*(X<.34)*(nz>0);put(np.clip(m_*1.6,0,1)*(.7+.6*n2),hc(.85),1)
    if fh=='beard':
        m_=((ny<-.2-.25*(1-np.clip(X/.75,0,1))+.06*(n1-.5))&(ny>-.97)&(nz>-.1))|((ny<-.28)&(ny>-.42)&(X<.3)&(nz>0));put(m_*(.75+.5*n2),hc(.9),1)
        put(np.exp(-((ny-yc+.012)/.014)**2)*(X<.17)*(nz>0),skin[None,None,:]*np.array((.72,.5,.48),np.float32),.8);dark(np.exp(-((ny-yc)/.007)**2)*(X<.2)*(nz>0),.8,(.2,.1,.1))
    if fh=='stub':
        r_=np.random.default_rng(9).random(nx.shape);m_=np.clip((-.2-.22*(1-np.clip(X/.7,0,1))-ny)/.1,0,1)*(ny>-.95)*(nz>-.05);put(m_*(r_>.5),hc(.75),.3);put(m_,hc(.8),.12)
    return tex('face',img)
hd=head();hd.data.materials.append(mt('skin',img=face_paint(),rough=.8));M_skin=flat('hand skin',P.get('glove') or P['skin'])
M_eye=L.mat('SN eye',rgb=(.004,.004,.004),rough=.35)
for s in(-1,1):
    if P.get('eyes',1):
        if LOW:
            th_=s*math.radians(22);x,y,z=skull(math.sin(th_)*math.sqrt(1-.21**2),.21,math.cos(th_)*math.sqrt(1-.21**2));ball(TAG+' eye '+'LR'[s<0],(x,-z-.002,HC+y-.004),.0075*hsH,M_eye)
        else:
            x,y,z=skull(s*.36*.93,.2,.905);ball(TAG+' eye '+'LR'[s<0],(x,-z+(.001 if MID else .0035),HC+y-.007),(.0068 if MID else .0062)*hsH,M_eye)
    ex=s*RX*.9;Pp=[]
    for j in range(q(9,3)):
        t=j/(q(9,3)-1);row=[]
        for i in range(q(10,4)):
            a=2*pi*i/q(10,4);rr=(.008+.017*math.sin(pi*t)**.7)*hsH;row.append((ex+s*(.002+.007*math.sin(pi*t)+.004*math.cos(a))*hsH,.014*hsH+rr*.9*math.sin(a)*.6+.008*t*hsH,HC-.07*hsH+.07*hsH*t+rr*math.cos(a)*.25))
        Pp.append(row)
    L.grid(TAG+' ear '+'LR'[s<0],Pp,C,flat('ear skin',P['skin']),True,True,True)
# ---------------- torso ----------------
bz=lambda k:HIP+k*H
BEL=O.get('belly',1.0);SY=P.get('shy',.5)-.475      # the shoulders of the coat ride up with the shoulder joints
TS=[(bz(-.05),.150+.012*fat,.108+.012*fat,0,.004),(bz(.07),.147+.045*fat*BEL,.106+.05*fat*BEL,0,.002-.022*fat*BEL),(bz(.14),.150+.062*fat*BEL,.110+.072*fat*BEL,0,-.032*fat*BEL),(bz(.2),.153+.06*fat*BEL,.113+.07*fat*BEL,0,-.031*fat*BEL),(bz(.27),.164+.036*fat*BEL,.117+.046*fat*BEL,0,-.02*fat*BEL),(bz(.34),.174+.016*fat,.12+.02*fat,0,-.008*fat),(bz(.41+SY*.8),.178+.012*fat,.114+.012*fat,0,0),(bz(.455+SY),.172,.104,0,.004),(bz(.495+SY*.6),.148,.092,0,.008),(bz(.53),.085,.074,0,.012),(bz(.56),.052,.055,0,.014)]
TD=P.get('td',1.);TW=P.get('tw',1.)
TS=[(z,rx*H*wf*(TW if z<bz(.3) else 1+(TW-1)*.4 if z<bz(.42) else 1),ry*H*(.75+.25*wf)*(TD if z<bz(.5) else 1),cx,cy*H) for z,rx,ry,cx,cy in TS]
def tor(z):
    """the torso's half width, half depth and centre at height z"""
    for (z0,a0,b0,x0,y0),(z1,a1,b1,x1,y1) in zip(TS[:-1],TS[1:]):
        if z<=z1 or z1==TS[-1][0]:
            t=max(0.,min(1.,(z-z0)/(z1-z0)));return a0+(a1-a0)*t,b0+(b1-b0)*t,x0+(x1-x0)*t,y0+(y1-y0)*t
def on(a,z,off=.0):
    rx,ry,cx,cy=tor(z);return (cx+math.sin(a)*(rx+off),cy-math.cos(a)*(ry+off),z)
def shell(name,z0,z1,grow,m,n=40,a0=None,a1=None,rows=10,uvs=(3,3),lown=12,cap0=False):
    zs=sorted(set([z0,z1]+[z for z,*_ in TS if z0<z<z1]));spec=[]
    for z in zs:
        rx,ry,cx,cy=tor(z);spec.append((z,rx+grow,ry+grow,cx,cy))
    return lathe(name,spec,n,m,None,cap0,False,uvs,lown,False,a0,a1)
M_shirt=mt('shirt',img=cloth('shirt',O['shirt'],seed=2));M_coat=mt('coat',img=cloth('coat',O['coat'],seed=3,weave=O.get('weave',.1),stripe=O.get('stripe',0)))
M_pants=mt('pants',img=cloth('pants',O['pants'],seed=4,stripe=O.get('pstripe',0)));M_dark=flat('leather',O.get('leather','#2a1d15'),.6);M_btn=flat('button',O.get('btn','#0f0d0d'),.4)
tube(TAG+' neck',[(0,.012*H,bz(.52)),(0,.014*H,bz(.6)+.02)],[(.05*H*(.8+.2*wf),.052*H),(.046*H*(.8+.2*wf),.05*H)],16,flat('neck skin',P['skin']),False)
shell(TAG+' shirt',bz(.075),bz(.56),0,M_shirt,40)
kind=O.get('top','jacket')   # jacket: open down the front. coat: shut, buttoned. vest: no sleeves. none: just the shirt
gap=O.get('gap',.5);JO=.02*H
if kind in('jacket','vest'):
    g=lambda z:gap*(.35+.65*max(0.,min(1.,(bz(.5)-z)/(.45*H))))
    shell(TAG+' '+kind,bz(O.get('hem',.05 if kind=='vest' else -.06)),bz(.5),JO,mt('vest',img=cloth('vest',O['coat'],seed=3,weave=.1)) if kind=='vest' else M_coat,40,lambda z:g(z),lambda z:2*pi-g(z))
    if 'kerch' not in O.get('acc',{}):lathe(TAG+' collar',[(bz(.495),.104*H*wf,.088*H,0,.012*H),(bz(.53),.088*H*wf,.078*H,0,.013*H),(bz(.56),.08*H,.072*H,0,.014*H)],28,M_coat if kind=='jacket' else M_shirt,None,False,False,(2,1),8,False,.35,2*pi-.35)
elif kind in('coat','smock'):
    shell(TAG+' coat',bz(O.get('hem',-.06)),bz(.535),JO,M_coat,40)
    lathe(TAG+' collar',[(bz(.525),.082*H*wf,.076*H,0,.012*H),(bz(.565),.064*H,.064*H,0,.014*H),(bz(.585),.062*H,.062*H,0,.014*H)],28,M_coat,None,False,False,(2,1),8)
    nb=O.get('buttons',5) if kind=='coat' else 0
    for k in range(q(nb,0) if nb else 0):
        z=bz(.02+.44*k/(nb-1));ball(TAG+' button %d'%k,on(O.get('btna',0),z,JO+.004*H),.011*H,M_btn,10,6,(1,.5,1))
# ---------------- arms ----------------
from mathutils import Matrix
APOSE=0. if EXPORT else math.radians(P.get('apose',17))
def swing(before,s):
    """swing every part made since `before` out about the shoulder joint, so he stands with his arms a little away from his sides"""
    Mx=Matrix.Translation((s*S,0,SHZ))@Matrix.Rotation(-s*APOSE,4,'Y')@Matrix.Translation((-s*S,0,-SHZ))
    for o in C.objects:
        if o.name not in before and o.type=='MESH':o.data.transform(Mx);o.data.update()
names=lambda:set(o.name for o in C.objects)
SL=M_coat if kind in('jacket','coat','smock') else M_shirt;ar=.058*H*lb
for s in(-1,1):
    n_='LR'[s<0];el=(s*(S+.02*H),0,SHZ-.3*H);wr=(s*(S+.034*H),-.012*H,SHZ-.58*H)
    bf=names()
    ball(TAG+' shoulder '+n_,(s*S,0,SHZ),ar*1.12,SL,12,8)      # right on the joint and a little bigger than the sleeve, so it covers the sleeve's top however the arm turns
    tube(TAG+' upper sleeve '+n_,[(s*S,0,SHZ),(s*(S+.006*H),0,SHZ-.07*H),(s*(S+.015*H),0,SHZ-.18*H),el],[ar*1.08,ar*1.1,ar,ar*.9],q(18,6),SL,True,(2,2),[0,1,3])
    tube(TAG+' forearm sleeve '+n_,[(el[0],el[1],el[2]+.02*H),(s*(S+.028*H),-.006*H,SHZ-.44*H),(s*(S+.033*H),-.011*H,SHZ-.565*H)],[ar*.87,ar*.8,ar*.7],q(18,6),SL,True,(2,2))
    lathe(TAG+' cuff '+n_,[(wr[2]-.012*H,ar*.74,ar*.74,wr[0],wr[1]),(wr[2]+.004*H,ar*.78,ar*.78,wr[0],wr[1]),(wr[2]+.03*H,ar*.76,ar*.76,wr[0],wr[1])],18,M_dark if P.get('glove') else SL)
    hx,hy,hz=wr[0],wr[1],wr[2]-.012*H;k=H*P.get('hand',1.05)
    if LOW:tube(TAG+' hand '+n_,[(hx,hy,hz),(hx,hy-.003*k,hz-.045*k),(hx,hy-.008*k,hz-.1*k),(hx-s*.003*k,hy-.012*k,hz-.135*k)],[(.022*k,.014*k),(.036*k,.014*k),(.033*k,.012*k),(.018*k,.008*k)],18,M_skin,True,keep=[0,1,2,3])
    else:
        tube(TAG+' palm '+n_,[(hx,hy,hz),(hx,hy-.002*k,hz-.03*k),(hx,hy-.004*k,hz-.062*k),(hx,hy-.006*k,hz-.08*k)],[(.022*k,.014*k),(.034*k,.0135*k),(.037*k,.013*k),(.033*k,.011*k)],14,M_skin)
        for f in range(4):
            fy=hy-.006*k+(-.026+.0175*f)*k;ln=(.058,.068,.063,.05)[f]*k
            L.tube(TAG+' finger %s%d'%(n_,f),[(hx+s*.002*k,fy,hz-.072*k),(hx+s*.004*k,fy,hz-.072*k-ln*.42),(hx+s*.002*k,fy-.002*k,hz-.072*k-ln*.75),(hx-s*.004*k,fy-.004*k,hz-.072*k-ln)],[.0082*k,.009*k,.0074*k,.006*k],q(8,4),C,M_skin,True)
        L.tube(TAG+' thumb '+n_,[(hx-s*.004*k,hy-.024*k,hz-.022*k),(hx-s*.012*k,hy-.042*k,hz-.05*k),(hx-s*.014*k,hy-.05*k,hz-.074*k)],[.0105*k,.0095*k,.007*k],q(8,4),C,M_skin,True)
    swing(bf,s)
# ---------------- legs ----------------
LX=(.085*S/.215) if EXPORT else .092*H*(.8+.2*wf);th_=.082*H*lb;KN=HIP-.41*H;AN=HIP-.81*H
_r=tor(bz(-.05));_b=tor(bz(.07));_t=tor(bz(.09));_sd=min(_r[1]*.97,th_*1.16)      # the seat is never deeper than the thighs under it
lathe(TAG+' seat',[(bz(-.062),_r[0]*.22,_sd*.4,0,_r[3]),(bz(-.048),_r[0]*.62,_sd*.74,0,_r[3]),(bz(-.028),_r[0]+.004*H,_sd,0,_r[3]),(bz(.07),_b[0]+.004*H,_b[1]+.004*H,0,_b[3]),(bz(.09),_t[0]+.004*H,_t[1]+.004*H,0,_t[3])],36,M_pants,None,True,False,(3,1),10)
lathe(TAG+' belt',[(bz(.062),tor(bz(.07))[0]+.007*H,tor(bz(.07))[1]+.007*H,0,tor(bz(.07))[3]),(bz(.092),tor(bz(.09))[0]+.007*H,tor(bz(.09))[1]+.007*H,0,tor(bz(.09))[3])],36,M_dark,lown=10)
BOOT=O.get('boot','shoe');M_boot=mt('boot',img=cloth('boot',O.get('bootc','#2a1d15'),seed=6,weave=.05,mud=O.get('mud',0))) if BOOT=='tall' else M_dark
for s in(-1,1):
    n_='LR'[s<0];x=s*LX
    tube(TAG+' thigh '+n_,[(x*.92,0,HIP-.012*H),(x,0,HIP-.14*H),(x,-.002*H,HIP-.28*H),(x,-.004*H,KN)],[(th_*1.16,th_*1.18),th_*1.04,th_*.95,th_*.86],q(18,6),M_pants,True,(2,2),[0,1,3])
    tube(TAG+' shin '+n_,[(x,-.004*H,KN+.02*H),(x,0,KN-.2*H),(x,.002*H,AN+.004*H)],[th_*.83,th_*.78,th_*.72],q(18,6),M_pants,True,(2,2))
    if BOOT=='tall':tube(TAG+' boot shaft '+n_,[(x,-.003*H,KN-.03*H),(x,0,KN-.2*H),(x,.002*H,AN+.02*H)],[th_*.95,th_*.86,th_*.8],q(16,6),M_boot,False,(2,2))
    tube(TAG+' shoe '+n_,[(x,.05*H,AN-.012*H),(x,-.02*H,AN-.014*H),(x,-.09*H,AN-.02*H),(x,-.135*H,AN-.03*H),(x,-.155*H,AN-.036*H)],[(.044*H,.036*H),(.047*H,.04*H),(.046*H,.032*H),(.04*H,.022*H),(.022*H,.012*H)],q(12,5),M_boot if BOOT=='tall' else M_dark,True,keep=[0,2,4])
    if not LOW:lathe(TAG+' heel '+n_,[(.001,.036*H,.03*H,x,.045*H),(.02*H,.038*H,.032*H,x,.045*H)],12,M_dark,cap0=True)
# ---------------- what he wears ----------------
A=O.get('acc',{})
if 'susp' in A:
    M_s=flat('suspenders',A['susp'],.7)
    for s in(-1,1):
        a=s*.24;zz=[bz(.09),bz(.2),bz(.3),bz(.4),bz(.47)]
        strip(TAG+' suspender front '+'LR'[s<0],[on(a*(1-.25*i/4),z,.008*H) for i,z in enumerate(zz)],.024*H,M_s,.003,[(math.sin(a),-math.cos(a),0)]*5)
        if not LOW:strip(TAG+' suspender back '+'LR'[s<0],[on(pi-a*(1-.6*i/4),z,.008*H) for i,z in enumerate(zz)],.024*H,M_s,.003,[(math.sin(pi-a),-math.cos(pi-a),0)]*5)
if 'kerch' in A:
    M_k=flat('kerchief',A['kerch'],.85);z1=bz(.535)
    lathe(TAG+' kerchief roll',[(z1-.012*H,.068*H,.066*H,0,.012*H),(z1+.012*H,.064*H,.064*H,0,.013*H),(z1+.03*H,.057*H,.059*H,0,.014*H)],24,M_k,lown=8)
    pts=[];nk=q(7,3)
    for j in range(nk):
        t=j/(nk-1);z=z1-.004*H-t*.15*H;hw=(1-t)*.075*H*wf+.002;row=[]
        for i in range(q(7,3)):
            u=i/(q(7,3)-1)*2-1;a=u*hw/max(.05,tor(z)[1]);row.append(on(a,z,JO+.01*H*(1-.5*t)))
        pts.append(row)
    L.grid(TAG+' kerchief',pts,C,M_k,False)
if 'bowtie' in A:
    M_b=flat('bow tie',A['bowtie'],.6);z=bz(.535);y=tor(z)[3]-tor(z)[1]-.02*H
    for s in(-1,1):tube(TAG+' bow '+'LR'[s<0],[(0,y,z),(s*.028*H,y-.004*H,z),(s*.05*H,y-.002*H,z)],[(.006*H,.008*H),(.008*H,.02*H),(.008*H,.026*H)],8,M_b,True,keep=[0,1,2])
    ball(TAG+' bow knot',(0,y-.004*H,z),.011*H,M_b,10,6)
if 'band' in A:      # the mourning band on his left arm
    bf=names();z=SHZ-.14*H;lathe(TAG+' arm band',[(z-.022*H,ar*1.08,ar*1.08,S+.012*H,0),(z+.022*H,ar*1.1,ar*1.1,S+.01*H,0)],16,flat('arm band',A['band'],.8),lown=6);swing(bf,1)
if 'garter' in A:
    for s in(-1,1):
        bf=names();z=SHZ-.2*H;lathe(TAG+' garter '+'LR'[s<0],[(z-.012*H,ar*1.06,ar*1.06,s*(S+.016*H),0),(z,ar*1.12,ar*1.12,s*(S+.016*H),0),(z+.012*H,ar*1.06,ar*1.06,s*(S+.016*H),0)],16,flat('garter',A['garter'],.7),lown=6);swing(bf,s)
if 'chain' in A:
    M_c=flat('chain',A['chain'],.35);z0=bz(.2)
    if LOW or MID:strip(TAG+' chain',[on(.05+.14*i,z0-.02*H*math.sin(pi*i/3),JO+.006*H) for i in range(4)],.01*H,M_c,.002)
    if MID:ball(TAG+' watch',on(.5,z0-.004*H,JO+.008*H),.014*H,M_c,12,6,(1,.4,1))
    if not LOW and not MID:
        for i in range(9):ball(TAG+' chain %d'%i,on(.05+.055*i,z0-.022*H*math.sin(pi*i/8),JO+.006*H),.0055*H,M_c,8,5)
        ball(TAG+' watch',on(.5,z0-.004*H,JO+.008*H),.014*H,M_c,12,6,(1,.4,1))
if 'bib' in A:        # bib overalls over the shirt: the panel, two straps, a pocket, two brass buttons
    M_b=mt('bib',img=cloth('bib',A['bib'],seed=8,stripe=6,weave=.08));zt=bz(.4);pts=[]
    for j in range(q(8,3)):
        z=bz(.09)+(zt-bz(.09))*j/(q(8,3)-1);hw=.5-.14*j/(q(8,3)-1);pts.append([on(-hw+2*hw*i/(q(9,3)-1),z,JO+.008*H) for i in range(q(9,3))])
    L.grid(TAG+' bib',pts,C,M_b,False,uvscale=(2,2))
    for s in(-1,1):
        strip(TAG+' bib strap '+'LR'[s<0],[on(s*.34,zt-.01*H,JO+.01*H),on(s*.4,bz(.455),JO+.01*H),on(s*.62,bz(.5),JO+.006*H),on(pi-s*.5,bz(.47),JO+.008*H),on(pi-s*.3,bz(.3),JO+.008*H),on(pi-s*.2,bz(.09),JO+.008*H)],.034*H,M_b,.003,[(s*.3,-1,0),(s*.35,-1,.2),(s*.5,-.3,1),(s*.4,1,.3),(s*.2,1,0),(s*.2,1,0)])
        if not LOW:ball(TAG+' bib button '+'LR'[s<0],on(s*.34,zt-.02*H,JO+.02*H),.011*H,flat('brass','#c9a23a',.35),10,6,(1,.5,1))
    if not LOW:
        pts=[[on(-.16+.32*i/3,bz(.24)+.07*H*j/2,JO+.014*H) for i in range(4)] for j in range(3)];L.grid(TAG+' bib pocket',pts,C,M_b,False)
if 'towel' in A:      # over his left shoulder, hanging down front and back
    M_t=mt('towel',img=cloth('towel',A['towel'],seed=9,weave=.14,bands=[(.08,.13,'#b3261e'),(.17,.2,'#b3261e'),(.8,.83,'#b3261e'),(.87,.92,'#b3261e')]));a=.62;pts=[];zz=[bz(.17),bz(.27),bz(.37),bz(.45),bz(.497)]
    path=[on(a,z,JO+.012*H) for z in zz]+[(S*.72,.01*H,bz(.512)+JO)]+[on(pi-a,z,JO+.012*H) for z in zz[::-1][:4]]
    nrm=[(math.sin(a),-math.cos(a),0)]*5+[(0,0,1)]+[(math.sin(pi-a),-math.cos(pi-a),0)]*4
    strip(TAG+' towel',path,.085*H,M_t,.005,nrm)
if 'comb' in A:
    strip(TAG+' comb',[on(-.4,bz(.375),JO+.01*H),on(-.4,bz(.41),JO+.01*H)],.032*H,flat('comb',A['comb'],.4),.003,[(math.sin(-.4),-math.cos(-.4),0)]*2)
if 'bandage' in A:    # cloth wrapped flat round his left hand
    bf=names();k=H*P.get('hand',1.05);hx,hy,hz=S+.034*H,-.012*H,SHZ-.592*H
    tube(TAG+' bandage',[(hx,hy-.001*k,hz-.012*k),(hx,hy-.003*k,hz-.04*k),(hx,hy-.005*k,hz-.07*k)],[(.03*k,.0165*k),(.039*k,.0165*k),(.04*k,.016*k)],14,flat('bandage',A['bandage'],.95),False,keep=[0,1,2]);swing(bf,1)
if 'standcollar' in A:
    lathe(TAG+' stand collar',[(bz(.53),.07*H*wf,.068*H,0,.012*H),(bz(.585),.06*H,.062*H,0,.014*H)],24,flat('stand collar',A['standcollar'],.9),lown=8)
# ---------------- hats ----------------
hat=O.get('hat')
if hat:
    M_h=mt('hat',img=cloth('hat',O['hatc'],seed=11,weave=.07));zb=HC+RY*.6;cy=.012*hsH;rx=RX*.9;ry=RZ*.94;M_hb=flat('hat band',O.get('hatband','#1a1512'),.6)
    if hat=='stet':
        def pinch(a,z,k):return 1-(.1*abs(math.sin(a)) if k>=3 else 0)
        lathe(TAG+' hat crown',[(zb,rx,ry,0,cy),(zb+.05*hsH,rx*.98,ry*.98,0,cy),(zb+.1*hsH,rx*.93,ry*.93,0,cy),(zb+.135*hsH,rx*.84,ry*.86,0,cy),(zb+.142*hsH,rx*.6,ry*.66,0,cy)],28,M_h,pinch,False,True,(3,1),10,True)
        def curl(a,z,k):return 1+(.04*math.cos(2*a) if k else 0)
        Pp=[]
        for j,(r_,dz) in enumerate(((1.0,0),(1.4,-.004),(1.85,.002),(2.1,.014))):
            Pp.append([(math.sin(2*pi*i/q(32,12))*rx*r_*(1.0+.03*abs(math.cos(2*pi*i/q(32,12)))),cy-math.cos(2*pi*i/q(32,12))*ry*r_,zb+(dz+(.03*abs(math.sin(2*pi*i/q(32,12)))**2 if j>1 else 0))*hsH) for i in range(q(32,12))])
        L.grid(TAG+' hat brim',Pp,C,M_h,True,uvscale=(3,1))
        lathe(TAG+' hat band',[(zb+.002,rx*1.012,ry*1.012,0,cy),(zb+.03*hsH,rx*1.0,ry*1.0,0,cy)],28,M_hb,lown=10)
    if hat=='bowl':
        lathe(TAG+' hat crown',[(zb,rx,ry,0,cy),(zb+.045*hsH,rx*.99,ry*.99,0,cy),(zb+.085*hsH,rx*.93,ry*.93,0,cy),(zb+.115*hsH,rx*.78,ry*.78,0,cy),(zb+.132*hsH,rx*.5,ry*.5,0,cy),(zb+.138*hsH,rx*.2,ry*.2,0,cy)],28,M_h,None,False,True,(3,1),10)
        lathe(TAG+' hat brim',[(zb+.012*hsH,rx*1.46,ry*1.42,0,cy),(zb-.002,rx*1.36,ry*1.32,0,cy),(zb,rx*1.0,ry*1.0,0,cy)],28,M_h,lown=10)
        lathe(TAG+' hat band',[(zb+.002,rx*1.012,ry*1.012,0,cy),(zb+.028*hsH,rx*1.005,ry*1.005,0,cy)],28,M_hb,lown=10)
    if hat=='cap':
        lathe(TAG+' hat crown',[(zb-.01*hsH,rx*1.0,ry*1.0,0,cy),(zb+.025*hsH,rx*1.05,ry*1.05,0,cy),(zb+.06*hsH,rx*1.14,ry*1.14,0,cy),(zb+.08*hsH,rx*1.08,ry*1.08,0,cy),(zb+.088*hsH,rx*.5,ry*.5,0,cy)],28,M_h,None,False,True,(3,1),10)
        Pp=[]
        for j in range(q(4,2)):
            t=j/(q(4,2)-1);Pp.append([(math.sin(a_)*rx*(1+.42*t*math.cos(a_)**2),cy-math.cos(a_)*ry*(1+.5*t)-.0,zb-.004*hsH-.022*hsH*t) for a_ in [(-.95+1.9*i/(q(9,5)-1)) for i in range(q(9,5))]])
        L.grid(TAG+' hat visor',Pp,C,M_hb,False)
L.shade_all(C)
for o in C.objects:
    if o.type=='MESH' and hasattr(o.data,'set_sharp_from_angle'):o.data.set_sharp_from_angle(angle=math.radians(66))
st_=L.stats(C);result={k:st_[k] for k in('parts','verts','tris')}

BONES=dict(H=H,HIP=HIP,S=S,SHZ=SHZ,LX=LX,HC=HC,hsH=hsH,RX=RX,RY=RY,RZ=RZ,MD=MD)
