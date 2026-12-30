# HELD (big thing, not live): Hezekiah Nettlebone's new model, built in Blender from his blueprint (refs/blue/hezekiah_blueprint.md, blend/hez.py) on the same kit as the other men.
# The old straw ring, the beard strands that went through his mouth, the stuck-on nose and ears all go: the new model has its own. You never see his eyes.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
J=open('/home/claude/bm/bm_hez.json').read();json.loads(J)
rep("const BMX=(()=>{","BMP.hez="+J+";\nconst BMX=(()=>{")
rep("const WHO={'Abel Finch':'abel',","const WHO={'Little man':'hez','Hezekiah Nettlebone':'hez','Abel Finch':'abel',")
rep("smile:.1,straw:1,es:.019,blink:1})};","smile:.1,straw:0,noeyes:1,es:.019,blink:1})};")
open(p,'w').write(s);print('p190 ok',len(s))
