# HELD (big thing, not live): the woman in the water, VERSION B = Ultra's "Rosie (Mermaid)" sculpt itself, cut down for PS1 (the one model where his geometry is allowed in: Noah, 29 Dec).
# 198,669 triangles -> 7,024, three shades of red painted from the hollows of the sculpt. In the game only when the page address ends in #siren=b. She rises, turns and sinks as one piece: no moving face, hair or arms yet.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
J=open('/home/claude/bm/bm_sirenb.json').read();json.loads(J)
rep("const BMX=(()=>{","BMP.sirenb="+J+";\nconst SIRV=(location.hash.match(/siren=(\\w)/)||[])[1]||'';\nconst BMX=(()=>{")
rep("SK=sb?[.55,.64,.55]:[.62,.72,.62],HR=[.25,.29,.18],","SK=sb?[.55,.64,.55]:[.62,.72,.62],HR=[.25,.29,.18],RB=SIRV==='b'&&BMON?(BMX.prop('sirenb').part('t',q.oy==null&&!(m>1)?mul(T(q.x,lerp(-.8,1.9,sirY(min(q.k,1)))+(q.k>.05?.01*sin(tm*1.7):0),q.z),RY(q.yaw+(q.k>.05?.05*sin(tm*.6):0)),Sc(1.5)):M,ONE,0,.1),1):0,")
rep("/* the rest of her goes behind her face */\nconst B=mul(M,T(0,-.86,-.05),RX(.1))","/* the rest of her goes behind her face */\nif(RB)return;const B=mul(M,T(0,-.86,-.05),RX(.1))")
open(p,'w').write(s);print('p191 ok',len(s))
