# Mrs. Pell, toned down to PS1: every part of the detailed model cut to a handful of triangles, every picture shrunk to a few pixels.
import bpy,numpy as np
L=bpy.data.texts['snlib'].as_module()
HI=bpy.data.collections['Pell hi'];C=L.coll('Pell low',clear=True)
RATIO=[('Pell head',.036),('Pell eye',.13),('Pell ear',.16),('Pell neck',.4),('Pell bodice',.13),('Pell waistband',.1),('Pell button',0),('Pell skirt',.085),('Pell hem',.085),('Pell shawl fringe',.34),('Pell shawl',.12),('Pell collar',.2),('Pell brooch gem',.2),('Pell brooch rim',0),
       ('Pell sleeve',.28),('Pell cuff lace',.45),('Pell cuff',.3),('Pell palm',.36),('Pell finger',.3),('Pell thumb',.34),('Pell shoe',.34),('Pell bonnet brim',.11),('Pell bonnet crown',.1),('Pell bonnet band',.25),('Pell tie',.4),('Pell bow tail',.5),('Pell bow knot',.2),('Pell bow',.35)]
SIZE={'pell face':(64,32),'pell dress':(16,16),'pell bodice':(16,16),'pell shawl':(32,16),'pell bonnet':(16,16),'pell lace':(8,8)}
def small(img):
    w,h=SIZE[img.name];nm='low '+img.name;W,H=img.size;a=np.empty(W*H*4,np.float32);img.pixels.foreach_get(a);a=a.reshape(H,W,4)[::-1,:,:3]
    a=a[:H//h*h,:W//w*w].reshape(h,H//h,w,W//w,3).mean((1,3))
    a=np.round(a*31)/31          # fifteen-bit colour, like the machine had
    return L.image(nm,a)
MAT={}
def lowmat(m):
    if m.name in MAT:return MAT[m.name]
    img=None
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE':img=n.image
    if img:nm=L.mat('LOW '+m.name,img=small(img),rough=.95,closest=True)
    else:nm=m
    MAT[m.name]=nm;return nm
dg=bpy.context.evaluated_depsgraph_get()
for o in list(HI.objects):
    r=next((v for k,v in RATIO if o.name.startswith(k)),.3)
    if r==0:continue
    n=o.copy();n.data=o.data.copy();n.name=o.name.replace('Pell','Pl',1);C.objects.link(n)
    md=n.modifiers.new('ps1','DECIMATE');md.ratio=r;md.use_collapse_triangulate=True
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(n.evaluated_get(dg));old=n.data;n.modifiers.clear();n.data=me;bpy.data.meshes.remove(old)
    for i,m in enumerate(n.data.materials):
        if m:n.data.materials[i]=lowmat(m)
st_=L.stats(C);result={k:st_[k] for k in('parts','verts','tris')};result['big']=sorted(st_['list'],key=lambda q:-q[2])[:8]
