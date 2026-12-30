p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# the fight's in the wine cellar now, and he's standing in front of the stairs
r("&&(S.ev===5||S.ev===6)&&pl.z<-8.85)","&&(S.ev===5||S.ev===6)&&pl.z<-2.2)")
r("&&PE.cor","&&PE.cor",s.count("&&PE.cor"))
r("if(S.ev>=7)laidOut()};","if(S.ev>=5)PE.cor.hide=1;if(S.ev>=7)laidOut()};")
r("l:()=>'Talk to him',f:celTalk}","l:()=>'Talk to him',on:()=>!PE.cor.hide,f:celTalk}")
r("ev:6},()=>go('cel',0,-3.6,PI)]","ev:6},()=>go('cel',0,1.6,PI)]")
r("'It\\'s too quiet back there.'","'It\\'s too quiet down here.'")
# where they end up
r("x:-1.02,z:-8.2,y:-.4","x:-1.45,z:2.8,y:-.4")
r("tash:1,hat:null,x:-.5,z:-9.3,","tash:1,hat:null,x:-.9,z:-2.2,")
r("[[-1.0,-8.5,.4,.33],[.42,-9.22,.36,.42]]","[[-1.43,2.5,.4,.33],[.02,-2.12,.36,.42]]")
r("T(1.2,.02,-8.72)","T(.8,.02,-1.62)")
r("{x:-1,z:-8.3,y:.6,r:1.5,l:()=>'Look at the deputy'","{x:-1.43,z:2.6,y:.6,r:1.5,l:()=>'Look at the deputy'")
r("{x:.6,z:-9.3,y:.2,r:1.5,l:()=>'Look at the doctor'","{x:.2,z:-2.2,y:.2,r:1.5,l:()=>'Look at the doctor'")
r("S.sg===3?[-.1,2.05,-9.6,4.6,1.5,1.15,.82]:[S.sg===2?-.9:.2,1.9,-8.9,4,1.25,.95,.68]","S.sg===3?[1.3,2.05,-.2,4.6,1.2,.92,.66]:S.sg===2?[-1.3,1.9,1.7,4,1.25,.95,.68]:[kell.x+.5,1.9,kell.z-1,4,1,.76,.54]")
# he's behind you
r("x:0,z:-7.92,y:0,yaw:PI,pose:'stand',lean:.2","x:0,z:1.5,y:0,yaw:PI,pose:'stand',lean:.12")
r("await camTo(.7,{x:-.1,z:-9.3,y:1.6,yaw:PI,pitch:-.16,fov:56})","await camTo(.9,{x:-.1,z:-2.75,y:1.6,yaw:PI,pitch:-.05,fov:56})")
r("fov:F(54)});A.t(1180","fov:F(44)});A.t(1180")
i=s.index("/* he walks you away from the door */");j=s.index("await tween(.7,t=>{p.lean=.2+.12*t;p.hr=.08*t;")
s=s[:i]+"""/* he doesn't get out of the way. He takes one step at a time */
await walkP(p,[[0,.95]],.7,track(p,.17));await q('What\\'s the judge want with you?');await walkP(p,[[0,.3]],.6,track(p,.2));p.yaw=atan2(cam.x-p.x,cam.z-p.z);
"""+s[j:]
r("p.lean=.2+.12*t;p.hr=.08*t;track(p,.2)()","p.lean=.12+.2*t;p.hr=.08*t;track(p,.2)()")
r("atan2(p.x,p.z+7.88)","atan2(p.x,p.z-2.15)")
r("x:0,y:0,z:-7.88,yaw:a0","x:.05,y:.16,z:2.15,yaw:a0")
r("const C={x:1.24,y:1.72,z:-9.8};Object.assign(cam,{...C,...aim(C,[.16,1.42,-8.2]),fov:F(50)","const C={x:-1.25,y:1.68,z:-1.45};Object.assign(cam,{...C,...aim(C,[.0,1.42,1.2]),fov:F(50)")
# side on, down the length of the room
r("DX=tall?-1.22:-1.55,PX=tall?1.08:1.4,dz=-8.5,pz0=-9.0;","DZ=tall?.98:1.3,PZ=tall?-1.32:-1.65,cx=-.05;")
r("{x:DX,z:dz,yaw:atan2(PX-DX,pz0-dz),aR:AIM","{x:cx,y:0,z:DZ,yaw:PI,aR:AIM")
r("x:PX,z:pz0,hy:0,lean:.2,aR:co});{const e=atan2(DX-PX,dz-pz0),C={x:tall?-.4:-.72,y:1.72,z:-11.62};","x:cx,z:PZ,hy:0,lean:.2,aR:co});{const e=0,C={x:2.95,y:1.62,z:-.35};")
r("aim(C,[-.08,1.36,-8.75]),fov:tall?88:51","aim(C,[cx,1.34,-.17]),fov:tall?88:52")
r("D.x=DX-.16*t;p.x=PX+.14*t;","D.z=DZ+.16*t;p.z=PZ-.14*t;")
r("const C={x:.3,y:1.74,z:-7.15};Object.assign(cam,{...C,...aim(C,[.2,1.02,-9.2])","const C={x:-.1,y:1.74,z:.15};Object.assign(cam,{...C,...aim(C,[-.2,1.02,-2.1])")
r("p.x=lerp(px,-.5,t);p.z=lerp(pz,-9.3,t);","p.x=lerp(px,-.9,t);p.z=lerp(pz,-2.2,t);")
r("const C={x:.62,y:1.5,z:-8.3};await camTo(1.3,{...C,...aim(C,[.72,.15,-9.3])","const C={x:.22,y:1.5,z:-1.2};await camTo(1.3,{...C,...aim(C,[.32,.15,-2.2])")
r("const C={x:-.55,y:1.3,z:-9.95};await camTo(1.5,{...C,...aim(C,[-1.0,.5,-8.35])","{const C0={x:-.55,y:1.5,z:.35};Object.assign(cam,{...C0,...aim(C0,[-1.43,.5,2.65]),fov:F(50)})}const C={x:-.98,y:1.3,z:1.05};await camTo(1.5,{...C,...aim(C,[-1.43,.5,2.65])")
r("const C={x:-.72,y:.98,z:-9.42},h=headPos(D)","const C={x:-1.15,y:.98,z:1.58},h=headPos(D)")
r("{x:.2,z:-8.45,yaw:PI-.35,pitch:-.62}","{x:-.2,z:-1.35,yaw:PI-.35,pitch:-.62}")
r("{x:.2,z:-8.45,y:1.62,yaw:PI-.35","{x:-.2,z:-1.35,y:1.62,yaw:PI-.35")
r("/* ============ down in his office ============ */","/* ============ down in the wine cellar ============ */")
open(p,'w').write(s)
