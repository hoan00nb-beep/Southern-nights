# Ten head shapes for Mercy, built from the numbers in heads_spec.json (the blueprint: refs/blue/heads_blueprint.md).
# Noah, 30 Dec: "I want to kind of move away from these oval heads ... make like 10 different head models that I can look at and pick from."
# and "everything on the model needs to be like a separate asset": skull, jaw, nose, ear L, ear R, neck are each their own object.
# Run with globals: WHICH=[ids], SHOTS=0/1 (pick-sheet views), REFS=0/1 (hero, apart, turnaround).
import bpy,math,json
import numpy as np
from mathutils import Vector,Matrix
KM=bpy.data.texts['snkit'].as_module();pi=math.pi
MD=r"C:\Users\YOU\Documents\SouthernNights\models";OUT=MD+r"\out"
SPEC=json.loads(open(MD+r"\heads_spec.json").read())
HC=.26;cm=.01;JR=17;TE=1.75;SH=.84
def prof(pairs):
    pairs=sorted(pairs);xs=[p[0] for p in pairs];ys=[p[1] for p in pairs]
    return lambda v:sum(float(np.interp(max(-1.,min(1.,v+d)),xs,ys)) for d in(-.08,-.04,0,.04,.08))/5
def hairmask(h,ny,th):
    md=h.get('mode','none')
    if md=='none':return None
    c=np.cos(th);t=np.clip((c-.05)/.55,0,1);t=t*t*(3-2*t);nf=h.get('front',.62);nb=h.get('back',-.1);hl=nb+(nf-nb)*t
    if md=='peak':hl=hl-.16*np.exp(-(th/.22)**2)+.1*np.exp(-((np.abs(th)-.75)/.3)**2)
    m=np.clip((ny-hl)/.03,0,1)
    if md=='fringe':m=np.clip((ny-nb)/.03,0,1)*np.clip((h.get('top',.55)-ny)/.04,0,1)*np.clip((.35-c)/.15,0,1)
    return m.astype(np.float32)
def build(sp):
    tag='Head%02d'%sp['id'];K=KM.Kit(tag,'mid',low={'face':(64,64)},mid={'face':(512,256)});L=K.L;C=K.C;gs=L.gs
    HT=sp['h']*cm;top=sp['top']*HT;bot=HT-top;W=prof(sp['w']);F=prof(sp['f']);B=prof(sp['b']);E=prof(sp['e']);R=sp['relief']
    m,n=26,40;THS=[pi*(.55*u+.45*u**3) for u in [2*i/n-1 for i in range(n)]];NYS=[math.cos(pi*j/m) for j in range(m+1)];NYJ=NYS[JR]
    cols=[i for i,t in enumerate(THS) if abs(t)<=TE];i0,i1=cols[0],cols[-1];TEE=min(abs(THS[i0]),abs(THS[i1]))
    def cap(ny):
        p=sp['pt'] if ny>0 else sp['pb'];return max(0.,1-abs(ny)**p)**(1/p)
    def raw(th,ny):
        """head space: x right, y up, z out of the face"""
        s=math.sin(th);c=math.cos(th);e=E(ny);k=cap(ny);sq=math.sqrt(max(0.,1-ny*ny));nx=s*sq;nz=c*sq;X=abs(nx);f=max(0.,nz)
        x=math.copysign(abs(s)**(2/e),s)*W(ny)*.5*cm*k;z=math.copysign(abs(c)**(2/e),c)*(F(ny) if c>=0 else B(ny))*cm*k;y=ny*(top if ny>0 else bot)
        z+=f*HT*(-R.get('soc',1)*.03*gs(X,ny,.36,.165,.15,.085)+(.012+.008*R.get('brow',1))*gs(X,ny,.34,.34,.26,.065)
            +R.get('chk',0)*.012*gs(X,ny,.62,-.02,.16,.12)-R.get('gaunt',0)*.016*gs(X,ny,.6,-.33,.16,.16)
            +R.get('muz',1)*.007*gs(nx,ny,0,-.47,.3,.09)+(.008+.012*R.get('chin',.5))*gs(nx,ny,0,-.84,.24,.13)
            +R.get('jowl',0)*.014*gs(X,ny,.45,-.67,.2,.16))
        x*=1+R.get('jowl',0)*.05*gs(abs(s),ny,1,-.62,.6,.2)
        return x,y,z
    def skull(nx,ny,nz):
        th=math.atan2(nx,nz);x,y,z=raw(th,ny)
        if ny<NYJ-1e-6 and abs(th)<TEE-1e-6:x*=SH;z*=SH       # the inside of the mouth sits under the jaw piece
        return x,y,z
    wd=lambda th,ny:(lambda v:Vector((v[0],-v[2],HC+v[1])))(raw(th,ny))
    skin=np.array(L.hexrgb(sp['skin']),np.float32)
    def paint(d):
        nx,ny,nz,X,th,n1,n2=d['nx'],d['ny'],d['nz'],d['X'],d['th'],d['n1'],d['n2'];fr=(nz>0).astype(np.float32)
        g=lambda x0,y0,sx,sy,XX=None:np.exp(-(((X if XX is None else XX)-x0)/sx)**2-((ny-y0)/sy)**2)*fr
        img=skin[None,None,:]*(.86+.28*n1)[...,None]
        def dk(mk,a,t=(.16,.08,.07)):
            nonlocal img;mk=np.clip(mk*a,0,1)[...,None];img=img*(1-mk)+np.array(t,np.float32)*mk
        ss=.8+.25*R.get('soc',1)
        dk(g(.36,.185,.19*ss,.1*ss),1.25,(.03,.02,.02))            # eye pits: nobody's eyes show in Mercy
        dk(g(.3,.3,.4,.04),.45+.1*R.get('brow',1),(.06,.04,.04))
        dk(g(.6,-.33,.16,.16),.2*R.get('gaunt',0))
        dk(g(0,-.21,.1,.03,nx),.3)
        mw=sp.get('mouth',.55);dk(((ny>-.468)&(ny<-.43)&(np.abs(th)<mw)).astype(np.float32),.85,(.07,.03,.03))
        dk(g(0,-.52,mw*.45,.03,nx),.2,(.38,.14,.12))
        if sp.get('stub'):dk(np.clip((-.26-ny)*4,0,1)*np.clip(1.7-np.abs(th),0,1)*(.6+.8*n2),.3*sp['stub'],(.2,.2,.24))
        if sp.get('ruddy'):dk(g(.5,-.12,.22,.16),.22*sp['ruddy'],(.62,.2,.15))
        if sp.get('cavity'):dk(g(0,-.09,.06,.1,nx),.92,(.04,.02,.02))
        hm=hairmask(sp.get('hair',{}),ny,th)
        if hm is not None:
            hc=np.array(L.hexrgb(sp['hair']['col']),np.float32);mk=hm[...,None];img=img*(1-mk)+(hc[None,None,:]*(.7+.6*n2)[...,None])*mk
        return img
    sk=K.head(tag+' skull',HC,skull,paint);Mface=sk.data.materials[0];Mteeth=K.flat('teeth','#c9bc98');Mmouth=K.flat('mouth','#190b0b',rough=.95);Mskin=K.flat('skin',sp['skin'])
    sk.data.materials.append(Mteeth);sk.data.materials.append(Mmouth)
    def ji(vi):return m-vi//n,vi%n
    for p_ in sk.data.polygons:
        js=[ji(v) for v in p_.vertices]
        if all(j>=JR and i0<=i<=i1 for j,i in js):p_.material_index=1 if (max(j for j,_ in js)==JR+1 and all(abs(THS[i])<.8 for _,i in js)) else 2
    # ---- the jaw: a shell over the mouth, hung at the ears so it can drop open ----
    PR=1.025;rows=[[(lambda p:Vector((p.x*PR,p.y*PR,p.z)))(wd(THS[i],NYS[j])) for i in range(i0,i1+1)] for j in range(m,JR-1,-1)]      # a hair proud of the skull so the two never fight
    rim=[Vector((p.x*SH/PR,p.y*SH/PR,p.z-.003)) for p in rows[-1]];rows.append(rim);nj=i1-i0+1
    jw=L.grid(tag+' jaw',[[tuple(p) for p in r] for r in rows],C,Mface,False,False,False,True);jw.data.materials.append(Mteeth);jw.data.materials.append(Mmouth)
    uv=jw.data.uv_layers[0];nr=len(rows)
    for p_ in jw.data.polygons:
        rs=[v//nj for v in p_.vertices]
        for li,v in zip(p_.loop_indices,p_.vertices):
            r=v//nj;i=i0+v%nj;j=max(JR,m-r);uv.data[li].uv=(.5+THS[i]/(2*pi),1-math.acos(max(-1.,min(1.,NYS[j])))/pi)
        if max(rs)==nr-1:p_.material_index=1 if all(abs(THS[i0+v%nj])<.8 for v in p_.vertices) else 2
    hg=wd(pi/2,-.08);hinge=Vector((0,hg.y,hg.z));jw.data.transform(Matrix.Translation(-hinge));jw.location=hinge
    # ---- nose ----
    N=sp['nose'];ln=N['len']*cm;wn=N['wid']*cm;a=wd(0,N['y0']);b=wd(0,N['y1']);out=Vector((0,-1,0));bl=1+.3*N.get('bulb',0)
    hk=Vector((0,0,-N.get('hook',0)*cm));hn=min(1.,max(0.,N.get('hook',0)/1.6));inn=out*-.003
    thw=math.asin(min(.9,(wn*.5)/max(.01,W(N['y1'])*.5*cm*cap(N['y1']))))
    T=a+inn;Mr=a.lerp(b,.45)+out*ln*(.5+.3*hn);Pt=a.lerp(b,.86)+out*ln+hk;U=wd(0,N['y1']-.04)+inn
    Lw=wd(-thw,N['y1'])+inn;Rw=wd(thw,N['y1'])+inn;Lm=wd(-thw*.5,(N['y0']+N['y1'])/2)+inn;Rm=wd(thw*.5,(N['y0']+N['y1'])/2)+inn
    no=L.obj(tag+' nose',[tuple(v) for v in(T,Mr,Pt,U,Lw,Rw,Lm,Rm)],[(0,6,1),(6,4,2,1),(0,1,7),(1,2,5,7),(4,3,2),(3,5,2)],C,Mskin,None,False)
    import bmesh;bm=bmesh.new();bm.from_mesh(no.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(no.data);bm.free()
    if N.get('bulb',0)>.3:
        rb=wn*.3*min(1.4,N['bulb']);K.ball(tag+' nose bulb',tuple(Pt-out*rb*.55+Vector((0,0,rb*.2))),rb,Mskin,8,6,(1,1,.9))
    # ---- ears, neck ----
    Er=sp['ear'];r=Er['r']*cm
    for s_,nm in((1,'L'),(-1,'R')):
        c=wd(s_*pi/2,Er['ny']);K.ball(tag+' ear '+nm,(c.x+s_*r*Er['sq'][0]*.45,c.y+.004,c.z),r,Mskin,8,6,tuple(Er['sq']))
    nr_=sp['neck']['r']*cm;bk=wd(pi,-.5);fz=wd(0,-.8);cy=(bk.y*.62+fz.y*.38)
    K.tube(tag+' neck',[(0,cy,HC-bot*.55),(0,cy+.008,HC-bot-.02),(0,cy+.014,HC-bot-.075)],[nr_*.96,nr_,nr_*1.06],10,Mskin,True)
    st=K.finish(66)
    wid=lambda ny:round(2*raw(pi/2,ny)[0]*100,1)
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
    tag,C,jw,meas=build(sp);L=bpy.data.texts['snlib'].as_module();zc=HC-.03;o=.41;P=lambda nm:OUT+"\\%s_%s.png"%(tag.lower(),nm)
    if globals().get('SHOTS',1):
        L.render(P('a'),C,(0,-8,zc),(0,0,zc),res=(500,500),ortho=o)
        L.render(P('b'),C,(-8*math.sin(.65),-8*math.cos(.65),zc+1.4),(0,0,zc),res=(500,500),ortho=o)
        L.render(P('c'),C,(-8,0,zc),(0,0,zc),res=(500,500),ortho=o)
        jw.rotation_euler.x=.36;bpy.context.view_layer.update()
        L.render(P('d'),C,(-8*math.sin(.4),-8*math.cos(.4),zc+.6),(0,0,zc),res=(500,500),ortho=o)
        jw.rotation_euler.x=0;bpy.context.view_layer.update()
        strip([P(k) for k in 'abcd'],OUT+"\\%s_pick.jpg"%tag.lower(),500)
    if globals().get('REFS',0):
        t=tag.lower()+'_ref';RM.propshots(t,C,[('jaw',(0,-.03,-.09)),('nose',(0,-.1,0)),(' L',(.08,0,0)),(' R',(-.08,0,0)),('neck',(0,.02,-.12))])
        strip([OUT+"\\%s_hero.png"%t,OUT+"\\%s_apart.png"%t]+[OUT+"\\%s_turn%d.png"%(t,k) for k in range(8)],OUT+"\\%s_refs.jpg"%tag.lower(),250)
    meas['parts']=RM.dims(C) if globals().get('DIMS',0) else None;res[tag]=meas
    if globals().get('HIDE',1):C.hide_render=True;C.hide_viewport=True
json.dump(res,open(OUT+"\\heads_meas_%s.json"%'_'.join(str(i) for i in globals().get('WHICH',[])),'w'))
result={k:{kk:v[kk] for kk in v if kk not in('parts','hinge')} for k,v in res.items()}
