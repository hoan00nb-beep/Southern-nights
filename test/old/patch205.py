# v1.23 (Noah, 30 Dec)
# 1. 06:29 voice: "the eyes are like doubled over and flickering, and like you can see two sets of eyes." / "That's on like everybody."
#    The five townsfolk built in Blender came with a black dot modelled into each eye, and the game was putting its own dot (the one that
#    blinks and follows you) on top, lower down and floating off the face. The modelled dots go; the game's dot sits where they were.
# 2. 07:06-07:21 voice: Oscar's ending, right before he cuts his hand: "LeBeaux is dead." / "You can call me Oscar LaRoux."
#    and "Oscar's name should be spelled Eaux" (confirmed: old name LeBeaux, new name LaRoux). The game had "Laboux".
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- 1. eyes ---
rep("const dec=q=>{const b=Uint8Array.from(atob(q.d),c=>c.charCodeAt(0)),nv=q.nv;let p=0;","const dec=(q,nodot)=>{const b=Uint8Array.from(atob(q.d),c=>c.charCodeAt(0)),nv=q.nv;let p=0;")
def rep_after(anchor,a,b):
    global s
    i=s.index(anchor);j=s.index(a,i);assert j-i<3000,(j-i);s=s[:j]+b+s[j+len(a):]
rep_after("const BMX=(()=>","K=u8(nv*3),I=new Uint16Array(b.buffer.slice(p,p+2*q.ni));p+=2*q.ni;",
    "K=u8(nv*3),I0=new Uint16Array(b.buffer.slice(p,p+2*q.ni));p+=2*q.ni;\n/* a head's ear piece can carry a black dot for an eye: leave those triangles out, the game draws the eyes itself */const blk=i=>K[3*i]+K[3*i+1]+K[3*i+2]<60,I=nodot?Uint16Array.from((()=>{const o=[];for(let t=0;t<I0.length;t+=3)if(!(blk(I0[t])&&blk(I0[t+1])&&blk(I0[t+2])))o.push(I0[t],I0[t+1],I0[t+2]);return o})()):I0;")
rep_after("const BMX=(()=>","const m={a,nv,n:q.ni,b:gl.createBuffer(),i:gl.createBuffer()};","const m={a,nv,n:I.length,b:gl.createBuffer(),i:gl.createBuffer()};")
rep("for(const n in D.m)M[n]=dec(D.m[n]);const d=D.d;","for(const n in D.m)M[n]=dec(D.m[n],/^h[LR]_white$/.test(n));const d=D.d;o.eye=BEYE[key]||null;")
rep("const mk=(key,D)=>{const M={},o={c:D.c,m:M,k:key},","/* where each Blender head's eye sits: across, up, and the face's surface there (measured off the head) */const BEYE={tully:[.0412,.0246,.0989],abel:[.043,.0245,.0988],pell:[.0412,.0242,.0965],cobb:[.0466,.0244,.108],oscar:[.0444,.0243,.108]};\nconst mk=(key,D)=>{const M={},o={c:D.c,m:M,k:key},")
rep("for(const q of[-1,1]){const ex=f.rx*.365+q*gx,ey=(p.specs?f.eyes[0][1]-.003:.012)+gy,z=f.rz*sqrt(max(.1,1-(ex/f.rx)**2-(ey/f.ry)**2)),M=mul(hd,T(q*ex,ey,z),",
    "const be=BMON&&!p.wolf&&!p.drape&&p._bm&&p._bm.head&&p.f===p._bf?p._bm.eye:null;/* a Blender head: the dot goes in its own eye socket */\nfor(const q of[-1,1]){const ex=(be?be[0]:f.rx*.365)+q*gx,ey=(be?be[1]:p.specs?f.eyes[0][1]-.003:.012)+gy,z=be?be[2]+.004:f.rz*sqrt(max(.1,1-(ex/f.rx)**2-(ey/f.ry)**2)),M=mul(hd,T(q*ex,ey,z),")
# --- 2. Oscar ---
rep("osc.rt=lerp(1,.1,t);osc.hp=.25*t});await wait(.4);\n/* a small cut, and then what he scraped up in the graveyard goes back in */",
    "osc.rt=lerp(1,.1,t);osc.hp=.25*t});await wait(.4);\n/* Noah's lines: the old name dies before the blade comes down */await O('LeBeaux is dead.');await wait(.5);await O('You can call me Oscar LaRoux.');await wait(.5);\n/* a small cut, and then what he scraped up in the graveyard goes back in */")
assert s.count('Laboux')==20,s.count('Laboux');s=s.replace('Laboux','LeBeaux')
rep('>Version 1.22</span>','>Version 1.23</span>')
open(p,'w').write(s);print('p205 ok',len(s))
