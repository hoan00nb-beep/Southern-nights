# v104: the bedside table is a real nightstand with a drawer that opens and shuts for the journal (Noah)
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the table itself: four legs, a top, a shelf, and a hole where the drawer goes
rep("w.box(-1.1,0,-2.7,.45,.6,.45,[.32,.19,.13],1);",
"{const k=[.34,.2,.14],kd=[.2,.115,.08],x=-1.1,z=-2.7;for(const a of[-1,1])for(const b of[-1,1])w.box(x+a*.2,0,z+b*.2,.05,.56,.05,k,1);w.box(x,.56,z,.5,.04,.5,k,1);for(const a of[-1,1])w.box(x+a*.205,.16,z,.02,.4,.36,kd,1);w.box(x,.16,z-.205,.39,.4,.02,kd,1);w.box(x,.16,z,.4,.025,.4,k,1);w.box(x,.365,z+.2,.36,.03,.035,k,1)}")
# the drawer, drawn every frame so it can slide
rep("if(scn==='my'){draw(curt,",
"if(scn==='my'){{const x=-1.1,z=-2.7,o=DRW*.25,k=[.4,.245,.17],kd=[.24,.14,.1];draw(MS.cube,'wood',mul(T(x,.4,z+.212+o),Sc(.37,.155,.026)),k);draw(MS.ball,'white',mul(T(x,.478,z+.236+o),Sc(.017)),[.8,.66,.32],.12);if(DRW>.01){draw(MS.cube,'wood',mul(T(x,.405,z+.02+o),Sc(.33,.012,.37)),kd);for(const a of[-1,1])draw(MS.cube,'wood',mul(T(x+a*.165,.405,z+.02+o),Sc(.012,.11,.37)),kd);draw(MS.cube,'wood',mul(T(x,.405,z-.16+o),Sc(.33,.11,.012)),kd)}const bk=(M)=>{draw(MS.cube,'white',mul(M,Sc(.125,.024,.175)),[.2,.075,.055]);draw(MS.cube,'white',mul(M,T(.004,.003,0),Sc(.12,.018,.165)),[.78,.74,.62])};if(DJT)bk(mul(T(x+.14,.6,z+.13),RY(.25)));else if(DRW>.01&&(S.dy||S.slept))bk(mul(T(x-.02,.418,z+.06+o),RY(-.12)))}draw(curt,")
rep("async function diary(){", "let DRW=0,DJT=0;const drw=async to=>{const a=DRW;A.s('wood1',.3,to?1.3:1.05);await tween(.38,k=>DRW=lerp(a,to,k))};\nasync function diary(){")
rep("if(!S.slept){A.s('wood1',.3,1.3);await wait(.5);for(let i=0;i<7;i++)","if(!S.slept){DJT=1;await wait(.5);for(let i=0;i<7;i++)")
rep("await say('','I write a little till my eyes get heavy. Then I shut it in the drawer.');await back(.5);","await say('','I write a little till my eyes get heavy. Then I shut it in the drawer.');await drw(1);await wait(.15);DJT=0;await wait(.4);await drw(0);await wait(.2);await back(.5);")
rep("A.s('wood1',.3,1.3);await wait(.4);await say('','Nothing worth reading again\\u2026');for(const l of DIARY)await say('','\"'+l+'\"');await back(.5);cut(0)}","await drw(1);await wait(.3);DJT=1;await wait(.3);await say('','Nothing worth reading again\\u2026');for(const l of DIARY)await say('','\"'+l+'\"');DJT=0;await wait(.3);await drw(0);await back(.5);cut(0)}")
rep("const c={x:-.55,y:1.5,z:-1.75};await camTo(.8,{...c,...aim(c,[-1.15,.72,-2.9]),fov:48});","const c={x:-.5,y:1.42,z:-1.7};await camTo(.8,{...c,...aim(c,[-1.1,.36,-2.52]),fov:46});")
open(p,'w').write(s);print('p149 ok')
