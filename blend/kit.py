# Southern Nights build kit, on top of snlib. One Kit per model per level: 'hi' (detailed), 'mid' (the middle ground), 'low' (PS1).
# Lives in the .blend as the text block "snkit".
import bpy,math,numpy as np
from mathutils import Vector,Matrix
pi=math.pi
class Kit:
    def __init__(s,tag,level,low={},mid={}):
        s.L=L=bpy.data.texts['snlib'].as_module();s.tag=tag;s.level=level;s.LOW=level=='low';s.MID=level=='mid';s.lowsz=low;s.midsz=mid
        suf={'low':' lo','mid':' md','export':' ex'}.get(level,'')      # 'export': the detailed build, in a collection of its own, for packing into the game
        if suf:L.NAME=lambda n:n.replace(tag,tag+suf,1)
        s.C=L.coll(tag+{'low':' low','mid':' mid','export':' export'}.get(level,' hi'),clear=True)
    def q(s,hi,lo):
        if s.LOW:return lo
        if s.MID:return hi if lo==0 else max(lo,int(round(math.sqrt(hi*lo))))
        return hi
    def lin(s,h):return s.L.srgb2lin(s.L.hexrgb(h))
    def tex(s,name,arr):
        L=s.L
        if not s.LOW and not s.MID:return L.image(s.tag+' '+name,arr)
        w,h=(s.lowsz.get(name,(16,16)) if s.LOW else s.midsz.get(name,(32,32)));arr=np.asarray(arr,np.float32);Hh,W=arr.shape[:2]
        a=arr[:Hh//h*h,:W//w*w].reshape(h,Hh//h,w,W//w,3).mean((1,3));return L.image(s.tag+(' low ' if s.LOW else ' mid ')+name,np.round(a*31)/31)
    def mt(s,name,**k):return s.L.mat(s.tag+(' LOW ' if s.LOW else ' MID ' if s.MID else ' ')+name,closest=s.LOW or s.MID,**k)
    def flat(s,name,hexc,rough=.8,emit=0.):return s.L.mat(s.tag+' '+name,rgb=s.lin(hexc),rough=rough,emit=emit)
    def paint(s,name,hexc,seed=1,weave=.08,blotch=.24,stripe=0,fn=None,w=256,h=256,rough=.9):
        """a picture of plain stuff: base colour, grain, blotches; fn(img,u,v,n) may draw on it"""
        L=s.L;base=np.array(L.hexrgb(hexc),np.float32);n=L.noise2(h,w,seed);fine=np.random.default_rng(seed+7).random((h,w)).astype(np.float32)
        v=1+weave*(fine-.5)*2+blotch*(n-.5);img=base[None,None,:]*v[...,None]
        if stripe:img=img*(1-.14*((np.arange(w)[None,:]%stripe)<max(1,stripe//4)))[...,None]
        if fn:
            vv,uu=np.mgrid[0:h,0:w];img=fn(img,(uu+.5)/w,(vv+.5)/h,n)
        return s.mt(name,img=s.tex(name,np.clip(img,0,1)),rough=rough)
    def lathe(s,name,spec,n,m,fn=None,cap0=False,cap1=False,uvs=(1,1),lown=None,keepfn=False,start=pi):
        if s.LOW:
            n=lown or max(6,n//4);spec=spec[::2]+([spec[-1]] if (len(spec)-1)%2 else [])
            if not keepfn:fn=None
        if s.MID:n=max(6,int(round(math.sqrt(n*(lown or max(6,n//4))))))
        return s.L.grid(name,s.L.rings(spec,n,fn,start),s.C,m,True,cap0,cap1,True,uvs)
    def tube(s,name,pts,radii,n,m,cap=True,uvs=(1,1),keep=None):
        if s.LOW:
            n=max(4,n//3)
            if len(pts)>3:
                kp=keep or sorted(set([0,len(pts)//2,len(pts)-1]));pts=[pts[i] for i in kp];radii=[radii[i] for i in kp]
        if s.MID:n=max(5,int(round(math.sqrt(n*max(4,n//3)))))
        return s.L.tube(name,pts,radii,n,s.C,m,cap,1.0,True,uvs)
    def ball(s,name,c0,r,m,n=12,mm=8,sq=(1,1,1)):
        if s.LOW:n,mm=min(n,5),min(mm,3)
        if s.MID:n,mm=min(n,8),min(mm,5)
        P=[[(c0[0]+math.sin(2*pi*i/n)*math.sin(pi*j/mm)*r*sq[0],c0[1]-math.cos(2*pi*i/n)*math.sin(pi*j/mm)*r*sq[1],c0[2]-math.cos(pi*j/mm)*r*sq[2]) for i in range(n)] for j in range(mm+1)]
        return s.L.grid(name,P,s.C,m,True)
    def grid(s,name,P,m,wrap=False,uvs=(1,1),cap0=False,cap1=False):return s.L.grid(name,P,s.C,m,wrap,cap0,cap1,True,uvs)
    def strip(s,name,pts,wd,m,th=.004,nrm=None):
        pts=[Vector(p) for p in pts];R=[]
        for k,p in enumerate(pts):
            d=(pts[min(k+1,len(pts)-1)]-pts[max(k-1,0)]).normalized();nn=Vector(nrm[k] if nrm else (0,-1,0));x=d.cross(nn)
            if x.length<1e-5:x=Vector((1,0,0))
            x.normalize();y=x.cross(d).normalized();w_=wd[k] if isinstance(wd,(list,tuple)) else wd
            R.append([tuple(p+x*w_/2+y*th),tuple(p+x*w_/2-y*th),tuple(p-x*w_/2-y*th),tuple(p-x*w_/2+y*th)])
        return s.L.grid(name,R,s.C,m,True,True,True,False)
    def box(s,name,c,size,m,tile=1.0,rz=0.0,rx=0.0):
        """a box centred at c, size (x,y,z). Its picture repeats every `tile` metres. rz/rx turn it about its centre."""
        hx,hy,hz=size[0]/2,size[1]/2,size[2]/2;V=[];F=[];U=[]
        faces=[((0,-1,0),(1,0,0),(0,0,1)),((0,1,0),(-1,0,0),(0,0,1)),((1,0,0),(0,1,0),(0,0,1)),((-1,0,0),(0,-1,0),(0,0,1)),((0,0,1),(1,0,0),(0,1,0)),((0,0,-1),(1,0,0),(0,-1,0))]
        Mx=Matrix.Rotation(rz,3,'Z')@Matrix.Rotation(rx,3,'X')
        for nrm,ax,ay in faces:
            nrm,ax,ay=Vector(nrm),Vector(ax),Vector(ay);ext=Vector((hx,hy,hz));a=abs(ax.dot(ext));b=abs(ay.dot(ext));d=abs(nrm.dot(ext));k=len(V)
            for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)):
                p=nrm*d+ax*a*su+ay*b*sv;V.append(tuple(Mx@p+Vector(c)));U.append(((su+1)*a/tile,(sv+1)*b/tile))
            F.append((k,k+1,k+2,k+3))
        return s.L.obj(name,V,F,s.C,m,U,False)
    def names(s):return set(o.name for o in s.C.objects)
    def move(s,before,Mx):
        for o in s.C.objects:
            if o.name not in before and o.type=='MESH':o.data.transform(Mx);o.data.update()
    def finish(s,sharp=66):
        s.L.shade_all(s.C)
        for o in s.C.objects:
            if o.type=='MESH' and hasattr(o.data,'set_sharp_from_angle'):o.data.set_sharp_from_angle(angle=math.radians(sharp))
        st=s.L.stats(s.C);return {k:st[k] for k in('parts','verts','tris')}
    def head(s,name,HC,skull,paint,size=(1024,512)):
        """An egg head. skull(nx,ny,nz)->(x,y,z) in head space (x right, y up, z out of the face); paint(d)->picture, d has nx,ny,nz,X,th,n1,n2,gs.
        hi: 64 x 96 even grid. mid: 26 x 40, columns closer together over the face. low: 15 x 16 picked by hand, picture only covers the front 220 degrees."""
        L=s.L
        if s.LOW:
            THS=[math.radians(d) for d in(-180,-140,-105,-78,-56,-38,-22,-9,0,9,22,38,56,78,105,140)];NYS=[1,.93,.74,.52,.36,.21,.08,-.05,-.14,-.3,-.47,-.62,-.8,-.93,-1]
        elif s.MID:
            m,n=26,40;THS=[pi*(.55*u+.45*u**3) for u in [2*i/n-1 for i in range(n)]];NYS=[math.cos(pi*j/m) for j in range(m+1)]
        else:
            m,n=64,96;THS=[2*pi*i/n-pi for i in range(n)];NYS=[math.cos(pi*j/m) for j in range(m+1)]
        THM=1.92 if s.LOW else pi;n=len(THS);m=len(NYS)-1;P=[]
        for ny in NYS:
            sp=math.sqrt(max(0.,1-ny*ny));P.append([(lambda v:(v[0],-v[2],HC+v[1]))(skull(math.sin(th)*sp,ny,math.cos(th)*sp)) for th in THS])
        o=L.grid(name,P[::-1],s.C,None,True,False,False);uv=o.data.uv_layers[0]
        for p_ in o.data.polygons:
            for li in p_.loop_indices:
                vi=o.data.loops[li].vertex_index;j=m-vi//n;i=vi%n;uv.data[li].uv=(min(1.,max(0.,.5+THS[i]/(2*THM))),1-math.acos(max(-1.,min(1.,NYS[j])))/pi)
        if not s.LOW:
            for p_ in o.data.polygons:
                us=[uv.data[li].uv[0] for li in p_.loop_indices]
                if max(us)-min(us)>.5:
                    for li in p_.loop_indices:
                        if uv.data[li].uv[0]<.5:uv.data[li].uv[0]+=1
        W,Hh=size if not s.LOW else (size[0],size[0]);v,u=np.mgrid[0:Hh,0:W];th=((u+.5)/W-.5)*2*THM;ph=(v+.5)/Hh*pi
        d=dict(nx=np.sin(th)*np.sin(ph),ny=np.cos(ph),nz=np.cos(th)*np.sin(ph),th=th,n1=L.noise2(Hh,W,11),n2=L.noise2(Hh,W,12,((24,1.),(48,.6),(96,.3))));d['X']=np.abs(d['nx'])
        o.data.materials.append(s.mt('face',img=s.tex('face',np.clip(paint(d),0,1)),rough=.8));return o
    def ftube(s,name,pts,radii,n,m,cap=True,uvs=(1,1),xa=(1,0,0),keep=None):
        """a limb through the points with one fixed frame (xa stays sideways), so it can run along any direction and curl without twisting. radii: r or (sideways, other)"""
        if s.LOW:
            n=max(4,n//3)
            if len(pts)>3:
                kp=keep or sorted(set([0,len(pts)//2,len(pts)-1]));pts=[pts[i] for i in kp];radii=[radii[i] for i in kp]
        if s.MID:n=max(5,int(round(math.sqrt(n*max(4,n//3)))))
        P=[Vector(p) for p in pts];xa=Vector(xa);R=[]
        for k,p in enumerate(P):
            d=(P[min(k+1,len(P)-1)]-P[max(k-1,0)]).normalized();ya=d.cross(xa).normalized();xb=ya.cross(d).normalized();r=radii[k];rx,ry=(r if isinstance(r,(tuple,list)) else (r,r))
            R.append([tuple(p+xb*math.sin(2*pi*i/n+pi)*rx+ya*math.cos(2*pi*i/n+pi)*ry) for i in range(n)])
        return s.L.grid(name,R,s.C,m,True,cap,cap,True,uvs)
    def boxes(s,name,items,m,tile=1.0):
        """many boxes as one part. items: (centre, size) or (centre, size, rz)"""
        V=[];F=[];U=[]
        faces=[((0,-1,0),(1,0,0),(0,0,1)),((0,1,0),(-1,0,0),(0,0,1)),((1,0,0),(0,1,0),(0,0,1)),((-1,0,0),(0,-1,0),(0,0,1)),((0,0,1),(1,0,0),(0,1,0)),((0,0,-1),(1,0,0),(0,-1,0))]
        for it in items:
            c,size=it[0],it[1];Mx=Matrix.Rotation(it[2] if len(it)>2 else 0.,3,'Z');ext=Vector((size[0]/2,size[1]/2,size[2]/2))
            for nrm,ax,ay in faces:
                nrm,ax,ay=Vector(nrm),Vector(ax),Vector(ay);a=abs(ax.dot(ext));b=abs(ay.dot(ext));d=abs(nrm.dot(ext));k=len(V)
                for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)):
                    V.append(tuple(Mx@(nrm*d+ax*a*su+ay*b*sv)+Vector(c)));U.append(((su+1)*a/tile,(sv+1)*b/tile))
                F.append((k,k+1,k+2,k+3))
        return s.L.obj(name,V,F,s.C,m,U,False)
    def bx(s,name,x0,x1,y0,y1,z0,z1,m,tile=1.0):return s.box(name,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0),abs(y1-y0),abs(z1-z0)),m,tile)
    def picture(s,name,path,size_mid=(256,64),size_low=(128,32),rough=.9,emit=0.):
        """a material from a picture file (a painted sign). Cut down and sharpened at the middle and PS1 levels."""
        im=bpy.data.images.load(path,check_existing=False);w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[::-1,:,:3]
        if s.LOW or s.MID:
            W,H=(size_low if s.LOW else size_mid);a=a[:h//H*H,:w//W*W].reshape(H,h//H,W,w//W,3).mean((1,3));a=np.round(a*31)/31
        bpy.data.images.remove(im);return s.L.mat(s.tag+(' LOW ' if s.LOW else ' MID ' if s.MID else ' ')+name,img=s.L.image(s.tag+' '+s.level+' '+name,a),rough=rough,emit=emit,closest=s.LOW or s.MID)
