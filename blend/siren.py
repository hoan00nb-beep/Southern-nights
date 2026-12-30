# The woman in the water. Her look comes from the game as it stands (green scaled skin, gator eyes, ear fins, wet ropes of hair, a weed mantle,
# a scaled tail with a two-finned fluke). Proportions checked against the "Rosie (Mermaid)" reference: head 30% of waist-to-crown, a gaunt ribbed body.
import bpy,math,numpy as np
from mathutils import Vector,Matrix
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
LV=globals().get('LEVEL','hi');K=KM.Kit('Siren',LV,low={'face':(64,64),'tail':(32,32)},mid={'face':(256,128),'tail':(64,64),'skin':(64,64)});L=K.L;gs=L.gs;q=K.q;C=K.C
W=.9;HS=1.12;HC=W+.86;RX,RY,RZ=.12305*HS,.15345*HS,.13*HS
SKIN='#8fa88f';TAIL='#56705a';HAIR='#3a4428';WEED='#566338';FIN='#5c755c'
def scales(img,u,v,n,rows=14,cols=10,amt=.3):
    r=v*rows;row=np.floor(r);fy=r-row;c=u*cols+.5*(row%2);fx=c-np.floor(c);d=np.hypot(fx-.5,fy);e=np.exp(-((d-.5)/.07)**2)+.5*np.exp(-((d-.62)/.2)**2)*(fy<.3)
    return img*(1-amt*np.clip(e,0,1))[...,None]
M_skin=K.paint('skin',SKIN,seed=2,weave=.05,blotch=.2,fn=lambda i,u,v,n:scales(i,u,v,n,10,8,.12))
def tailp(img,u,v,n):
    img=scales(img,u,v,n,18,12,.38);belly=np.exp(-((u-.5)/.12)**2)    # paler down the belly (u=.5 is the front)
    return img*(1+.35*belly)[...,None]
M_tail=K.paint('tail',TAIL,seed=3,weave=.06,blotch=.25,fn=tailp)
M_hair=K.paint('hair',HAIR,seed=4,weave=.12,blotch=.3,stripe=5);M_weed=K.paint('weed',WEED,seed=5,weave=.14,blotch=.4,stripe=7)
M_fin=K.paint('fin',FIN,seed=6,weave=.05,blotch=.2,stripe=9);M_claw=K.flat('claw','#2a3326',.5)
M_glow=K.flat('eye glow','#eaff6e',.3,emit=2.5);M_black=K.flat('eye dark','#050705',.3)
# ---------- head ----------
def skull(nx,ny,nz):
    f=max(0.,nz);X=abs(nx);x=nx*RX;y=ny*RY;z=nz*RZ;k=HS
    z+=f*k*(.018*gs(nx,ny,0,-.05,.07,.12)+.012*gs(nx,ny,0,.15,.05,.16)+.006*gs(nx,ny,0,-.12,.08,.045)   # a small flat nose
        -.034*gs(X,ny,.36,.17,.17,.1)+.01*gs(X,ny,.34,.35,.24,.06)                                         # deep sockets under a bare brow
        +.016*gs(X,ny,.6,-.02,.15,.1)-.024*gs(X,ny,.56,-.36,.17,.17)                                       # high cheekbones, hollow cheeks
        +.004*gs(nx,ny,0,-.5,.4,.06)-.007*gs(nx,ny,0,-.5,.5,.014)+.014*gs(nx,ny,0,-.86,.2,.12))            # a wide thin mouth, a small chin
    low=max(0.,min(1.,-ny*1.2-.1));x*=1-.4*low*.42;y-=.4*low*low*.03*k
    return x,y,z
def face(d):
    nx,ny,nz,X,n1,n2,th=d['nx'],d['ny'],d['nz'],d['X'],d['n1'],d['n2'],d['th'];skin=np.array(L.hexrgb(SKIN),np.float32);hair=np.array(L.hexrgb(HAIR),np.float32)
    img=np.broadcast_to(skin,nx.shape+(3,)).copy()*(1+.1*(n1-.5)+.06*(n2-.5))[...,None]
    def g(x0,y0,sx,sy):return np.exp(-((X-x0)/sx)**2-((ny-y0)/sy)**2)*(nz>0)
    def dark(mask,amt,tint=(.45,.55,.45)):
        nonlocal img;k=np.clip(mask*amt,0,1)[...,None];img=img*(1-k)+img*np.array(tint,np.float32)*k
    # scales come in from the temples, the jaw and the brow; the middle of the face stays smooth
    edge=np.clip((np.hypot(X/.75,(ny+.05)/.8)-.72)/.25,0,1)*(nz>-.3);u=(th/(2*pi)+.5);v=(1-ny)/2
    sc=scales(np.ones(nx.shape+(3,),np.float32),u*3,v*1.6,n1,14,10,.26)[...,0];img=img*(1-edge[...,None]*(1-sc[...,None]))
    dark(g(.36,.16,.2,.13),.8);dark(g(.58,-.36,.2,.2),.4)
    yc=-.5-.1*X*X;dark(np.exp(-((ny-yc)/.03)**2)*(X<.5)*(nz>0),.45,(.42,.5,.42));dark(np.exp(-((ny-yc)/.009)**2)*(X<.5)*(nz>0),.9,(.12,.16,.12))
    for k_ in range(3):dark(np.exp(-((ny-(-.2-.03*k_))/.008)**2)*(X>.5+.04*k_)*(X<.74)*(nz>0),.5)      # three lines under each cheekbone
    hm=((ny>.62+.05*np.sin(th*5)+.1*(n1-.5))&(nz>-.2))|(np.abs(th)>1.35+.1*(n1-.5))|(nz<-.3)
    hc=hair[None,None,:]*((.8+.14*np.sin(X*30+ny*8+7*n1)+.34*(n2-.5)))[...,None];return np.where(hm[...,None],hc,img)
K.head('Siren head',HC,skull,face)
for s in(-1,1):
    n_='LR'[s<0]
    if K.LOW:
        th_=s*math.radians(22);x,y,z=skull(math.sin(th_)*math.sqrt(1-.21**2),.21,math.cos(th_)*math.sqrt(1-.21**2));e=(x,-z-.004,HC+y-.006)
    else:
        x,y,z=skull(s*.36*.93,.19,.905);e=(x,-z+(-.006 if K.MID else .004),HC+y-.004)
    K.ball('Siren eye '+n_,e,.026*HS,M_glow,12,8,(1,.55,.72))
    K.ball('Siren pupil '+n_,(e[0],e[1]-.0135*HS,e[2]),.012*HS,M_black,8,6,(.28,.35,1))
    # the ear fin: three spines and the web between them
    bx,by,bz=s*RX*.93,.02*HS,HC-.02*HS;P=[];nn=q(7,3)
    for j in range(2):
        row=[]
        for i in range(nn):
            a=-.75+1.9*i/(nn-1);ln=(.02 if j==0 else .1*HS*(.75+.25*abs(math.cos(3.3*(a-.2)))));row.append((bx+s*ln*math.cos(a)*.75,by+ln*.35+.02*j,bz+ln*math.sin(a)))
        P.append(row)
    K.grid('Siren ear fin '+n_,P,M_fin,False,(2,1))
# ---------- hair: eleven wet ropes, hanging ----------
N=11
for i in range(N):
    a=1.2+i/(N-1)*(2*pi-2.4);ca,sa=math.cos(a),math.sin(a);g_=1+((i*5)%4)*.14;pts=[(sa*.095*HS,-(ca*.08-.02)*HS,HC+.075*HS)];rad=[.03]
    for j in range(1,7):
        r=.115+.028*j;pts.append((sa*r*1.05,-(ca*r*.8-.03*j),HC+.07-.125*j*g_));rad.append(.03-.0036*j)
    K.tube('Siren hair %d'%i,pts,rad,8,M_hair,True,(1,4),keep=[0,2,4,6])
K.ball('Siren hair cap',(0,.045*HS,HC+.05*HS),1,M_hair,14,8,(RX*1.0,RZ*.98,RY*.96))
# ---------- neck and body ----------
K.tube('Siren neck',[(0,.02,W+.48),(0,.03,W+.62),(0,.04,HC-RY*.8)],[(.055,.05),(.045,.045),(.047,.05)],14,M_skin,False,(1,1))
def ribs(a,z,k):      # the ribs show: a ripple down her sides
    t=(z-(W+.1))/.24;return 1+(.035*math.sin(t*pi*6)*abs(math.sin(a)) if 0<t<1 else 0)
TOR=[(W-.02,.165,.125,0,.01)]+[(W+.02+.3*i/14,.15-.025*math.sin(pi*min(1,i/7))+.03*(i/14)**2*2,.11-.012*math.sin(pi*min(1,i/7)),0,.01) for i in range(15)]+[(W+.38,.168,.108,0,.012),(W+.44,.16,.092,0,.014),(W+.48,.1,.07,0,.018),(W+.51,.056,.052,0,.02)]
K.lathe('Siren body',TOR,q(36,10),M_skin,ribs,True,False,(2,2),lown=10,keepfn=False)
# the weed mantle over her shoulders, ragged along the bottom
def drape(a,z,k):return 1+.04*math.sin(7*a+.6)+.025*math.sin(13*a)
MAN=[(W+.2,.215,.15,0,.012),(W+.27,.21,.145,0,.012),(W+.36,.2,.13,0,.012),(W+.43,.185,.11,0,.014),(W+.475,.12,.08,0,.018),(W+.5,.066,.06,0,.02)]
K.lathe('Siren weed mantle',MAN,q(48,12),M_weed,drape,False,False,(4,1),lown=12)
n=q(96,24);n+=n%2;P=[[],[]]
for i in range(n):
    a=pi+2*pi*i/n;sx=1 if K.LOW else drape(a,0,0);P[1].append((math.sin(a)*.215*sx,.012-math.cos(a)*.15*sx,W+.202));dz=(.05+.06*abs(math.sin(i*2.3))) if i%2 else .012;P[0].append((math.sin(a)*.218*sx,.012-math.cos(a)*.153*sx,W+.202-dz))
K.grid('Siren weed fringe',P,M_weed,True,(8,.3))
# ---------- arms ----------
SX,SZ=.18,W+.47;AP=math.radians(globals().get('APOSE',24))      # arms hang straight down when she is packed for the game
for s in(-1,1):
    n_='LR'[s<0];bf=K.names();el=(s*SX,.0,SZ-.31);wr=(s*SX,-.02,SZ-.64)
    K.ball('Siren shoulder '+n_,(s*(SX-.005),0,SZ-.01),.05,M_skin,10,6)
    K.tube('Siren upper arm '+n_,[(s*SX,0,SZ),(s*SX,0,SZ-.15),el],[.046,.044,.038],12,M_skin,True,(1,2))
    K.tube('Siren forearm '+n_,[(el[0],el[1],el[2]+.015),(s*SX,-.01,SZ-.47),wr],[.037,.036,.027],12,M_skin,True,(1,2))
    P=[];nn=q(6,3)      # the fin down the outside of the forearm
    for j in range(2):P.append([(s*(SX+.03+(0 if j==0 else .085*math.sin(pi*i/(nn-1))**.6)),.012,SZ-.33-.27*i/(nn-1)) for i in range(nn)])
    K.grid('Siren arm fin '+n_,P,M_fin,False,(2,1))
    hx,hy,hz=wr[0],wr[1],wr[2]
    if K.LOW:K.tube('Siren hand '+n_,[(hx,hy,hz),(hx,hy-.004,hz-.05),(hx,hy-.01,hz-.13),(hx,hy-.016,hz-.2)],[(.022,.014),(.04,.014),(.042,.01),(.014,.006)],8,M_skin,True,keep=[0,1,2,3])
    else:
        K.tube('Siren palm '+n_,[(hx,hy,hz),(hx,hy-.002,hz-.035),(hx,hy-.005,hz-.075)],[(.022,.014),(.036,.014),(.04,.012)],12,M_skin,True)
        for f in range(4):
            fy=hy-.006+(-.03+.02*f);ln=(.095,.115,.105,.08)[f];tip=(hx-s*.004,fy-.006,hz-.07-ln)
            L.tube('Siren finger %s%d'%(n_,f),[(hx+s*.002,fy,hz-.068),(hx+s*.004,fy,hz-.07-ln*.45),(hx+s*.002,fy-.003,hz-.07-ln*.78),tip],[.0085,.008,.0066,.004],q(8,4),C,M_skin,True)
            L.tube('Siren claw %s%d'%(n_,f),[tip,(tip[0]-s*.004,tip[1]-.008,tip[2]-.022)],[.0042,.0008],q(6,3),C,M_claw,True)
        L.tube('Siren thumb '+n_,[(hx-s*.004,hy-.026,hz-.02),(hx-s*.014,hy-.046,hz-.055),(hx-s*.016,hy-.056,hz-.085)],[.0105,.009,.005],q(8,4),C,M_skin,True)
        P=[[(hx,hy-.006+(-.03+.02*f),hz-.072) for f in range(4)],[(hx+s*.003,hy-.007+(-.03+.02*f),hz-.07-(.095,.115,.105,.08)[f]*.6) for f in range(4)]]
        K.grid('Siren web '+n_,P,M_fin,False)
    K.move(bf,Matrix.Translation((s*SX,0,SZ))@Matrix.Rotation(-s*AP,4,'Y')@Matrix.Translation((-s*SX,0,-SZ)))
# ---------- tail: five joints, then the fluke ----------
TL=[(0,.01,W+.02),(0,.12,W-.3),(0,.42,W-.62),(0,.86,W-.7),(0,1.25,W-.42),(0,1.5,W+.02)];TR=[.165,.15,.12,.085,.05,.03]
def cr(p0,p1,p2,p3,t):return tuple(.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t**3) for k in range(3))
for i in range(5):
    p0,p1,p2,p3=TL[max(i-1,0)],TL[i],TL[i+1],TL[min(i+2,5)];ns=q(5,3);pts=[cr(p0,p1,p2,p3,t/(ns-1)) for t in range(ns)];rr=[TR[i]+(TR[i+1]-TR[i])*t/(ns-1) for t in range(ns)]
    nn=q(20,8);R=[]      # rings with one fixed frame all the way down, so the tail can curl under and back up without twisting
    for t in range(ns):
        d=(Vector(pts[min(t+1,ns-1)])-Vector(pts[max(t-1,0)])).normalized();xa=Vector((1,0,0));ya=d.cross(xa).normalized()
        R.append([tuple(Vector(pts[t])+xa*math.sin(2*pi*k/nn+pi)*rr[t]+ya*math.cos(2*pi*k/nn+pi)*rr[t]*.8) for k in range(nn)])
    L.grid('Siren tail %d'%(i+1),R,C,M_tail,True,True,True,True,(2,1))
    if not K.LOW and i in(1,2,3):      # the ridge fin down her back
        Pp=[[],[]]
        for t in range(ns):
            p=pts[t];d=Vector(pts[min(t+1,ns-1)])-Vector(pts[max(t-1,0)]);up=Vector((1,0,0)).cross(d).normalized();
            if up.y<0 and i<2:up=-up
            h=.07*math.sin(pi*(i-1+t/(ns-1))/3)**.7+.01;Pp[0].append(tuple(Vector(p)+up*rr[t]*.75));Pp[1].append(tuple(Vector(p)+up*(rr[t]*.75+h)))
        K.grid('Siren ridge fin %d'%i,Pp,M_fin,False,(2,1))
tip=Vector(TL[5]);dr=(Vector(TL[5])-Vector(TL[4])).normalized()
for s in(-1,1):
    side=Vector((s,0,0));nn=q(9,4);P=[[],[]]
    for i in range(nn):
        a=-.15+1.05*i/(nn-1);d_=(dr*math.cos(a)+side*math.sin(a));ln=.46*(.55+.45*math.sin(pi*(i+.5)/nn))*(1+.12*math.sin(i*2.1));P[0].append(tuple(tip-dr*.03+d_*.02));P[1].append(tuple(tip+d_*ln+Vector((0,0,.05*math.sin(a)))))
    K.grid('Siren fluke '+'LR'[s<0],P,M_fin,False,(3,1))
result=K.finish();HEADC=HC

EXPLODE=[('hair',(0,0,.3)),('head',(0,0,.3)),('eye',(0,0,.3)),('pupil',(0,0,.3)),('ear fin',(0,0,.3)),('weed',(-.9,0,0)),('neck',(0,0,.12)),
 ('fluke',(0,0,-.75)),('ridge fin 1',(0,0,-.2)),('ridge fin 2',(0,0,-.3)),('ridge fin 3',(0,0,-.4)),('tail 1',(0,0,-.1)),('tail 2',(0,0,-.2)),('tail 3',(0,0,-.3)),('tail 4',(0,0,-.4)),('tail 5',(0,0,-.5)),
 (' L',(.3,0,0)),(' R',(-.3,0,0))]
