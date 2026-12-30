# local sheet maker: pictures of one collection (hero, top, side, front, extra close-ups, exploded, 8-way turnaround) pasted on one page
import bpy,math,time
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
def bbox(C,only=None):
    lo=Vector((1e9,)*3);hi=Vector((-1e9,)*3)
    for o in C.objects:
        if o.type!='MESH' or o.hide_render or (only and not only(o)):continue
        for c in o.bound_box:
            w=o.matrix_world@Vector(c)
            for k in range(3):lo[k]=min(lo[k],w[k]);hi[k]=max(hi[k],w[k])
    return lo,hi
def shots(L,C,tag,out,explode=None,closeups=(),turn=8,res=420,tres=210,elev=.32):
    lo,hi=bbox(C);c=(lo+hi)/2;sz=hi-lo;sc=max(sz.z,math.hypot(sz.x,sz.y))*1.06;far=max(8,sc*2.2);ls=max(1.,sc/2.6);R={}
    def r(name,cam,look,ortho=None,lens=50,size=(res,res)):
        p='%s/%s_%s.png'%(out,tag,name);L.render(p,C,tuple(cam),tuple(look),lens=lens,res=size,ortho=ortho,ls=ls);R[name]=p
    r('hero',(c.x-far*math.sin(.75),c.y-far*math.cos(.75),c.z+far*.45),c,ortho=sc,size=(int(res*1.5),res))
    r('top',(c.x,c.y-.001,c.z+far),c,ortho=max(sz.x,sz.y)*1.06,size=(res,res))
    r('side',(c.x-far,c.y,c.z),c,ortho=max(sz.y,sz.z)*1.06,size=(int(res*1.5),int(res*.6)))
    for name,cam,look,lens in closeups:r(name,cam,look,lens=lens)
    for k in range(turn):
        a=2*math.pi*k/turn;r('turn%d'%k,(c.x-far*math.sin(a),c.y-far*math.cos(a),c.z+far*elev),c,ortho=sc,size=(tres,tres))
    if explode:
        keep={o.name:o.location.copy() for o in C.objects}
        try:
            for o in C.objects:
                d=explode(o.name)
                if d:o.location=o.location+Vector(d)
            bpy.context.view_layer.update();lo2,hi2=bbox(C);c2=(lo2+hi2)/2;s2=hi2-lo2;sa=max(s2.z,math.hypot(s2.x,s2.y))*1.04;f2=max(8,sa*2.2)
            p='%s/%s_apart.png'%(out,tag);L.render(p,C,(c2.x-f2*math.sin(.75),c2.y-f2*math.cos(.75),c2.z+f2*.5),tuple(c2),res=(int(res*1.5),res),ortho=sa,ls=max(1.,sa/2.6));R['apart']=p
        finally:
            for o in C.objects:o.location=keep[o.name]
            bpy.context.view_layer.update()
    return R,{'lo':[round(v,3) for v in lo],'hi':[round(v,3) for v in hi]}
def font(sz,bold=False):
    for f in(['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'] if bold else [])+['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        try:return ImageFont.truetype(f,sz)
        except Exception:pass
    return ImageFont.load_default()
def page(path,title,sub,rows,notes=(),W=1500,bg=(232,220,198),ink=(42,26,20),red=(120,26,22)):
    """rows: list of rows; a row is a list of (image path, caption)"""
    pad=28;ims=[[(Image.open(p).convert('RGB'),cap) for p,cap in row] for row in rows];H=pad+70+(30 if sub else 0)
    lay=[]
    for row in ims:
        tw=sum(im.size[0] for im,_ in row)+pad*(len(row)-1);k=min(1.,(W-2*pad)/tw);h=max(int(im.size[1]*k) for im,_ in row);lay.append((k,h));H+=h+44
    H+=26*len(notes)+pad
    pg=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(pg);d.text((pad,pad),title,fill=ink,font=font(34,True));y=pad+50
    if sub:d.text((pad,y),sub,fill=ink,font=font(17));y+=30
    y+=14
    for row,(k,h) in zip(ims,lay):
        x=pad
        for im,cap in row:
            im2=im.resize((int(im.size[0]*k),int(im.size[1]*k)));pg.paste(im2,(x,y));d.text((x+4,y+im2.size[1]+4),cap,fill=red,font=font(17,True));x+=im2.size[0]+pad
        y+=h+44
    for n in notes:d.text((pad,y),n,fill=ink,font=font(17));y+=26
    pg.save(path,quality=90);return path
