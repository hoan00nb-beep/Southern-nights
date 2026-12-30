# HELD (big thing, not live): item 11, the cat. Same moving points as before (walk, sit, head, tail), but shaped pieces hang on them now instead of sticks and balls:
# a body with a deep chest, tucked belly, shoulder blades, hip bones and a chest ruff; forelegs with elbows; hind legs with knees and hocks; haunches when it sits; paws with toes. Eyes 1.3x and yellower.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
J=open('/home/claude/bm/bm_cat2.json').read();json.loads(J)
rep("const BMX=(()=>{","BMP.cat2="+J+";\nconst BMX=(()=>{")
rep("function catDraw(){const cb=BMON?BMX.prop('cat'):null,","function catDraw(){const c2=BMON?BMX.prop('cat2'):null,cb=BMON?BMX.prop('cat'):null,")
B0="L([hip[0],hip[1]+.015,hip[2]-.05],[ch[0],ch[1],ch[2]+.04],.078);draw(MS.ball,FT,mul(M,T(...hip),Sc(lerp(.058,.074,k),lerp(.062,.088,k),.078)),FK,.03);draw(MS.ball,FT,mul(M,T(...ch),Sc(.055,.066,.062)),FK,.03);"
rep(B0,"const LAT=[M[0],M[1],M[2]];if(c2){const a=X([hip[0],hip[1]+.015,hip[2]-.075]),d=sub(X([ch[0],ch[1],ch[2]+.06]),a);c2.part('body',mul(alignM(a,d,LAT),Sc(1+.2*k,hypot(...d)/.36,1+.16*k)),ONE,0,.03)}else{"+B0+"}")
F0="L([e*.036,ch[1]-.03,ch[2]+.01],[e*.034,.012+.035*max(0,f),ch[2]+lerp(.02,.045,k)+.075*sn(e>0?PI/2:-PI/2)*w],.021);draw(MS.ball,FT,mul(M,T(e*.034,.014+.035*max(0,f),ch[2]+lerp(.032,.058,k)+.075*sn(e>0?PI/2:-PI/2)*w),Sc(.02,.014,.028)),FK,.03);"
rep(F0,"if(c2){const a=X([e*.036,ch[1]-.02,ch[2]+.01]),P=[e*.034,.014+.035*max(0,f),ch[2]+lerp(.02,.045,k)+.075*sn(e>0?PI/2:-PI/2)*w],d=sub(X(P),a);c2.part('fore',mul(alignM(a,d,LAT),Sc(1,hypot(...d)/.19,1)),ONE,0,.03);c2.part('paw',mul(M,T(P[0],P[1],P[2]+.012)),ONE,0,.03)}else{"+F0+"}")
H0="if(k<.6)L([e*.04,hip[1]-.01,hip[2]],[e*.04,.012+.035*max(0,b),hip[2]-.02+.075*sin(c.ph+(e>0?PI*1.1:PI*2.1))*w],.026);else{draw(MS.ball,FT,mul(M,T(e*.066,.062,hip[2]+.035),Sc(.032,.058,.068)),FK,.03);draw(MS.ball,FT,mul(M,T(e*.062,.016,hip[2]+.12),Sc(.02,.015,.045)),FK,.03)}"
rep(H0,"if(c2){if(k<.6){const a=X([e*.04,hip[1],hip[2]]),P=[e*.04,.014+.035*max(0,b),hip[2]-.02+.075*sin(c.ph+(e>0?PI*1.1:PI*2.1))*w],d=sub(X(P),a);c2.part('hind',mul(alignM(a,d,LAT),Sc(1,hypot(...d)/.19,1)),ONE,0,.03);c2.part('paw',mul(M,T(P[0],P[1],P[2]+.012)),ONE,0,.03)}else{c2.part('haunch',mul(M,T(e*.066,.066,hip[2]+.035)),ONE,0,.03);c2.part('paw',mul(M,T(e*.062,.016,hip[2]+.135)),ONE,0,.03)}}else "+H0)
rep("draw(MS.ball,'white',mul(H,T(e*.026,.009,.052),Sc(.0125,.0115,.007)),[.72,.78,.26],.85);draw(MS.cube,'white',mul(H,T(e*.027,.009,.0605),Sc(.0036,.018,.003)),[.02,.02,.02],1)",
    "draw(MS.ball,'white',mul(H,T(e*.026,.009,.052),c2?Sc(.0165,.0152,.008):Sc(.0125,.0115,.007)),c2?[.95,.8,.2]:[.72,.78,.26],.85);draw(MS.cube,'white',mul(H,T(e*.027,.009,c2?.0618:.0605),c2?Sc(.0044,.023,.003):Sc(.0036,.018,.003)),[.02,.02,.02],1)")
open(p,'w').write(s);print('p194 ok',len(s))
