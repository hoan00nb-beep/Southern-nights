# Turn a model built for the game ('<Tag> export' collection) into the game's own packed format: every part in the space of the bone it hangs on.
import bpy,json,base64,math,os,numpy as np,re
from mathutils import Vector
O=r"C:\Users\YOU\Documents\SouthernNights\models\out"
def lin2s(c):return [float((12.92*v) if v<=.0031308 else 1.055*v**(1/2.4)-.055) for v in c]
def group(name):
    n=name.lower();m=re.search(r' ([lr])\d*$',n);side='L' if m and m.group(1)=='l' else 'R' if m else ''
    if any(k in n for k in('palm','finger','thumb',' hand','bandage','skirt',' hem')) or ' shoe' in n and 'pell' in n:return None,side
    if ' hat ' in n or ('pell' in n and any(k in n for k in('bonnet',' tie ',' bow '))):return 'hat',side
    if any(k in n for k in(' head',' ear ',' eye ')):return 'h',side
    if any(k in n for k in('upper sleeve','forearm sleeve')) or re.search(r' sleeve [lr]$',n):return 'arm',side
    if 'arm band' in n:return 'B','L'      # the mourning band is on his left arm
    if any(k in n for k in('shoulder','garter')):return 'B',side
    if 'cuff' in n:return 'E',side
    if any(k in n for k in('thigh','shin','boot shaft')):return 'leg',side
    if any(k in n for k in('shoe','heel')):return 'F',side
    return 't',''
def export(key,C,B,drop=(),has_head=True,acc=(),grp=None):      # grp: a creature's own way of sorting its parts; a group name of its own hangs on the body's origin
    H=B['H'];origin={'t':(0,0,B['HIP']),'h':(0,B.get('HY',0),B['HC']),'hat':(0,B.get('HY',0),B['HC'])};scale={'h':B['hsH'],'hat':B['hsH']}
    G={}   # (group, side, tex) -> lists
    T={}
    for o in C.objects:
        if o.type!='MESH':continue
        g,side=(grp or group)(o.name)
        if g is None or any(d in o.name.lower() for d in drop):continue
        if g in('h','hat') and not has_head:continue
        me=o.data;mat=me.materials[0] if me.materials else None;img=None;col=(1,1,1)
        if mat and mat.use_nodes:
            for nd in mat.node_tree.nodes:
                if nd.type=='TEX_IMAGE' and nd.image:img=nd.image
        if img is None and mat:col=lin2s(mat.diffuse_color[:3])
        em=0
        if mat and mat.use_nodes:
            for nd in mat.node_tree.nodes:
                if nd.type=='BSDF_PRINCIPLED' and nd.inputs['Emission Strength'].default_value>0:em=1
        tex='white'
        if img is not None:
            tex=re.sub(r'[^a-z0-9]','',img.name.lower().replace(key.lower(),'',1)) or 'tex';T[tex]=img
        if g in('t','h','hat'):org=Vector(origin[g])
        elif g in('arm','B'):org=Vector(((1 if side=='L' else -1)*B['S'],0,B['SHZ']))
        elif g=='E':org=Vector(((1 if side=='L' else -1)*B['S'],0,B['SHZ']-B.get('EL',.3)*H))
        elif g=='leg':org=Vector(((1 if side=='L' else -1)*B['LX'],0,B['HIP']))
        elif g=='F':org=Vector(((1 if side=='L' else -1)*B['LX'],0,B['HIP']-.81*H))
        else:org=Vector(origin['t'])
        sc=scale.get(g,H);me.calc_loop_triangles();cn=me.corner_normals;uv=me.uv_layers[0].data if me.uv_layers else None
        D=G.setdefault((g,side,tex,em),{'idx':{},'P':[],'N':[],'U':[],'K':[],'I':[]});mw=o.matrix_world
        for t in me.loop_triangles:
            for li in t.loops:
                vi=me.loops[li].vertex_index;p=(mw@me.vertices[vi].co-org)/sc;n=cn[li].vector;u=uv[li].uv if uv else (0,0)
                kq=(o.name,vi,round(n.x,2),round(n.y,2),round(n.z,2),round(u[0],4),round(u[1],4))
                j=D['idx'].get(kq)
                if j is None:
                    j=D['idx'][kq]=len(D['P']);D['P'].append((p.x,p.z,-p.y));D['N'].append((n.x,n.z,-n.y));D['U'].append((u[0],1-u[1]));D['K'].append(col)
                D['I'].append(j)
    out={'c':{'acc':list(acc),'my':round(-B.get('MD',0)*B['RY']/B['hsH']*.9,4),'mz':round(-B.get('MD',0)*.08,4)},'t':{},'m':{},'d':{'t':[],'h':[],'hat':[],'A':{'L':[],'R':[]},'F':{'L':[],'R':[]},'B':{'L':[],'R':[]},'S':{'L':[],'R':[]},'E':{'L':[],'R':[]}}}
    nv=nt=0
    for (g,side,tex,em),D in G.items():
        P=np.array(D['P'],np.float32);N=np.array(D['N'],np.float32);U=np.array(D['U'],np.float32);K=np.array(D['K'],np.float32);I=np.array(D['I'],np.uint16)
        assert len(P)<65536,(g,side,tex,len(P))
        s=float(np.abs(P).max()/32000);b=(np.round(P/s).astype('<i2').tobytes()+np.clip(np.round(N*120),-127,127).astype('i1').tobytes()+np.clip(np.round(U*2048),-32767,32767).astype('<i2').tobytes()+np.clip(np.round(K*255),0,255).astype('u1').tobytes()+I.astype('<u2').tobytes())
        q={'nv':len(P),'ni':len(I),'s':s}
        if g in('arm','leg'):      # cloth over a joint: how much each point leans on the lower bone
            L=.3 if g=='arm' else .41;w=np.clip((-P[:,1]-(L-.07))/.14,0,1);w=w*w*(3-2*w);b+=np.round(w*255).astype('u1').tobytes();q['w']=1
        q['d']=base64.b64encode(b).decode();name=g+side+'_'+tex+('E' if em else '');out['m'][name]=q;nv+=len(P);nt+=len(I)//3
        dst={'t':out['d']['t'],'h':out['d']['h'],'hat':out['d']['hat']}.get(g)
        if dst is None:dst=out['d'][{'arm':'B','leg':'A','B':'S','E':'E','F':'F'}[g]][side] if g in('arm','leg','B','E','F') else out['d'].setdefault(g,[])
        dst.append([name,tex,em] if em else [name,tex])
    for tex,img in T.items():
        w,h=img.size;tw,th=(min(w,1024),512 if h>=512 else 256) if w>h else (min(w,128),min(h,128));im=img.copy();im.scale(tw,th)
        px=np.array(im.pixels[:],np.float32).reshape(th,tw,4)[...,:3];av=px.mean((0,1));path=os.path.join(O,'bm_%s_%s.jpg'%(key,tex))
        im.file_format='JPEG';im.filepath_raw=path;im.save()
        bpy.data.images.remove(im)
        out['t'][tex]=[tw,th,base64.b64encode(open(path,'rb').read()).decode(),'#%02x%02x%02x'%tuple(int(max(0,min(1,v))*255) for v in av)]
    json.dump(out,open(os.path.join(O,'bm_%s.json'%key),'w'));return {'verts':nv,'tris':nt,'meshes':len(out['m']),'tex':{k:len(v[2]) for k,v in out['t'].items()},'bytes':os.path.getsize(os.path.join(O,'bm_%s.json'%key))}

PROP=dict(H=1.,HIP=0.,S=0.,SHZ=0.,LX=0.,HC=0.,hsH=1.,RX=1.,RY=1.,RZ=1.,MD=0.)      # a thing that stands still: one group, metres, its own origin

def siren_grp(name):      # the woman in the water: the game keeps her own face, eyes, ear fins, moving hair and hands
    n=name.lower();m=re.search(r' ([lr])\d*$',n);side='L' if m and m.group(1)=='l' else 'R' if m else ''
    if any(k in n for k in(' head',' eye ',' pupil ','ear fin',' hair',' palm',' finger',' claw',' thumb',' web ',' hand ')):return None,side
    if 'upper arm' in n:return 'B',side
    if 'forearm' in n or 'arm fin' in n:return 'E',side
    if any(k in n for k in(' tail ','ridge fin','fluke')):return 'tail',''
    return 't',''
def cat_grp(name):        # the cat: a new head; the game keeps its own walking legs, body, tail, blinking eyes and mouth
    n=name.lower()
    if any(k in n for k in(' head',' muzzle',' nose',' ear ','inner ear','whisker')):return 'h',''
    return None,''
