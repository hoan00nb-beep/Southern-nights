# HELD (big thing, not live): new bodies for the man in the cabin and for Crimson Jack, built in Blender from their blueprint (refs/blue/cabin_and_jack_blueprint.md, blend/cabjack.py).
# Their heads stay the ones the game draws now (the wrapped head and its unwrapping; Jack's face, eyes and top hat). They are one person in the game, so the body is picked by p.bmk, like the doctor and Mr. Sly.
# Man in the cabin: striped nightshirt with old blood and sewn tears, legs and feet wound in bandage, wraps at the wrists, a scrap of paper on a string, a pencil stub.
# Crimson Jack: cut-away red tailcoat with pointed shoulders, black lapels, a high collar, a big bow tie, studs, gold buttons, a red stripe down the trousers. The moving coat tails are the game's, as now.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
for k in('cab','jack'):
    J=open('/home/claude/bm/bm_%s.json'%k).read();json.loads(J);rep("const BMX=(()=>{","BMP.%s=%s;\nconst BMX=(()=>{"%(k,J))
rep("const real=mkP({...BPX('cabin',FC.blank),name:'Man in the cabin',","const real=mkP({...BPX('cabin',FC.blank),two:1,bmk:'cab',name:'Man in the cabin',")
rep("REAL0={bp:BLUE.cabin,limb:1,","REAL0={bp:BLUE.cabin,bmk:'cab',limb:1,")
rep("...BPX('jack',FC.rip),yaw:-2.42,","...BPX('jack',FC.rip),bmk:'jack',yaw:-2.42,")
open(p,'w').write(s);print('p198 ok',len(s))
