# v1.11 (Noah, 29 Dec: "You can keep going."): the saloon piano, the Swallow's street front, the woman in the water's body and the cat's head,
# the Blender models, in place of the old ones. She keeps the game's face, eyes, ear fins, moving hair and hands; the cat keeps its walk, tail, eyes and mouth.
# Same spots, same collision. The windows and lamps give off light, so glowing parts are drawn with the town's own window light.
import json
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
D={k:json.load(open('/home/claude/bm/bm_%s.json'%k)) for k in('piano','saloon','siren','cat')}
rep("/* ---- the judge as he was modelled in Blender, the low version. Measured parts hung on the same bones everybody else has ---- */","".join("BMP.%s=%s;\n"%(k,json.dumps(v,separators=(',',':'))) for k,v in D.items())+"/* ---- the judge as he was modelled in Blender, the low version. Measured parts hung on the same bones everybody else has ---- */")
# a part that gives off light is drawn bright, with whatever tint the light has just now
rep("each=(L,X,tn)=>{for(const[m,t]of L)draw(M[m],T_(t),X,tn)};","each=(L,X,tn,gl_,em)=>{for(const[m,t,e]of L)e?draw(M[m],T_(t),X,gl_||ONE,.92):draw(M[m],T_(t),X,tn,em||0)};")
rep("o.torso=(t,tn)=>each(d.t,t,tn);","o.torso=(t,tn)=>each(d.t,t,tn);/* any named group of parts, or a list of them */o.d=d;o.part=(g,X,tn,gl_,em)=>each(typeof g==='string'?d[g]||[]:g,X,tn||ONE,gl_,em);")
rep("return{of,ALL}})();","/* things that stand still: the piano, the Swallow */const prop=k=>ALL[k]||(ALL[k]=mk(k,BMP[k]));\nreturn{of,ALL,prop}})();")
# the piano
rep("md(G,'piano',6.6,0,6.52,PIA,{k:[.5,.37,.33],kp:[.85,.78,.66]});","BMON||md(G,'piano',6.6,0,6.52,PIA,{k:[.5,.37,.33],kp:[.85,.78,.66]});")
rep("for(const[t,m]of SC.sal.g)draw(m,t);for(const c of candles){","for(const[t,m]of SC.sal.g)draw(m,t);if(BMON)BMX.prop('piano').part('t',mul(T(6.6,0,6.52),RY(PIA)),ONE,[1,.9,.7]);for(const c of candles){")
# the Swallow from the street
rep("at(T(0,0,-14),()=>sign('sgS',0,4.9,.1,8.6,1.6));bld(0,-14,0,14,4.7,S1,{door:'bat',win:[-4.6,-2.6,2.6,4.6],posts:6,ff:2.2});","if(!BMON){at(T(0,0,-14),()=>sign('sgS',0,4.9,.1,8.6,1.6));bld(0,-14,0,14,4.7,S1,{door:'bat',win:[-4.6,-2.6,2.6,4.6],posts:6,ff:2.2})}")
rep(":draw(m,t);if(cam.z>-",":draw(m,t);if(BMON)BMX.prop('saloon').part('t',T(0,0,-14),ONE,[wl,wl,wl]);if(cam.z>-")
rep("None of those models is in the game.</p>","None of those models is in the game.</p><p>The saloon piano and the Swallow\u2019s street front were modelled the same way. Their layouts were measured from \u201cSaloon - Piano\u201d by Adrian H. and \u201cSaloon\u201d by ThymKruijt, on Sketchfab. None of those models is in the game.</p>")

# ---- the woman in the water ----
rep("function sirenDraw(q){const f=FC.sir,m=q.m,","function sirenDraw(q){const sb=BMON?BMX.prop('siren'):null,f=FC.sir,m=q.m,")
rep("hd=mul(M,RX(q.hp),RZ(q.hr),Sc(1.12)),SK=[.62,.72,.62],HR=[.25,.29,.18];","hd=mul(M,RX(q.hp),RZ(q.hr),Sc(1.12)),SK=sb?[.55,.64,.55]:[.62,.72,.62],HR=[.25,.29,.18],\n/* her modelled arms: each piece laid along its bone and stretched to the reach */arm2=(s,sh,el,hn)=>{const n=s>0?'L':'R',d1=sub(el,sh),d2=sub(hn,el);sb.part(sb.d.S[n],mul(alignM(sh,d1),Sc(1,(hypot(...d1)||.01)/.31,1)));draw(MS.ball,'bm_siren_skin',mul(T(...el),Sc(.04)),ONE);sb.part(sb.d.E[n],mul(alignM(el,d2),Sc(1,(hypot(...d2)||.01)/.33,1)))};")
rep("if(m>1){limbD(xf(hd,[0,-.09,-.05]),X(0,.5,-.02),.05,SK,'scale');","if(m>1){if(sb){sb.part('t',B);sb.part('tail',B)}else{limbD(xf(hd,[0,-.09,-.05]),X(0,.5,-.02),.05,SK,'scale');")
rep("Sc(2.6)),[.3,.4,.3]);gl.clear(gl.DEPTH_BUFFER_BIT)}","Sc(2.6)),[.3,.4,.3])}gl.clear(gl.DEPTH_BUFFER_BIT)}")
rep("if(sz>1)limbD(xf(hd,[0,-.1,-.03]),xf(M,[0,-.7,-.06]),.1,SK,'scale',.14),","if(sz>1&&sb)sb.part('t',mul(M,T(0,-.86,-.05),RX(.1)),ONE,0,.12);else{if(sz>1)limbD(xf(hd,[0,-.1,-.03]),xf(M,[0,-.7,-.06]),.1,SK,'scale',.14),")
rep("draw(MS.ball,'scale',mul(T(...b),Sc(.125)),SK,.12)}if(f.m._k!==","draw(MS.ball,'scale',mul(T(...b),Sc(.125)),SK,.12)}}if(f.m._k!==")
rep("limbD(sh,el,.044,SK,'scale');draw(MS.ball,'scale',mul(T(...el),Sc(.043)),SK);limbD(el,hn,.034,SK,'scale');draw(finM,'white',mul(alignM(el,sub(hn,el)),T(s*.02,-.1,0),RZ(s<0?PI:0),Sc(.8)),[.36,.46,.36]);",
    "if(sb)arm2(s,sh,el,hn);else{limbD(sh,el,.044,SK,'scale');draw(MS.ball,'scale',mul(T(...el),Sc(.043)),SK);limbD(el,hn,.034,SK,'scale');draw(finM,'white',mul(alignM(el,sub(hn,el)),T(s*.02,-.1,0),RZ(s<0?PI:0),Sc(.8)),[.36,.46,.36])}")
rep("limbD(sh,el,.044,SK,'scale');limbD(el,hn,.034,SK,'scale');draw(finM,'white',mul(alignM(el,sub(hn,el)),T(s*.02,-.1,0),RZ(s<0?PI:0),Sc(.8)),[.36,.46,.36]);",
    "if(sb)arm2(s,sh,el,hn);else{limbD(sh,el,.044,SK,'scale');limbD(el,hn,.034,SK,'scale');draw(finM,'white',mul(alignM(el,sub(hn,el)),T(s*.02,-.1,0),RZ(s<0?PI:0),Sc(.8)),[.36,.46,.36])}")
# ---- the cat ----
i=s.index("function catDraw(){");j=s.index("async function catTalk()");c=s[i:j];n0=c.count("'fur'");assert n0>=8 and c.count("FURK")>=8,(n0,c.count("FURK"))
c=c.replace("'fur'","FT").replace("FURK","FK")
def crep(a,b):
    global c
    assert c.count(a)==1,(c.count(a),a[:80]);c=c.replace(a,b)
crep("function catDraw(){const c=CAT,","function catDraw(){const cb=BMON?BMX.prop('cat'):null,FT=cb?'bm_cat_fur':'fur',FK=cb?ONE:FURK,c=CAT,")
crep("draw(MS.ball,FT,mul(H,Sc(.066,.058,.062)),FK,.03);draw(MS.ball,FT,mul(H,T(0,-.018,.047),Sc(.029,.021,.026)),FK.map(v=>v*1.25),.03);draw(MS.ball,'white',mul(H,T(0,-.007,.073),Sc(.0065,.0045,.004)),[.4,.2,.2]);",
     "if(cb)cb.part('h',H,ONE,0,.03);else{draw(MS.ball,FT,mul(H,Sc(.066,.058,.062)),FK,.03);draw(MS.ball,FT,mul(H,T(0,-.018,.047),Sc(.029,.021,.026)),FK.map(v=>v*1.25),.03);draw(MS.ball,'white',mul(H,T(0,-.007,.073),Sc(.0065,.0045,.004)),[.4,.2,.2])}")
crep("draw(EARM,FT,mul(H,T(e*.037,.038,-.005),RZ(-e*.28),RY(PI/4),Sc(.045,.058,.03)),FK,.03);","if(!cb)draw(EARM,FT,mul(H,T(e*.037,.038,-.005),RZ(-e*.28),RY(PI/4),Sc(.045,.058,.03)),FK,.03);")
s=s[:i]+c+s[j:]
rep("Their layouts were measured from \u201cSaloon - Piano\u201d by Adrian H. and \u201cSaloon\u201d by ThymKruijt, on Sketchfab. None of those models is in the game.</p>",
    "So were the body of the woman in the water and the cat\u2019s head. Their proportions were checked against \u201cSaloon\u201d by ThymKruijt, \u201cSaloon - Piano\u201d by Adrian H. (the same piano is also posted there by Mighty Mannan and by tech.service.allwe), \u201cRosie (Mermaid)\u201d by Ultra and \u201cCat [Murdered: Soul Suspect]\u201d by mark2580, on Sketchfab. None of those models is in the game.</p>")
open(p,'w').write(s);print('p158 ok',len(s))
