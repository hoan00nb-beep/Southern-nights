# Write every mesh of the named collections out as plain numbers (one .npz a collection) plus their pictures as .png,
# so the heads can be cut down for the game without Blender. Nothing in the blend file is changed.
# globals: COLLS=[collection names], SUB=folder name under models\out
import bpy,json,os
import numpy as np
MD=r"C:\Users\YOU\Documents\SouthernNights\models";OUT=MD+"\\out\\"+globals().get('SUB','dump')
os.makedirs(OUT,exist_ok=True)
done={};imgs={}
for cn in globals().get('COLLS',[]):
    C=bpy.data.collections.get(cn)
    if not C:done[cn]='missing';continue
    arr={};meta=[];dg=bpy.context.evaluated_depsgraph_get()
    for k,o in enumerate(o for o in C.objects if o.type=='MESH'):
        rot=tuple(o.rotation_euler);par=o.parent.name if o.parent else None
        me=o.data;me.calc_loop_triangles();n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(n,3)
        M=np.array(o.matrix_world,np.float32);w=co@M[:3,:3].T+M[:3,3]
        nt=len(me.loop_triangles);tv=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('vertices',tv);tl=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('loops',tl);tm=np.empty(nt,np.int32);me.loop_triangles.foreach_get('material_index',tm)
        arr['v%d'%k]=w;arr['t%d'%k]=tv.reshape(nt,3);arr['m%d'%k]=tm.astype(np.int16)
        if me.uv_layers:
            nl=len(me.loops);uv=np.empty(nl*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);arr['u%d'%k]=uv.reshape(nl,2)[tl].reshape(nt,3,2)
        mats=[]
        for m_ in me.materials:
            d={'name':m_.name if m_ else None,'rgb':[round(v,4) for v in m_.diffuse_color[:3]] if m_ else None,'img':None}
            if m_ and m_.use_nodes:
                for nd in m_.node_tree.nodes:
                    if nd.type=='TEX_IMAGE' and nd.image:d['img']=nd.image.name;imgs[nd.image.name]=nd.image
                    if nd.type=='BSDF_PRINCIPLED':d['rgb']=[round(v,4) for v in nd.inputs['Base Color'].default_value[:3]];d['rough']=round(nd.inputs['Roughness'].default_value,3)
            mats.append(d)
        meta.append({'k':k,'name':o.name,'parent':par,'loc':[round(v,5) for v in o.location],'rot':[round(v,5) for v in rot],'mats':mats,'verts':n,'tris':nt})
    arr['meta']=np.array(json.dumps(meta));np.savez_compressed(OUT+"\\"+cn.replace(' ','_')+".npz",**arr);done[cn]=[len(meta),int(sum(m['tris'] for m in meta))]
for nm,im in imgs.items():
    fp=OUT+"\\"+nm.replace(' ','_')+".png"
    if os.path.exists(fp) and not globals().get('REDO',0):continue
    t=im.copy();t.filepath_raw=fp;t.file_format='PNG';t.save();bpy.data.images.remove(t)
result={'done':done,'imgs':len(imgs)}
