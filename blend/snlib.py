# Southern Nights model kit. Lives in the .blend as the text block "snlib"; scripts load it with bpy.data.texts['snlib'].as_module().
# Units: metres, z up, the character faces -Y. Hip joint of a body at scale 1 is at z=.86.
import bpy,bmesh,math,numpy as np
from mathutils import Vector,Matrix
def coll(name,clear=False):
    c=bpy.data.collections.get(name)
    if not c:
        c=bpy.data.collections.new(name);bpy.context.scene.collection.children.link(c)
    if clear:
        for o in list(c.objects):
            me=o.data;bpy.data.objects.remove(o,do_unlink=True)
            if me and me.users==0 and isinstance(me,bpy.types.Mesh):bpy.data.meshes.remove(me)
    return c
def image(name,arr):
    """arr: H x W x 3 floats 0..1, row 0 at the TOP."""
    arr=np.clip(np.asarray(arr,dtype=np.float32),0,1);h,w=arr.shape[:2]
    im=bpy.data.images.get(name)
    if im and (im.size[0]!=w or im.size[1]!=h):bpy.data.images.remove(im);im=None
    if not im:im=bpy.data.images.new(name,w,h,alpha=False)
    px=np.ones((h,w,4),np.float32);px[...,:3]=arr[::-1];im.pixels.foreach_set(px.ravel());im.pack();return im
def mat(name,rgb=(.5,.5,.5),img=None,rough=.92,emit=0.0,closest=False):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial');b=nt.nodes.new('ShaderNodeBsdfPrincipled');nt.links.new(b.outputs[0],out.inputs[0])
    b.inputs['Roughness'].default_value=rough;b.inputs['Base Color'].default_value=(*rgb,1)
    if img:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=img;t.interpolation='Closest' if closest else 'Linear';nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if emit:nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    elif emit:
        b.inputs['Emission Color'].default_value=(*rgb,1);b.inputs['Emission Strength'].default_value=emit
    m.diffuse_color=(*rgb,1);return m
NAME=lambda n:n
def obj(name,verts,faces,c,material=None,uvs=None,smooth=True):
    name=NAME(name)
    old=bpy.data.objects.get(name)
    if old:
        me=old.data;bpy.data.objects.remove(old,do_unlink=True)
        if me.users==0:bpy.data.meshes.remove(me)
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in verts],[],[tuple(f) for f in faces]);me.update()
    if uvs is not None:
        uv=me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            for li in p.loop_indices:uv.data[li].uv=uvs[me.loops[li].vertex_index]
    for p in me.polygons:p.use_smooth=smooth
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new(name,me);c.objects.link(o)
    if material:me.materials.append(material)
    return o
def grid(name,P,c,material=None,wrap=True,cap0=False,cap1=False,smooth=True,uvscale=(1,1),flip=False):
    """P: rows x cols x 3 points. wrap closes each row into a ring. UV: u along the row, v up the rows."""
    P=np.asarray(P,float);m,n,_=P.shape;V=P.reshape(-1,3).tolist();F=[];U=[]
    for j in range(m):
        for i in range(n):U.append((i/(n if wrap else max(1,n-1))*uvscale[0],j/max(1,m-1)*uvscale[1]))
    for j in range(m-1):
        for i in range(n if wrap else n-1):
            a=j*n+i;b=j*n+(i+1)%n;d=(j+1)*n+i;e=(j+1)*n+(i+1)%n;F.append((a,d,e,b) if flip else (a,b,e,d))
    if cap0:
        V.append(P[0].mean(0).tolist());U.append((.5,0));k=len(V)-1
        for i in range(n):F.append((k,i,(i+1)%n) if flip else (k,(i+1)%n,i))
    if cap1:
        V.append(P[-1].mean(0).tolist());U.append((.5,1));k=len(V)-1;o=(m-1)*n
        for i in range(n):F.append((k,o+(i+1)%n,o+i) if flip else (k,o+i,o+(i+1)%n))
    return obj(name,V,F,c,material,U,smooth)
def rings(spec,n,fn=None,start=0.0):
    """spec: list of (z, rx, ry, cx, cy). Angle 0 points to -Y (the front), going to +X (her left). fn(a,z,k)->radius scale."""
    R=[]
    for k,(z,rx,ry,cx,cy) in enumerate(spec):
        row=[]
        for i in range(n):
            a=start+2*math.pi*i/n;s=fn(a,z,k) if fn else 1.0
            row.append((cx+math.sin(a)*rx*s,cy-math.cos(a)*ry*s,z))
        R.append(row)
    return R
def tube(name,pts,radii,n,c,material=None,cap=True,squash=1.0,smooth=True,uvscale=(1,1)):
    """A limb through the points; radii per point (float or (rx,ry))."""
    pts=[Vector(p) for p in pts];R=[]
    for k,p in enumerate(pts):
        d=(pts[min(k+1,len(pts)-1)]-pts[max(k-1,0)]).normalized();x=d.cross(Vector((0,-1,0)))
        if x.length<1e-4:x=Vector((1,0,0))
        x.normalize();y=d.cross(x).normalized();r=radii[k];rx,ry=(r if isinstance(r,(tuple,list)) else (r,r*squash))
        R.append([tuple(p+x*math.cos(2*math.pi*i/n)*rx+y*math.sin(2*math.pi*i/n)*ry) for i in range(n)])
    return grid(name,R,c,material,True,cap,cap,smooth,uvscale)
def gs(x,y,x0,y0,sx,sy):return math.exp(-((x-x0)/sx)**2-((y-y0)/sy)**2)
def hexrgb(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def srgb2lin(c):return tuple(((v/12.92) if v<=.04045 else ((v+.055)/1.055)**2.4) for v in c)
def noise2(h,w,seed,octs=((4,1.),(8,.5),(16,.25),(32,.12))):
    r=np.random.default_rng(seed);out=np.zeros((h,w),np.float32)
    for cells,amp in octs:
        g=r.random((cells+1,cells+1)).astype(np.float32);y=np.linspace(0,cells,h,endpoint=False);x=np.linspace(0,cells,w,endpoint=False)
        y0=y.astype(int);x0=x.astype(int);fy=(y-y0)[:,None];fx=(x-x0)[None,:];fy=fy*fy*(3-2*fy);fx=fx*fx*(3-2*fx)
        a=g[y0][:,x0];b=g[y0][:,x0+1];cc=g[y0+1][:,x0];d=g[y0+1][:,x0+1];out+=amp*((a*(1-fx)+b*fx)*(1-fy)+(cc*(1-fx)+d*fx)*fy)
    return out/sum(a for _,a in octs)
def shade_all(c,auto=True):
    for o in c.objects:
        if o.type=='MESH':
            for p in o.data.polygons:p.use_smooth=True
def stats(c):
    v=f=0;parts=[]
    dg=bpy.context.evaluated_depsgraph_get()
    for o in c.objects:
        if o.type!='MESH':continue
        e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();parts.append((o.name,len(me.vertices),len(me.loop_triangles)));v+=len(me.vertices);f+=len(me.loop_triangles);e.to_mesh_clear()
    return {'parts':len(parts),'verts':v,'tris':f,'list':parts}
def render(path,c,cam_loc,look,lens=50,res=(900,1200),ortho=None,bg=(.06,.06,.07),ls=1.0):
    """Render only collection c with its own three lights. Every scene setting it touches is put back afterwards, whatever happens."""
    sc=bpy.context.scene;r=sc.render;ims=r.image_settings
    keep={k.name:k.hide_render for k in bpy.data.collections};lk={o.name:o.hide_render for o in bpy.data.objects if o.type=='LIGHT'}
    saved=(sc.camera,r.resolution_x,r.resolution_y,r.resolution_percentage,r.filepath,r.film_transparent,getattr(ims,'media_type',None),ims.file_format);cmode=ims.color_mode
    w=sc.world;bn=None;oldw=None
    try:
        if c is not None:      # c=None: leave every collection as it is and render the whole scene
            for k in bpy.data.collections:k.hide_render=(k is not c)
        cam=bpy.data.objects.get('SN cam')
        if not cam:
            cd=bpy.data.cameras.new('SN cam');cam=bpy.data.objects.new('SN cam',cd);sc.collection.objects.link(cam)
        cam.location=cam_loc;d=Vector(look)-Vector(cam_loc);cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
        if ortho:cam.data.type='ORTHO';cam.data.ortho_scale=ortho
        else:cam.data.type='PERSP';cam.data.lens=lens
        sc.camera=cam;r.resolution_x,r.resolution_y=res;r.resolution_percentage=100;r.filepath=path
        r.film_transparent=True
        if saved[6] is not None:ims.media_type='IMAGE'
        ims.file_format='PNG';ims.color_mode='RGBA'
        Ls=[]
        for nm,loc,en,colr in(('SN key',(-2.2,-3.2,3.2),520,(1,.94,.86)),('SN fill',(2.6,-2.4,1.6),170,(.75,.82,1)),('SN rim',(1.2,3,2.6),300,(1,.9,.8))):
            o=bpy.data.objects.get(nm)
            if not o:
                ld=bpy.data.lights.new(nm,'AREA');o=bpy.data.objects.new(nm,ld);sc.collection.objects.link(o)
            o.data.energy=en*ls*ls;o.data.size=2.2*ls;o.data.color=colr;o.location=Vector(look)+Vector(loc)*ls;o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler();o.hide_render=False;Ls.append(o.name)
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.name not in Ls:o.hide_render=True
        if w and w.use_nodes and 'Background' in w.node_tree.nodes:
            bn=w.node_tree.nodes['Background'];oldw=(tuple(bn.inputs[0].default_value),bn.inputs[1].default_value);bn.inputs[0].default_value=(*bg,1);bn.inputs[1].default_value=1
        bpy.ops.render.render(write_still=True)
    finally:
        for k in bpy.data.collections:
            if k.name in keep:k.hide_render=keep[k.name]
        for o in bpy.data.objects:
            if o.type=='LIGHT':o.hide_render=lk.get(o.name,True)
        sc.camera,r.resolution_x,r.resolution_y,r.resolution_percentage,r.filepath,r.film_transparent=saved[:6]
        if saved[6] is not None:ims.media_type=saved[6]
        try:
            if saved[6]!='VIDEO':ims.color_mode=cmode
            ims.file_format=saved[7]
        except Exception:pass
        if bn and oldw:bn.inputs[0].default_value=oldw[0];bn.inputs[1].default_value=oldw[1]
    return path
