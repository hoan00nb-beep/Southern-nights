# Set B: ten DETAILED caricature heads (kinds of men), built from the numbers in heads_spec.json ids 11-20 (blueprint: refs/blue/heads_B_blueprint.md).
# Noah, 30 Dec 06:24: "make another 10 heads ... detailed models of like a fat man, a skinny man, a man who's like got no nourishment ... more caricature style"
# 06:25: "we can render them down later" - 06:31: "Every face needs to start off as a super detailed Blender model, and then toned down for PS1."
# 06:15: "everything on the model needs to be like a separate asset." -> skull, jaw, mouth, teeth, nose, nose wings, nostrils, ears, neck, hair, brows ... are each their own object.
# Run with globals: WHICH=[ids], SHOTS=0/1, REFS=0/1, DIMS=0/1, HIDE=0/1, GM/GN grid rows/columns, TEX=(w,h)
import bpy,math,json,bmesh
import numpy as np
from mathutils import Vector,Matrix
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
MD=r"C:\Users\YOU\Documents\SouthernNights\models";OUT=MD+r"\out"
SPEC=json.loads(open(MD+r"\heads_spec.json").read())
HC=.26;cm=.01;TE=1.75;SH=.8;C0=Vector((0,0,HC))
DEF={'soc':1,'brow':1,'muz':1,'chin':.5,'lipu':.6,'lipl':.6,'fold':.5}
def prof(pairs):
    pairs=sorted(pairs);xs=[p[0] for p in pairs];ys=[p[1] for p in pairs]
    return lambda v:sum(float(np.interp(max(-1.,min(1.,v+d)),xs,ys)) for d in(-.08,-.04,0,.04,.08))/5
def hairmask(h,ny,th):
    md=h.get('mode','none')
    if md=='none':mk=0*ny*th
    else:
        c=np.cos(th);t=np.clip((c-.05)/.55,0,1);t=t*t*(3-2*t);nf=h.get('front',.62);nb=h.get('back',-.1);hl=nb+(nf-nb)*t
        if md=='peak':hl=hl-.16*np.exp(-(th/.22)**2)+.1*np.exp(-((np.abs(th)-.75)/.3)**2)
        mk=np.clip((ny-hl)/.04,0,1)
        if md=='fringe':
            fw=np.clip((c+.25)/.6,0,1);mk=np.clip((ny-(nb+.12*fw))/.04,0,1)*np.clip((h.get('top',.55)-.24*fw-ny)/.05,0,1)*np.clip((.35-c)/.15,0,1)
    ch=h.get('chops',0)
    if ch:mk=np.maximum(mk,np.clip(1-np.abs(np.abs(th)-1.22)/.3,0,1)*np.clip((.25-ny)/.06,0,1)*np.clip((ny+.44)/.06,0,1)*min(1.,ch))
    return mk
def build(sp):
    tag='Head%02d'%sp['id'];K=KM.Kit(tag,'hi');L=K.L;C=K.C;G=L.gs
    HT=sp['h']*cm;top=sp['top']*HT;bot=HT-top;W=prof(sp['w']);F=prof(sp['f']);B=prof(sp['b']);E=prof(sp['e']);Rl=sp.get('relief',{});R=lambda k:Rl.get(k,DEF.get(k,0))
    mw=sp.get('mouth',.55);MC=sp.get('mc',0);lw=max(.6,mw/.5);Pn=sp.get('paint',{})
    m=globals().get('GM',110);n=globals().get('GN',150);THS=[pi*(.55*u+.45*u**3) for u in [2*i/n-1 for i in range(n)]];NYS=[math.cos(pi*j/m) for j in range(m+1)]
    JR=min(range(m+1),key=lambda j:abs(NYS[j]+.47));NYJ=NYS[JR];cols=[i for i,t in enumerate(THS) if abs(t)<=TE];i0,i1=cols[0],cols[-1]
    rowc={}
    def rowv(ny):
        k=round(ny,6)
        if k not in rowc:
            p=sp['pt'] if ny>0 else sp['pb'];rowc[k]=(W(ny),F(ny),B(ny),E(ny),max(0.,1-abs(ny)**p)**(1/p))
        return rowc[k]
    def raw(th,ny):
        """head space: x right, y up, z out of the face"""
        s=math.sin(th);c=math.cos(th);w_,f_,b_,e,k=rowv(ny);sq=math.sqrt(max(0.,1-ny*ny));nx=s*sq;nz=c*sq;X=abs(nx);f=max(0.,nz)
        x=math.copysign(abs(s)**(2/e),s)*w_*.5*cm*k;z=math.copysign(abs(c)**(2/e),c)*(f_ if c>=0 else b_)*cm*k;y=ny*(top if ny>0 else bot)
        r=(-R('soc')*.03*G(X,ny,.36,.168,.13,.05)+R('hood')*.008*G(X,ny,.36,.24,.16,.04)+R('bags')*.006*G(X,ny,.37,.08,.14,.04)
           +(.012+.008*R('brow'))*G(X,ny,.34,.34,.26,.06)-R('frown')*.004*G(nx,ny,0,.31,.045,.08)-R('temple')*.012*G(X,ny,.8,.32,.16,.22)
           +R('chk')*.012*G(X,ny,.62,-.02,.16,.11)+R('pad')*.016*G(X,ny,.5,-.24,.22,.2)-R('gaunt')*.016*G(X,ny,.6,-.33,.16,.17)
           +R('muz')*.007*G(nx,ny,0,-.47,.3,.1)+R('lipu')*.006*G(nx,ny,0,-.42,.2*lw,.035)+R('lipl')*.008*G(nx,ny,0,-.53,.17*lw,.04)
           -.004*G(nx,ny,0,-.47,.24*lw,.02)-.0025*G(nx,ny,0,-.33,.035,.06)
           +(.008+.012*R('chin'))*G(nx,ny,0,-.84,.22,.13)-R('cleft')*.006*G(nx,ny,0,-.86,.03,.09)+R('jowl')*.014*G(X,ny,.45,-.67,.2,.16))
        ax,ay,bx,by=.15,-.14,.34,-.58;t=max(0.,min(1.,((X-ax)*(bx-ax)+(ny-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)));dd=math.hypot(X-(ax+t*(bx-ax)),ny-(ay+t*(by-ay)))
        r-=R('fold')*.006*math.exp(-(dd/.045)**2)
        z+=f*HT*r;x*=1+R('jowl')*.05*G(abs(s),ny,1,-.62,.6,.2)
        y+=MC*cm*min(1.,abs(th)/max(.25,mw))**2*math.exp(-((ny+.47)/.2)**2)*math.sqrt(f)
        return x,y,z
    wd=lambda th,ny:(lambda v:Vector((v[0],-v[2],HC+v[1])))(raw(th,ny))
    P=[[wd(THS[i],NYS[j]) for i in range(n)] for j in range(m+1)]
    skin=np.array(L.hexrgb(sp['skin']),np.float32);Hp=sp.get('hair',{'mode':'none'})
    def paint(d):
        nx,ny,nz,X,th,n1,n2=d['nx'],d['ny'],d['nz'],d['X'],d['th'],d['n1'],d['n2'];fr=(nz>0).astype(np.float32)
        g=lambda x0,y0,sx,sy,XX=None:np.exp(-(((X if XX is None else XX)-x0)/sx)**2-((ny-y0)/sy)**2)*fr
        fine=np.random.default_rng(100+sp['id']).random(nx.shape).astype(np.float32)
        img=skin[None,None,:]*(.9+.2*n1)[...,None]*(.975+.05*fine)[...,None]
        def dk(mk,a,t):
            nonlocal img;mk=np.clip(mk*a,0,1)[...,None];img=img*(1-mk)+np.array(t,np.float32)*mk
        dk(g(.5,-.14,.26,.2),.2*Pn.get('ruddy',.4),(.72,.25,.2));dk(g(0,-.1,.13,.16,nx),.22*Pn.get('nosered',.3),(.75,.2,.18))
        dk(np.clip((ny-.25)*1.5,0,1)*fr,.1,(.85,.72,.5))
        dk(g(.36,.19,.2,.085),.5+.12*R('soc'),(.1,.06,.05));dk(np.exp(-((ny-(.168-Pn.get('eyecurve',.02)*((X-.36)/.12)**2))/.011)**2)*np.clip(1-((X-.36)/.135)**4,0,1)*fr,1.25,(.02,.015,.015))      # the eye: a shut dark slit in a shadowed socket
        dk(g(.36,.225,.15,.012),.35,(.2,.1,.08));dk(g(.37,.09,.14,.014),.3*R('bags'),(.25,.12,.12));dk(g(.36,.11,.16,.05),.3*Pn.get('circles',0),(.3,.15,.25))
        dk(g(.32,.275,.3,.028),.35+.08*R('brow'),(.1,.06,.05))
        wr=Pn.get('wr',0)
        if wr:
            for ly in(.47,.56,.65):dk(np.exp(-((ny-ly-.012*np.sin(nx*9+ly*30))/.007)**2)*(X<.55)*fr,.32*wr,(.25,.14,.1))
            for a_ in(-.6,0,.6):dk(np.exp(-((ny-(.17+a_*(X-.56)))/.006)**2)*((X>.56)&(X<.72))*fr,.3*wr,(.25,.14,.1))
        if R('frown'):dk(np.exp(-((X-.035)/.01)**2-((ny-.31)/.06)**2)*fr,.3*R('frown'),(.25,.14,.1))
        ax,ay,bx,by=.15,-.14,.34,-.58;t=np.clip(((X-ax)*(bx-ax)+(ny-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2),0,1);dd=np.hypot(X-(ax+t*(bx-ax)),ny-(ay+t*(by-ay)))
        dk(np.exp(-(dd/.014)**2)*fr,.26*R('fold'),(.3,.16,.12));dk(g(0,-.215,.1,.025,nx),.3,(.2,.1,.08))
        lc=np.array(L.hexrgb(Pn.get('lip','#8a4a40')),np.float32);mwx=mw*.82;hu=.02+.05*max(0.,R('lipu'));hl_=.02+.06*max(0.,R('lipl'))
        dk(np.exp(-(nx/(mwx*.62))**4)*np.clip((ny-NYJ)/.01,0,1)*np.clip((NYJ+hu-ny)/.02,0,1)*fr,.55,lc)
        dk(np.exp(-(nx/(mwx*.55))**4)*np.clip((NYJ-ny)/.01,0,1)*np.clip((ny-(NYJ-hl_))/.02,0,1)*fr,.6,lc)
        if Pn.get('grin'):
            reg=(np.abs(th)<mw*.92)*np.clip((ny-(NYJ-.055))/.01,0,1)*np.clip((NYJ+.05-ny)/.01,0,1)*fr;gap=(np.cos(th*2*pi/.105)>.9).astype(np.float32)
            dk(reg*(1-gap),.95,(.76,.7,.52));dk(reg*gap,.95,(.08,.04,.03))
        dk(np.exp(-((ny-NYJ)/.008)**2)*(np.abs(th)<mw)*fr,.95,(.06,.02,.02))
        if Pn.get('stub'):dk(np.clip((-.24-ny)*4,0,1)*np.clip(1.75-np.abs(th),0,1)*(fine>.45)*(.5+n2),.34*Pn['stub'],(.16,.16,.2))
        if Pn.get('spots'):dk((n2>.68)*(n1>.5)*fr*np.clip((ny+.2)*2,0,1),.4*Pn['spots'],(.45,.3,.2))
        if Pn.get('veins'):dk(np.exp(-((n2-.5)/.012)**2)*(g(0,-.1,.2,.2,nx)+g(.5,-.14,.2,.16)),.5*Pn['veins'],(.6,.1,.15))
        if Pn.get('scar'):
            ax,ay,bx,by=.2,.52,.52,-.12;t=np.clip(((nx-ax)*(bx-ax)+(ny-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2),0,1);dd=np.hypot(nx-(ax+t*(bx-ax)),ny-(ay+t*(by-ay)));dk(np.exp(-(dd/.009)**2)*fr,.75,(.86,.66,.62))
        hm=hairmask(Hp,ny,th)
        if Hp.get('mode','none')!='none' or Hp.get('chops'):
            hc=np.array(L.hexrgb(Hp['col']),np.float32);dk(hm,.8,tuple(hc*.6))
        return img
    # ---- skull: its own fine grid, painted face ----
    sk=L.grid(tag+' skull',[[tuple(p) for p in r] for r in P[::-1]],C,None,True,False,False);uv=sk.data.uv_layers[0]
    UV=lambda j,i:(.5+THS[i]/(2*pi),1-math.acos(max(-1.,min(1.,NYS[j])))/pi)
    for p_ in sk.data.polygons:
        us=[]
        for li in p_.loop_indices:
            vi=sk.data.loops[li].vertex_index;u_=UV(m-vi//n,vi%n);uv.data[li].uv=u_;us.append(u_[0])
        if max(us)-min(us)>.5:
            for li in p_.loop_indices:
                if uv.data[li].uv[0]<.5:uv.data[li].uv[0]+=1
    TW,TH=globals().get('TEX',(2048,1024));v_,u_=np.mgrid[0:TH,0:TW];th_=((u_+.5)/TW-.5)*2*pi;ph=(v_+.5)/TH*pi
    d=dict(nx=np.sin(th_)*np.sin(ph),ny=np.cos(ph),nz=np.cos(th_)*np.sin(ph),th=th_,n1=L.noise2(TH,TW,11),n2=L.noise2(TH,TW,12,((24,1.),(48,.6),(96,.3))));d['X']=np.abs(d['nx'])
    Mface=K.mt('face',img=K.tex('face',np.clip(paint(d),0,1)),rough=.78);sk.data.materials.append(Mface)
    bm=bmesh.new();bm.from_mesh(sk.data);kill=[f for f in bm.faces if all((m-v.index//n)>=JR and i0<=v.index%n<=i1 for v in f.verts)];bmesh.ops.delete(bm,geom=kill,context='FACES');bm.to_mesh(sk.data);bm.free()
    T=sp.get('teeth',{});Mteeth=K.flat('teeth',T.get('col','#d4c9a4'),rough=.5);Mmouth=K.flat('mouth','#1c0a0a',rough=.95);Mskin=K.flat('skin',sp['skin']);sd=tuple(float(v)*.8 for v in skin)
    Mshade=L.mat(tag+' skin shade',rgb=L.srgb2lin(sd),rough=.85);Mdark=K.flat('nostril','#1a0c0a',rough=.95)
    kids=[]
    # ---- jaw: the lower face, hung at the ears ----
    rows=[[P[j][i] for i in range(i0,i1+1)] for j in range(m,JR-1,-1)];rows.append([Vector((p.x*.9,p.y*.9,p.z-.004)) for p in rows[-1]]);nj=i1-i0+1
    jw=L.grid(tag+' jaw',[[tuple(p) for p in r] for r in rows],C,Mface,False,False,False,True);uv=jw.data.uv_layers[0]
    for p_ in jw.data.polygons:
        for li,v in zip(p_.loop_indices,p_.vertices):uv.data[li].uv=UV(max(JR,m-v//nj),i0+v%nj)
    # ---- the inside of the mouth ----
    cup=[[(lambda p,fc,dz:(p.x*fc,p.y*fc,p.z-dz))(P[j][i],1. if j==JR else(.99 if i in(i0,i1) else SH),0 if j==JR else .0015) for i in range(i0,i1+1)] for j in range(m,JR-1,-1)]
    L.grid(tag+' mouth',cup,C,Mmouth,False,False,False,True)
    # ---- teeth: every tooth a little block; the lower row rides the jaw ----
    def teeth(name,upper):
        V=[];Fc=[];nt=T.get('n',6);span=T.get('span',mw+.14);miss=set(T.get('miss_u' if upper else 'miss_l',[]));hh=T.get('h',.8)*cm
        for k in range(2*nt):
            if k in miss:continue
            t0=-span+2*span*k/(2*nt)+.006;t1=-span+2*span*(k+1)/(2*nt)-.006;hk=hh*(1+.22*math.sin(k*7.3+sp['id']*1.7));ro,ri=.955,.885;zt=.002 if upper else .0065;zb=-hk if upper else -hk*.6
            if upper and T.get('buck') and k in(nt-1,nt):hk*=1.9;zb=-hk;ro,ri=1.04,.96
            if (not upper) and T.get('tusk') and k in(nt-3,nt+2):zt=.009;ro,ri=1.035,.95
            b0=len(V)
            for dz in(zt,zb):
                for (t,rf) in((t0,ro),(t1,ro),(t1,ri),(t0,ri)):
                    p=wd(t,NYJ);V.append((p.x*rf,p.y*rf,p.z+dz))
            Fc+=[(b0,b0+1,b0+2,b0+3),(b0+4,b0+7,b0+6,b0+5),(b0,b0+4,b0+5,b0+1),(b0+1,b0+5,b0+6,b0+2),(b0+2,b0+6,b0+7,b0+3),(b0+3,b0+7,b0+4,b0)]
        return L.obj(name,V,Fc,C,Mteeth,None,False) if V else None
    teeth(tag+' teeth upper',True);lo=teeth(tag+' teeth lower',False)
    if lo:kids.append(lo)
    # ---- nose: ridge and tip, two wings, two nostrils ----
    N=sp['nose'];ln=N['len']*cm;wn=N['wid']*cm;a=wd(0,N['y0']);b=wd(0,N['y1']);out=Vector((0,-1,0));bl=1+.3*N.get('bulb',0);hn=min(1.,max(0.,N.get('hook',0)/1.6))
    hk=Vector((N.get('bend',0)*cm,0,-N.get('hook',0)*cm));nr_=np.array(L.hexrgb(sp['skin']))*(1-.25*min(1.,N.get('red',0)))+np.array((.72,.22,.2))*.25*min(1.,N.get('red',0))
    Mnose=L.mat(tag+' nose skin',rgb=L.srgb2lin(tuple(float(v) for v in nr_)),rough=.7)
    bu=N.get('bulb',0);NT=14;NP=11;rowsN=[];tipp=None
    for q in range(NT+1):
        t=q/NT;S_=wd(0,N['y0']+(N['y1']-N['y0'])*t)
        h=ln*(t/.82)**(1.15-.5*hn) if t<.82 else ln*(1-.86*((t-.82)/.18)**.8)      # the ridge climbs to the tip, then tucks under
        h*=1+.18*bu*math.exp(-((t-.8)/.14)**2);wv=wn*.5*(.3+.7*min(1.,t/.8)**1.3)*(1+.25*bu*math.exp(-((t-.8)/.16)**2))*(1 if t<.9 else 1-.35*(t-.9)/.1)
        dz=hk.z*math.exp(-((t-.84)/.2)**2);dx=hk.x*math.exp(-((t-.75)/.25)**2);row=[]
        for k in range(NP):
            ph=(k/(NP-1)-.5)*pi;cp=max(0.,math.cos(ph));row.append((S_.x+dx*cp+wv*math.sin(ph),S_.y-(h*cp**(.85 if bu>.5 else 1.15)-.006),S_.z+dz*cp))
        rowsN.append(row)
        if abs(t-.82)<.04:tipp=Vector((S_.x+dx,S_.y-h,S_.z+dz))
    L.grid(tag+' nose',rowsN,C,Mnose,False,False,False,True)
    if bu>.5:
        rt=wn*.3*min(1.3,bu);K.ball(tag+' nose tip',tuple(tipp+Vector((0,rt*.62,0))),rt,Mnose,12,8,(1,1,.92))
    for s_,nm in((1,'L'),(-1,'R')):
        wc=wd(0,N['y0']+(N['y1']-N['y0'])*.9)+Vector((s_*wn*.4+hk.x*.4,-ln*.3,hk.z*.5));K.ball(tag+' nose wing '+nm,tuple(wc),wn*.24,Mnose,10,7,(1,1.25,.85))
        K.ball(tag+' nostril '+nm,tuple(wc+Vector((-s_*wn*.1,-ln*.04,-wn*.16))),wn*.1,Mdark,8,5,(1,1.3,.6))
    # ---- ears ----
    Er=sp['ear'];r=Er['r']*cm;fl=Er.get('flare',.3)
    for s_,nm in((1,'L'),(-1,'R')):
        c=wd(s_*(pi/2+.1),Er['ny']);rot=Matrix.Rotation(-s_*fl,4,'Z');loc=c+Vector((s_*(r*Er['sq'][0]*.3+r*Er['sq'][1]*.45*math.sin(fl)),.006,0))
        def put(o,local):
            o.location=loc+rot@Vector(local);o.rotation_euler=(0,0,-s_*fl)
        put(K.ball(tag+' ear '+nm,(0,0,0),r,Mskin,14,10,tuple(Er['sq'])),(0,0,0))
        put(K.ball(tag+' ear hollow '+nm,(0,0,0),r*.6,Mshade,10,7,(Er['sq'][0]*.9,Er['sq'][1]*.75,Er['sq'][2]*.95)),(s_*r*Er['sq'][0]*.5,-r*Er['sq'][1]*.12,r*.06))
        if Er.get('lobe'):put(K.ball(tag+' ear lobe '+nm,(0,0,0),r*.34,Mskin,8,6,(Er['sq'][0]*1.6,.8,1)),(0,-r*Er['sq'][1]*.1,-r*Er['sq'][2]*.92))
    # ---- neck, and what hangs on it ----
    Nk=sp['neck'];nr=Nk['r']*cm;bk=wd(pi,-.5);fz=wd(0,-.8);cy=(bk.y*.62+fz.y*.38);zb=HC-bot;nl=Nk.get('len',7)*cm
    K.tube(tag+' neck',[(0,cy,zb+bot*.45),(0,cy,zb-.01),(0,cy,zb-nl*.6),(0,cy,zb-nl)],[nr*.94,nr,nr*1.02,nr*1.1],16,Mskin,True)
    for k in range(Nk.get('rolls',0)):K.ball(tag+' neck roll %d'%(k+1),(0,cy,zb-.03-k*.042),nr*1.05,Mskin,20,10,(1,1,.5))
    if Nk.get('apple'):K.ball(tag+' adams apple',(0,cy-nr*.9,zb-nl*.45),Nk['apple']*.9*cm,Mskin,10,7,(1,1,1.4))
    Wt=sp.get('wattle')
    if Wt:
        c=wd(0,-.93);r_=Wt['r']*cm;kids.append(K.ball(tag+' double chin',(0,c.y*.52,c.z-r_*.1),r_,Mskin,18,10,(1.2,.82,.55)))
    # ---- hair: a shell lifted off the scalp wherever the hair picture says so ----
    def strands(img,u,v,nn):
        s_=.5+.5*np.sin(v*2*pi*18+2.5*np.sin(u*2*pi*1.5)+6*nn);return img*(.6+.7*s_)[...,None]
    if Hp.get('mode','none')!='none' or Hp.get('chops'):
        Mhair=K.paint('hair',Hp['col'],seed=sp['id'],weave=.3,blotch=.45);tk0=Hp.get('thick',.6)*cm;amp=Hp.get('amp',.2)
        mk=[[float(hairmask(Hp,NYS[j],THS[i])) for i in range(n)] for j in range(m+1)];idx={};V=[];U=[];Fq=[]
        def vid(j,i):
            if (j,i) not in idx:
                p=P[j][i];a_=mk[j][i];a_=a_*a_*(3-2*a_);tk=tk0*a_*(1+amp*math.sin(THS[i]*9+NYS[j]*13)*math.sin(NYS[j]*21+THS[i]*5))+.0008
                idx[(j,i)]=len(V);V.append(tuple(p+(p-C0).normalized()*tk));U.append(((.5+THS[i]/(2*pi))*10,NYS[j]*2))
            return idx[(j,i)]
        for j in range(m):
            for i in range(n):
                i2=(i+1)%n
                if j+1>JR and i0<=i and i2<=i1 and i2>i:continue
                if min(mk[j][i],mk[j][i2],mk[j+1][i],mk[j+1][i2])>.04:Fq.append((vid(j,i),vid(j,i2),vid(j+1,i2),vid(j+1,i)))
        if Fq:L.obj(tag+' hair',V,Fq,C,Mhair,U,True)
        for k in range(Hp.get('strands',0)):
            ns=Hp['strands'];zk=(k-(ns-1)/2)*.17;pts=[]
            for q in range(13):
                a_=(q/12-.5)*2.35;u3=Vector((math.sin(a_),math.cos(a_),zk)).normalized();p=wd(math.atan2(u3.x,u3.z),u3.y);pts.append(tuple(p+(p-C0).normalized()*.0014))
            K.ftube(tag+' hair strand %d'%(k+1),pts,[(.0034,.0011)]*13,6,Mhair,True,xa=(0,1,0))
    else:Mhair=None
    Bp=sp.get('brow')
    if Bp:
        Mbrow=K.flat('brow',Bp.get('col',Hp.get('col','#2a2420')),rough=.9)
        for s_,nm in((1,'L'),(-1,'R')):
            pts=[];rad=[]
            for k in range(7):
                t=k/6;th=s_*(Bp.get('t0',.13)+t*(Bp.get('t1',.68)-Bp.get('t0',.13)));ny=Bp['yi']+(Bp['yo']-Bp['yi'])*t+Bp.get('arch',.02)*math.sin(pi*t)+(Bp.get('raise',0) if s_>0 else 0)
                p=wd(th,ny);pts.append(tuple(p+(p-C0).normalized()*(.002+Bp.get('bush',0)*.003)));rad.append((Bp.get('thick',.45)*cm*(.45+.55*math.sin(pi*(.12+.8*t))),.002+Bp.get('bush',0)*.004))
            K.ftube(tag+' brow '+nm,pts,rad,8,Mbrow,True,xa=(0,0,1))
    Tp=sp.get('tache')
    if Tp:
        Mt=K.flat('moustache',Tp.get('col',Hp.get('col','#2a2420')),rough=.9)
        for s_,nm in((1,'L'),(-1,'R')):
            ys=Tp['ys'];pts=[];rad=[]
            for k in range(len(ys)):
                t=k/(len(ys)-1);p=wd(s_*(.035+t*(Tp.get('t1',.7)-.035)),ys[k]);bul=Tp.get('thick',.4)*cm*(1-.75*t);pts.append(tuple(p+(p-C0).normalized()*(.002+bul*.45)));rad.append((bul,bul*.7))
            K.ftube(tag+' moustache '+nm,pts,rad,8,Mt,True,xa=(0,0,1))
    Bd=sp.get('beard')
    if Bd:
        c=wd(0,-.86);bl_=Bd['len']*cm;Mb=K.flat('beard',Bd.get('col','#d9d6cc'),rough=.9)
        kids.append(K.ftube(tag+' beard',[tuple(c+Vector((0,.006,.012))),tuple(c+Vector((0,-.006,-.018))),tuple(c+Vector((0,-.004,-bl_*.6))),tuple(c+Vector((0,.006,-bl_)))],[(.017,.012),(.021,.014),(.013,.01),(.002,.002)],10,Mb,True,xa=(1,0,0)))
    # ---- hang the jaw and what rides it ----
    hg=wd(pi/2,-.08);hinge=Vector((0,hg.y,hg.z));jw.data.transform(Matrix.Translation(-hinge));jw.location=hinge;bpy.context.view_layer.update()
    for o in kids:
        o.parent=jw;o.matrix_parent_inverse=Matrix.Translation(-hinge)      # said outright: the jaw only has its hinge offset at this point
    jw.rotation_euler.x=sp.get('gape',0)
    st=K.finish(66);wid=lambda ny:round(2*raw(pi/2,ny)[0]*100,1)
    meas={'height_cm':round(HT*100,1),'width_crown':wid(.75),'width_brow':wid(.3),'width_cheek':wid(-.1),'width_jaw':wid(-.6),'width_chin':wid(-.9),
          'depth_cm':round((max(raw(0,v/10)[2] for v in range(-9,10))+max(-raw(pi,v/10)[2] for v in range(-9,10)))*100,1),'hinge':[round(v,4) for v in hinge],'stats':st}
    return tag,C,jw,meas
def strip(paths,out,cell):
    ims=[]
    for p in paths:
        im=bpy.data.images.load(p);w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4);bpy.data.images.remove(im)
        k=max(1,w//cell);ims.append(a[::k,::k][:cell,:cell])
    a=np.concatenate(ims,1);h,w=a.shape[:2];o=bpy.data.images.new('sn strip',w,h,alpha=False);o.pixels.foreach_set(a.reshape(-1));o.filepath_raw=out;o.file_format='JPEG';o.save();bpy.data.images.remove(o)
RM=bpy.data.texts['snrun'].as_module()
res={}
for sp in SPEC['heads']:
    if sp['id'] not in globals().get('WHICH',[]):continue
    tag,C,jw,meas=build(sp);L=bpy.data.texts['snlib'].as_module();zc=HC-.04;o=.44;P_=lambda nm:OUT+"\\%s_%s.png"%(tag.lower(),nm);g0=sp.get('gape',0);RS=globals().get('RES',600)
    if globals().get('SHOTS',1):
        L.render(P_('a'),C,(0,-8,zc),(0,0,zc),res=(RS,RS),ortho=o)
        L.render(P_('b'),C,(-8*math.sin(.65),-8*math.cos(.65),zc+1.4),(0,0,zc),res=(RS,RS),ortho=o)
        L.render(P_('c'),C,(-8,0,zc),(0,0,zc),res=(RS,RS),ortho=o)
        jw.rotation_euler.x=g0+.36;bpy.context.view_layer.update()
        L.render(P_('d'),C,(-8*math.sin(.4),-8*math.cos(.4),zc+.6),(0,0,zc),res=(RS,RS),ortho=o)
        jw.rotation_euler.x=g0;bpy.context.view_layer.update()
        strip([P_(k) for k in 'abcd'],OUT+"\\%s_pick.jpg"%tag.lower(),RS)
    if globals().get('REFS',0):
        t=tag.lower()+'_ref';RM.propshots(t,C,[('jaw',(0,-.03,-.1)),('teeth lower',(0,-.03,-.1)),('double chin',(0,-.03,-.16)),('beard',(0,-.06,-.14)),('teeth upper',(0,-.12,-.03)),('mouth',(0,.1,-.03)),('nos',(0,-.12,.02)),('hair',(0,.03,.1)),('brow',(0,-.07,.05)),('moustache',(0,-.1,-.02)),(' L',(.09,0,0)),(' R',(-.09,0,0)),('neck',(0,.02,-.2)),('adams',(0,-.03,-.2))])
        strip([OUT+"\\%s_hero.png"%t,OUT+"\\%s_apart.png"%t]+[OUT+"\\%s_turn%d.png"%(t,k) for k in range(8)],OUT+"\\%s_refs.jpg"%tag.lower(),250)
    meas['parts']=RM.dims(C) if globals().get('DIMS',0) else None;res[tag]=meas
    if globals().get('HIDE',1):C.hide_render=True;C.hide_viewport=True
json.dump(res,open(OUT+"\\heads_meas_%s.json"%'_'.join(str(i) for i in globals().get('WHICH',[])),'w'))
result={k:{kk:v[kk] for kk in v if kk not in('parts','hinge')} for k,v in res.items()}
