# HELD (big thing, not live): Mr. Sly's new model, built in Blender from his blueprint (refs/blue/sly_blueprint.md, blend/sly.py) on the same kit as the other men.
# An anvil in a pinstripe coat: fur across the shoulders, a bowler a size too small, everything from the brow up in the dark with two small red points in it, an underbite with one gold tooth.
# His shoulder joints go from 22.7 to 29 inches apart. Everything he does (sit at the table, the dice, the gun, the tell) runs on the same skeleton.
# The doctor and Mr. Sly are one person in the game, so the model is looked up again when his name changes. When he dies and shrinks back, the drawn body takes over, as now.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
J=open('/home/claude/bm/bm_sly.json').read();json.loads(J)
rep("const BMX=(()=>{","BMP.sly="+J+";\nconst BMX=(()=>{")
rep("const WHO={'Little man':'hez',","const WHO={'Mr. Sly':'sly','Little man':'hez',")
rep("const of=p=>{if(p._bm===undefined){const k=WHO[p.name];","const of=p=>{if(p.nobm)return null;if(p._bm===undefined||p.two&&p._bn!==p.name){p._bn=p.name;const k=WHO[p.name];")
rep("const kell=mkP({name:GOOD,","const kell=mkP({two:1,name:GOOD,")
rep('"joints":{"hip":40.29,"shoulders":22.67,"head":15.52,"sleeve":6.3},"paint":{"coat":"#4d162b","pants":"#332e2b","shirt":"#b88029","hatc":"#dbc28c"},"wear":[["kerch","#dbcca8"],["chain","#f2bd52"],["cigar","#4d2b17"]]',
    '"joints":{"hip":40.29,"shoulders":29.0,"head":15.52,"sleeve":6.3},"paint":{"coat":"#15141c","pants":"#17161d","shirt":"#e3dccb","hatc":"#0e0d10"},"wear":[["cigar","#4d2b17"]]')
# his eyes: two small red points. No side tufts. And all of that undone when he is the doctor, or dead and shrunk
rep("SLYS=BPX('sly',KF[1]);","SLYS={...BPX('sly',KF[1]),es:.0095,eb:1,eem:.9,iris:null,tuft:0,nobm:0,redpt:1},DOCEYE={redpt:0,eb:0,eem:.4,iris:[.42,.52,.5],tuft:1,nobm:0};")
rep("...(S.cutr&&S.el<3?DOCB:DOCS),name:GOOD,f:KF[0],tash:1,","...(S.cutr&&S.el<3?DOCB:DOCS),...DOCEYE,name:GOOD,f:KF[0],tash:1,")
rep("ribbon:0,htilt:.2,es:.0165,specs:0,","ribbon:0,htilt:.2,es:.0095,specs:0,")
rep("Object.assign(p,{f:KF[0],tash:1,sk:null})","Object.assign(p,{f:KF[0],tash:1,sk:null,...DOCEYE,es:.0165,nobm:1})")
rep("function laidOut(){Object.assign(kell,{J:null,...SLYS,h:1.0,w:1.24,limb:1.34,hs:.9,hsz:.62,name:BAD,f:KF[0],tash:1,hat:null,","function laidOut(){Object.assign(kell,{J:null,...SLYS,...DOCEYE,es:.0165,nobm:1,h:1.0,w:1.24,limb:1.34,hs:.9,hsz:.62,name:BAD,f:KF[0],tash:1,hat:null,")
rep("if(EYES&&!p.noeyes&&p.f!==FC.raw)for(const e of jw?[]:p.f.eyes)","if((EYES||p.redpt)&&!p.noeyes&&p.f!==FC.raw)for(const e of jw?[]:p.f.eyes)")   # nobody else in Mercy has eyes you can see; his are the two red points
rep("if(p.round)dr(MS.ball,'white',mul(hd,T(e[0],e[1]+es*.62,e[2]-es*.12)","if(p.round&&!p.redpt)dr(MS.ball,'white',mul(hd,T(e[0],e[1]+es*.62,e[2]-es*.12)")
# his hat on the cellar floor after he is dead: the bowler now
rep("draw(MS.hat,'cloth',mul(T(.5,.02,-4.1),RY(.8),RZ(.1)),SHAT)","{const hb=BMON&&BMX.prop('sly');if(hb)hb.part('hat',mul(T(.5,.02,-4.1),RY(.8),RZ(.1),T(0,-.111,0)),ONE);else draw(MS.hat,'cloth',mul(T(.5,.02,-4.1),RY(.8),RZ(.1)),SHAT)}")
# the red points sit on the new head's brow, which stands further forward than the old one
rep("SLYS={...BPX('sly',KF[1]),","KF[1].eyes=KF[1].eyes.map(e=>[e[0]*1.2,e[1]+.004,e[2]+EYZ]);const SLYS={...BPX('sly',KF[1]),")
rep("const DOCS=BPX('doctor',KF[0]),DOCB=BPX('doctor2',KF[0]),KF[1].eyes=","const EYZ=.06,DOCS=BPX('doctor',KF[0]),DOCB=BPX('doctor2',KF[0]);KF[1].eyes=")
open(p,'w').write(s);print('p196 ok',len(s))
