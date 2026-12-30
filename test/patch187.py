# TONIGHT item 23 (the ankles): the Judge's long shoes rolled 41 degrees at every push-off, the same as everybody's short ones. Dragged behind him at ground level you looked straight at the whole sole, and the foot seemed to hang off the leg. His feet roll less than half as far now, and the ankle rises to match so the toe still stays on the ground.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const stepAt=(q,w)=>{const S=.83*sin(GA),u=((q/PI-.5)%2+2)%2;let f,y,t;if(u<1){f=S*(1-2*u);t=u<.16?-.34*(1-u/.16):u>.56?.72*((u-.56)/.44)**1.5:0;y=t>0?.15*sin(t):.055*sin(-t);f+=t>0?.15*(1-cos(t)):0}else{const v=u-1,e=v*v*(3-2*v)*.55+v*.45;f=S*(2*e-1)+.036*(1-v)**3;t=v<.42?.72*(1-v/.42)**1.3:-.34*ease(clamp((v-.42)/.5));y=.099*(1-v)**2.2+.018*v*v+.034*sin(PI*min(1,v*1.12))}return[f*w,y*w,t*w]},",
    "const stepAt=(q,w,r=1)=>{const S=.83*sin(GA),u=((q/PI-.5)%2+2)%2;let f,y,t;if(u<1){f=S*(1-2*u);t=r*(u<.16?-.34*(1-u/.16):u>.56?.72*((u-.56)/.44)**1.5:0);y=t>0?.15*sin(t):.055*sin(-t);f+=t>0?.15*(1-cos(t)):0}else{const v=u-1,e=v*v*(3-2*v)*.55+v*.45;f=S*(2*e-1)+(r===1?.036:.15*(1-cos(.72*r)))*(1-v)**3;t=r*(v<.42?.72*(1-v/.42)**1.3:-.34*ease(clamp((v-.42)/.5)));y=(r===1?.099:.15*sin(.72*r))*(1-v)**2.2+(r===1?.018:.055*sin(.34*r))*v*v+.034*sin(PI*min(1,v*1.12))}return[f*w,y*w,t*w]},")
rep("F_=ik?stepAt(q,J.w):0,I_=ik?legTo(","F_=ik?stepAt(q,J.w,jw?.45:1):0,I_=ik?legTo(")
open(p,'w').write(s);print('p187 ok',len(s))
