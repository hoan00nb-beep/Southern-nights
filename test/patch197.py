# HELD (big thing, not live): Doctor Abrams's new model, built in Blender from his blueprint (refs/blue/doctor_blueprint.md, blend/doc.py). Two sizes, as the game has two: himself, and after a dose.
# A medicine bottle: straight sides, no waist, a tall white collar, a green bow tie, nine buttons in a perfectly straight row (a zig-zag with one gone after a dose).
# The game still draws his glasses and their glare, the side tufts, the moustache, his hands and the green ring. The drawn neck ribbon and the stethoscope go (the model has the bow tie).
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
for k in('doc','doc2'):
    J=open('/home/claude/bm/bm_%s.json'%k).read();json.loads(J);rep("const BMX=(()=>{","BMP.%s=%s;\nconst BMX=(()=>{"%(k,J))
rep("p.two&&p._bn!==p.name){p._bn=p.name;const k=WHO[p.name];","p.two&&p._bn!==(p.bmk||p.name)){p._bn=p.bmk||p.name;const k=p.bmk||WHO[p.name];")
rep("DOCS=BPX('doctor',KF[0]),DOCB=BPX('doctor2',KF[0]);","DOCS={...BPX('doctor',KF[0]),acc:[],bmk:'doc'},DOCB={...BPX('doctor2',KF[0]),acc:[],bmk:'doc2'};")
rep("es:.0095,eb:1,eem:.9,iris:null,tuft:0,nobm:0,redpt:1}","es:.0095,eb:1,eem:.9,iris:null,tuft:0,nobm:0,redpt:1,bmk:'sly'}")
rep('"wear":[["steth","#1f1c1f"]]','"wear":[]',2)
rep("pose:'stand',ribbon:1,htilt:0,es:.0195","pose:'stand',ribbon:0,htilt:0,es:.0195")
open(p,'w').write(s);print('p197 ok',len(s))
