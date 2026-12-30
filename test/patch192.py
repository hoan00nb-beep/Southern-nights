# HELD (big thing, not live): the woman in the water, VERSION A = our own siren rebuilt toward Rosie's design and our concept (blend/siren_a.py, refs/blue/siren_A_blueprint.md):
# bare ribs, breastbone, collar bones, a chain with a drowned man's watch, ring and key, gator scutes, a ring of tendrils below the waist, and on her head a lily pad and a catfish's barbels.
# In the game only when the page address ends in #siren=a. Her face, eyes, ear fins, moving hair and hands stay the game's own.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
J=open('/home/claude/bm/bm_sirena.json').read();json.loads(J)
rep("const BMX=(()=>{","BMP.sirena="+J+";\nconst BMX=(()=>{")
rep("function sirenDraw(q){const sb=BMON?BMX.prop('siren'):null,","function sirenDraw(q){const sb=BMON?BMX.prop(SIRV==='a'?'sirena':'siren'):null,")
rep("draw(MS.ball,'bm_siren_skin',mul(T(...el),Sc(.04)),ONE)","draw(MS.ball,SIRV==='a'?'bm_sirena_skin':'bm_siren_skin',mul(T(...el),Sc(.04)),ONE)")
rep("/* the rest of her goes behind her face */\nif(RB)return;","/* the rest of her goes behind her face */\nif(RB)return;if(SIRV==='a'&&sb&&sb.d.crown)sb.part('crown',mul(M,RX(q.hp),RZ(q.hr),T(0,-.86,0)),ONE,0,.1);")
open(p,'w').write(s);print('p192 ok',len(s))
