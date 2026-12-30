# Blueprint pictures for one character: front (measured), hero, taken apart, turnaround. Run with NAME and EXPLODE set.
import bpy,math,os
from mathutils import Vector
L=bpy.data.texts['snlib'].as_module()
def shots(cname,tag,O,explode,zc=.92,scale=1.95,face=(0,0,1.46)):
    C=bpy.data.collections[cname];out={}
    L.render(O+"\\%s_front.png"%tag,C,(0,-6,zc),(0,0,zc),res=(700,1000),ortho=scale)
    L.render(O+"\\%s_hero.png"%tag,C,(-1.5,-2.6,1.45),(0,0,zc+.03),lens=50,res=(700,1000))
    L.render(O+"\\%s_face.png"%tag,C,(-.25,-1.1,face[2]+.04),face,lens=85,res=(700,700))
    for k in range(8):
        a=2*math.pi*k/8;L.render(O+"\\%s_turn%d.png"%(tag,k),C,(-6*math.sin(a),-6*math.cos(a),zc),(0,0,zc),res=(350,500),ortho=scale)
    keep={o.name:o.location.copy() for o in C.objects}
    try:
        for o in C.objects:
            for pre,off in explode:
                if o.name.startswith(pre):o.location=o.location+Vector(off);break
        bpy.context.view_layer.update()
        L.render(O+"\\%s_apart.png"%tag,C,(0,-6,zc),(0,0,zc),res=(1000,1000),ortho=3.0)
    finally:
        for o in C.objects:o.location=keep[o.name]
    return 1
