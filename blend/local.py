# local runner: python3 local.py <script.py> <level> [render] [export key]
import bpy,sys,time,math,json
t0=time.time();bpy.ops.wm.open_mainfile(filepath='/home/claude/blendfile/judge.blend')
for nm,f in(('snkit','kit.py'),('snlib','snlib.py'),('snexport','export.py')):
    t=bpy.data.texts.get(nm) or bpy.data.texts.new(nm);t.clear();t.write(open('/home/claude/blend/'+f).read())
try:bpy.context.scene.eevee.taa_render_samples=int(globals().get('SAMPLES',10))
except Exception as e:print('samples',e)
script,level=sys.argv[1],sys.argv[2];g={'LEVEL':level}
exec(compile(open('/home/claude/blend/'+script).read(),script,'exec'),g)
print('BUILT',g.get('result'),'in',round(time.time()-t0,1),'s')
G=g
