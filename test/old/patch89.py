p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r(":p.ct||'wool':t,M,k,e);",":p.ct||(k&&k[0]+k[1]+k[2]>1.9?'linen':'wool'):t,M,k,e);")
# the sound lands when the heel does
r("const o=floor(p.ph/PI);p.ph+=v*dt*PI/(2*.83*p.h*sin(GA));return floor(p.ph/PI)!==o}","const o=floor(p.ph/PI-.5);p.ph+=v*dt*PI/(2*.83*p.h*sin(GA));return floor(p.ph/PI-.5)!==o};\n"
"/* where the ankle is, and how the foot's tipped, all the way round a step. Half the time the foot is on the ground and doesn't move; the other half it swings through.\n   f forward, y up off its resting height, t toe down */\n"
"const stepAt=(q,w)=>{const S=.83*sin(GA),u=((q/PI-.5)%2+2)%2;let f,y,t;if(u<1){f=S*(1-2*u);t=u<.16?-.34*(1-u/.16):u>.56?.72*((u-.56)/.44)**1.5:0;y=t>0?.15*sin(t):.055*sin(-t);f+=t>0?.15*(1-cos(t)):0}else{const v=u-1,e=v*v*(3-2*v)*.55+v*.45;f=S*(2*e-1)+.036*(1-v)**3;t=v<.42?.72*(1-v/.42)**1.3:-.34*ease(clamp((v-.42)/.5));y=.099*(1-v)**2.2+.018*v*v+.034*sin(PI*min(1,v*1.12))}return[f*w,y*w,t*w]},\n"
"/* two bones, one ankle: hip and knee angles that put it there */\n"
"legTo=(f,d)=>{const a=.41,b=.4,l=clamp(hypot(f,d),.3,.8085),c=clamp((l*l-a*a-b*b)/(2*a*b),-1,1),k=Math.acos(c);return[atan2(f,d)+atan2(b*sin(k),a+b*cos(k)),k]}") if s.count("p.ph+=v*dt*PI/(2*.83*p.h*sin(GA));return floor(p.ph/PI)!==o}")==1 else None
r("hip=lerp(.86,.5,J.k)-.83*(1-cos(GA*w*sn))","hip=lerp(.86,.5,J.k)-w*(.014+.058*sn*sn)")
r("T(sn*.018*w+J.sx,hip,0),RY(-sn*.13*w-J.tw)","T(cos(p.ph)*-.02*w+J.sx,hip,0),RY(-sn*.15*w-J.tw)")
r("RZ(-sn*.03*w-J.sx*1.3)","RZ(cos(p.ph)*.028*w-J.sx*1.3)")
r("lift=s<0?(p.st||0):(p.sl||0),wa=sin(q)*GA*J.w,a=lerp(wa,1.42,k0)+lift*1.5,k=p.flo?(s>0?-1.25:-.12):-lift*1.35+lerp(-J.w*(.06+.85*((1+cos(q))/2)**2.4),-1.42,k0),","lift=s<0?(p.st||0):(p.sl||0),wa=sin(q)*GA*J.w,ik=J.w>.004&&k0<.02&&!lift&&!p.flo&&!p.wolf,F_=ik?stepAt(q,J.w):0,I_=ik?legTo(F_[0],hip-.05-F_[1]):0,a=ik?I_[0]:lerp(wa,1.42,k0)+lift*1.5,k=ik?-I_[1]:p.flo?(s>0?-1.25:-.12):-lift*1.35+lerp(-J.w*(.06+.85*((1+cos(q))/2)**2.4),-1.42,k0),")
r("RX((a+k)*.7*(1-k0))","RX(ik?a+k+F_[2]:(a+k)*.7*(1-k0))")
open(p,'w').write(s)
