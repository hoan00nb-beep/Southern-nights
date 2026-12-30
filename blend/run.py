# helpers kept in the .blend as the text block "snrun": build one man at one level, take his pictures
import bpy
M=r"C:\Users\YOU\Documents\SouthernNights\models";O=M+r"\out"
L=bpy.data.texts['snlib'].as_module()
def build(key,level):
    cg={};exec(compile(open(M+r"\cast.py").read(),'cast.py','exec'),cg)
    g={'WHO':cg['CAST'][key],'MID':level=='mid','LOW':level=='low'}
    exec(compile(open(M+r"\man.py").read(),'man.py','exec'),g);return g
import math
from mathutils import Vector
def top(C):return max((o.matrix_world@Vector(c)).z for o in C.objects if o.type=='MESH' for c in o.bound_box)
def quick(key,level,g,res=(600,900)):
    C=g['C'];T=top(C);zc=T/2
    L.render(O+r"\%s_%s_hero.png"%(key,level),C,(-3*math.sin(.5),-3*math.cos(.5)*1.0-0,zc+1.0),(0,0,zc),res=res,ortho=T*1.08)
    L.render(O+r"\%s_%s_face.png"%(key,level),C,(-.3,-1.2,g['HC']+.1),(0,0,g['HC']+.01),lens=70,res=(700,700))

import re
ARM=('shoulder','sleeve','cuff','hand','palm','finger','thumb','band','garter','bandage')
def offset(name):
    n=name.lower()
    if 'hat' in n or 'bonnet' in n or ' tie ' in n or 'bow tail' in n or 'bow knot' in n or re.search(r' bow [lr]$',n) and 'pell' in n or n.startswith(('pm bow','pl bow')):return (0,0,.36)
    if any(k in n for k in(' head',' eye',' ear')):return (0,0,.22)
    if any(k in n for k in ARM):
        m=re.search(r' ([lr])\d?$',n);return ((.3 if m and m.group(1)=='l' else -.3),0,0)
    if any(k in n for k in('kerchief','collar','neck','brooch')) and 'stand' not in n:return (0,0,.1)
    if any(k in n for k in('jacket','vest',' coat','shawl','stand collar','button')):return (-1.0,0,0)
    if any(k in n for k in('suspender','bib','towel','chain','watch','comb',' bow')):return (1.0,0,0)
    if any(k in n for k in('shoe','heel')):return (0,0,-.34)
    if any(k in n for k in('thigh','shin','boot','skirt','hem')):return (0,0,-.2)
    if any(k in n for k in('seat','belt','waistband')):return (0,0,-.08)
    return (0,0,0)
def sheetshots(tag,C,HC):
    T=top(C);zc=T/2;sc=T*1.1
    L.render(O+r"\%s_front.png"%tag,C,(0,-6,zc),(0,0,zc),res=(700,1000),ortho=sc)
    L.render(O+r"\%s_hero.png"%tag,C,(-3*math.sin(.5),-3*math.cos(.5),zc+1.0),(0,0,zc),res=(700,1000),ortho=sc)
    L.render(O+r"\%s_face.png"%tag,C,(-.3,-1.2,HC+.1),(0,0,HC+.01),lens=70,res=(700,700))
    for k in range(8):
        a=2*math.pi*k/8;L.render(O+r"\%s_turn%d.png"%(tag,k),C,(-6*math.sin(a),-6*math.cos(a),zc),(0,0,zc),res=(350,500),ortho=sc)
    keep={o.name:o.location.copy() for o in C.objects}
    try:
        for o in C.objects:o.location=o.location+Vector(offset(o.name))
        bpy.context.view_layer.update()
        L.render(O+r"\%s_apart.png"%tag,C,(0,-6,zc),(0,0,zc),res=(1000,1000),ortho=max(3.0,sc*1.5))
    finally:
        for o in C.objects:o.location=keep[o.name]
        bpy.context.view_layer.update()
    return {'top':T,'zc':zc,'scale':sc,'apart':max(3.0,sc*1.5)}
def dims(C):
    """measured off the built model: overall box, and each part's box"""
    out={}
    for o in C.objects:
        if o.type!='MESH':continue
        xs=[(o.matrix_world@v.co) for v in o.data.vertices]
        out[o.name]=[round(min(p.x for p in xs),4),round(max(p.x for p in xs),4),round(min(p.y for p in xs),4),round(max(p.y for p in xs),4),round(min(p.z for p in xs),4),round(max(p.z for p in xs),4),len(o.data.vertices),sum(len(p.vertices)-2 for p in o.data.polygons)]
    return out

def bbox(C):
    P=[o.matrix_world@Vector(c) for o in C.objects if o.type=='MESH' for c in o.bound_box]
    lo=Vector((min(p.x for p in P),min(p.y for p in P),min(p.z for p in P)));hi=Vector((max(p.x for p in P),max(p.y for p in P),max(p.z for p in P)));return lo,hi
def propshots(tag,C,explode,face=None,apart_from=(0,-1,0)):
    """pictures for anything that is not a standing person: square, framed on its own box, lights scaled to its size"""
    lo,hi=bbox(C);c=(lo+hi)/2;sz=hi-lo;sc=max(sz.z,math.hypot(sz.x,sz.y))*1.08;ls=max(1.,sc/2.6);far=max(8,sc*2)
    L.render(O+"\\%s_front.png"%tag,C,(c.x,c.y-far,c.z),tuple(c),res=(1000,1000),ortho=sc,ls=ls)
    L.render(O+"\\%s_hero.png"%tag,C,(c.x-far*math.sin(.6),c.y-far*math.cos(.6),c.z+far*.4),tuple(c),res=(1000,1000),ortho=sc,ls=ls)
    if face:L.render(O+"\\%s_face.png"%tag,C,face[0],face[1],lens=face[2],res=(700,700))
    for k in range(8):
        a=2*math.pi*k/8;L.render(O+"\\%s_turn%d.png"%(tag,k),C,(c.x-far*math.sin(a),c.y-far*math.cos(a),c.z+far*.1),tuple(c),res=(500,500),ortho=sc,ls=ls)
    keep={o.name:o.location.copy() for o in C.objects}
    try:
        for o in C.objects:
            for sub,off in explode:
                if (sub in(' L',' R') and re.search(sub+r'\d?$',o.name)) or (sub not in(' L',' R') and sub.lower() in o.name.lower()):
                    o.location=o.location+Vector(off);break
        bpy.context.view_layer.update();lo2,hi2=bbox(C);c2=(lo2+hi2)/2;s2=hi2-lo2
        sa=max(s2.z,math.hypot(s2.x,s2.y))*1.05;v=Vector(apart_from).normalized()*max(8,sa*2)
        L.render(O+"\\%s_apart.png"%tag,C,tuple(c2+v),tuple(c2),res=(1000,1000),ortho=sa,ls=max(1.,sa/2.6))
    finally:
        for o in C.objects:o.location=keep[o.name]
        bpy.context.view_layer.update()
    return {'lo':[round(v,4) for v in lo],'hi':[round(v,4) for v in hi],'scale':sc,'apart_scale':sa}
def make(script,level,**kw):
    t=bpy.data.texts.get('snkit') or bpy.data.texts.new('snkit');t.clear();t.write(open(M+"\\kit.py").read())
    g=dict(LEVEL=level,**kw);exec(compile(open(M+"\\"+script).read(),script,'exec'),g);return g

def versions(tag,C,kind,HC=None,FACE=None):
    """one hero and one face picture of any version, framed the same way as its sheet"""
    if kind=='person':
        T=top(C);zc=T/2;sc=T*1.1
        L.render(O+"\\%s_hero.png"%tag,C,(-3*math.sin(.5),-3*math.cos(.5),zc+1.0),(0,0,zc),res=(700,1000),ortho=sc)
        L.render(O+"\\%s_face.png"%tag,C,(-.3,-1.2,HC+.1),(0,0,HC+.01),lens=70,res=(700,700))
    else:
        lo,hi=bbox(C);c=(lo+hi)/2;sz=hi-lo;sc=max(sz.z,math.hypot(sz.x,sz.y))*1.08;ls=max(1.,sc/2.6);far=max(8,sc*2)
        L.render(O+"\\%s_hero.png"%tag,C,(c.x-far*math.sin(.6),c.y-far*math.cos(.6),c.z+far*.4),tuple(c),res=(1000,1000),ortho=sc,ls=ls)
        L.render(O+"\\%s_face.png"%tag,C,FACE[0],FACE[1],lens=FACE[2],res=(700,700))

# ---- the display: every model on its own stand, so they can be looked at side by side ----
import contextlib,functools
def stand_of(C):
    for o in C.objects:
        if o.type=='EMPTY' and o.name.startswith('Stand: '):return o
    return None
@contextlib.contextmanager
def home(C):
    """while measuring or taking pictures, the model goes back to the middle of the world; afterwards back to its stand"""
    st=stand_of(C);keep=st.location.copy() if st else None
    try:
        if st:st.location=(0,0,0);bpy.context.view_layer.update()
        yield
    finally:
        if st:st.location=keep;bpy.context.view_layer.update()
def _homed(f):
    @functools.wraps(f)
    def g(tag,C,*a,**k):
        with home(C):return f(tag,C,*a,**k)
    return g
sheetshots=_homed(sheetshots);propshots=_homed(propshots);versions=_homed(versions)
def place(cname,loc):
    C=bpy.data.collections.get(cname)
    if not C:return None
    st=stand_of(C)
    if not st:
        st=bpy.data.objects.new('Stand: '+cname,None);st.empty_display_type='PLAIN_AXES';st.empty_display_size=.25;C.objects.link(st)
    for o in C.objects:
        if o is not st and o.parent is None:o.parent=st
    st.location=loc;return st
def label(text,loc,size=.16,coll='Display labels'):
    K=bpy.data.collections.get(coll)
    if not K:
        K=bpy.data.collections.new(coll);bpy.context.scene.collection.children.link(K)
    name='Label: '+text+' @%d,%d'%(round(loc[0]*10),round(loc[1]*10));o=bpy.data.objects.get(name)
    if not o:
        cu=bpy.data.curves.new(name,'FONT');o=bpy.data.objects.new(name,cu);K.objects.link(o)
    o.data.body=text;o.data.size=size;o.data.align_x='CENTER';o.data.extrude=.004;o.location=loc;o.rotation_euler=(math.radians(90),0,0)
    m=bpy.data.materials.get('Display label') or L.mat('Display label',rgb=(.85,.8,.68),rough=.6,emit=.6)
    if not o.data.materials:o.data.materials.append(m)
    return o
