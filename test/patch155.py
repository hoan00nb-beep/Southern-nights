# v109 (Noah, 29 Dec): the cabin. Nobody's face is drooping when you find him. He tells you it isn't his house, the bandaged man is no good,
# and asks for help. No scars talk, and the board of faces is gone.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("let LAMPW=1,SLYB=1;const lampOK=()=>!LAMPW||S.cab||S.doc||S.dlk;","let LAMPW=1,SLYB=1,CABN=1;const lampOK=()=>!LAMPW||S.cab||S.tl>1||S.hp||S.doc||S.dlk;")
rep("&&(S.cab||!LAMPW)&&","&&(S.cab||S.tl>1||S.hp||!LAMPW)&&")
# the face he has on out there: the same one, sagging down one side
rep("return[x,y,z,ins]}\n/* his teeth: ordinary ones","if(o.droop&&nz>-.25){const d=o.droop*clamp((nz+.25)*2.2),sd=.3+.7*clamp(.5-nx*1.3);y-=d*sd*(.012+.034*clamp(.8-ny,0,1.6));x-=d*.008*sd*clamp(-ny)}\nreturn[x,y,z,ins]}\n/* his teeth: ordinary ones")
rep("nob:F('#d6cfc0','#c9c2b0',{gaunt:1.2,sd:.95,sock:25,brow:0,taper:.6}),","nob:F('#d6cfc0','#c9c2b0',{gaunt:1.2,sd:.95,sock:25,brow:0,taper:.6}),nobD:F('#d6cfc0','#c9c2b0',{gaunt:1.5,sd:.95,sock:25,brow:0,taper:.6,droop:.62}),")
rep("const SEAM=Array.from({length:29},(_,i)=>{","let SEAMD=null;const mkSeam=F0=>Array.from({length:29},(_,i)=>{")
rep("const q=skull(MP[4].f0,{gape:0,smile:1},x,y,sqrt(1-x*x-y*y));","const q=skull(F0,{gape:0,smile:1},x,y,sqrt(1-x*x-y*y));")
i=s.index("let SEAMD=null;const mkSeam=");j=s.index("\nfunction goHome(m)",i);assert s[j-3:j]=="});",s[j-30:j];s=s[:j-1]+",SEAM=mkSeam(MP[4].f0);"+s[j:]
rep("if(p.seam&&S.cab)for(const c of SEAM){","if(p.seam&&(S.cab||S.hp===1||p.drp))for(const c of(p.f===FC.nobD?SEAMD||(SEAMD=mkSeam(FC.nobD)):SEAM)){")
rep("stare:0});S.nc=1;S.cup=1;if(S.rip){","stare:0});S.nc=1;S.cup=1;if(CABN&&!S.sv&&!S.rip&&n.f===FC.nob){n.f=FC.nobD;n.drp=1}if(S.rip){")
rep("cut(1);if(to!=='sal'){DRK.on=0;DRK.n=0}","cut(1);if(to!=='sal'){DRK.on=0;DRK.n=0}if(to!=='cab'&&MP[4].f===FC.nobD){MP[4].f=FC.nob;MP[4].drp=0}")
# the scene
a=s.index("if(!two){void jit(1.2);await say(n.name,'What are you doing here?',['What are you doing?','I saw the light']);");b=s.index("cap('Who is that on the cot?',0,5);return}",a)+len("cap('Who is that on the cot?',0,5);return}")
old=s[a:b]
new="""if(!two&&CABN){void jit(1.2);await say(n.name,'What are you doing here?',['What are you doing?','I saw the light']);await wait(.3);J1=0;n.aR=n.aL=null;n.hr=0;
/* he isn't angry. His face is coming loose, and he knows you can see it */
await walkP(n,[[.55,.35]],.7,track(n,.14));await camTo(.8,{...aim(cam,headPos(n)),fov:36,sy:-.12});A.t(1180,2.4,.03,'sine',1230);n.scr=1;await tween(1.5,t=>n.hp=.1*t);n.scr=0;await wait(.3);
await say(n.name,'This isn\\'t my house.');await tween(.5,t=>n.hy=clamp(angd(n.yaw,atan2(real.x-n.x,real.z-n.z)),-1.2,1.2)*t);await say(n.name,'It\\'s his. This guy\\'s no good. He\\'s not worth saving.');{const h=n.hy;await tween(.5,t=>n.hy=h*(1-t))}await say(n.name,'I\\'m looking for an alternative.');
S.tl=2;S.tail=null;save();
if(await say(n.name,'Will you help me?',['Yes','No'])!==0){await ripOff(n);return}
await tween(.5,t=>n.hp=.1+.12*t);await say(n.name,'I need something to replace them. The faces. They don\\'t last long, and then I have to go find another one.');await tween(.4,t=>n.hp=.22*(1-t));await say(n.name,'I don\\'t want to do that anymore.');await say(n.name,'Maybe ask the doctor.');S.hp=1;S.debt=0;save();
A.drone(.05,1);camTo(.7,{x:-1.0,z:1.5,fov:56,sy:0});await walkP(n,[[.45,1.5],[.05,2.6]],1.5,track(n,.14));A.door('door3');n.hide=1;S.nc=0;goHome(n);n.hide=0;if(n.f===FC.nobD){n.f=FC.nob;n.drp=0}save();tween(1.2,t=>{real.hp=lerp(-.12,.2,t);real.lean=lerp(.12,.25,t)});await wait(.7);S.quiet=0;Object.assign(pl,{x:0,z:1.6,yaw:PI-.35,pitch:0});await back(.7);cut(0);cap('Who is that on the cot?',0,5);return}
"""
s=s[:a]+new+old+s[b:]
# the board of faces is gone. The bandaged man shows you what's under the wrapping without it, and his page has the word on it
rep("{x:-.6,z:-2.9,r:2.6,l:()=>'Look at the board',f:board},","{x:-.6,z:-2.9,r:2.6,l:()=>'Look at the board',on:()=>!CABN,f:board},")
rep("G('board').quad([-2.25,.85,-2.95],[1.05,.85,-2.95],[1.05,2.35,-2.95],[-2.25,2.35,-2.95],[1,1,1]);","")
rep('here."\'):S.board?theReal():note(','here."\'):S.board||CABN?theReal():note(')
rep("S.board?'The man on the cot is awake.':'What\\'s all that string for?'","S.board?'The man on the cot is awake.':CABN?'Who is that on the cot?':'What\\'s all that string for?'")
rep("[['That\\'s my face',12,30,-.03],['he\\'s got on.',14,48,.02],['It lasts as',12,78,.03],['long as I do.',14,96,-.04],['So he brings',10,126,.03],['me water.',16,144,-.02]]","[['That\\'s my face',12,24,-.03],['he\\'s got on.',14,41,.02],['It lasts as',12,65,.03],['long as I do.',14,82,-.04],['So he brings',10,106,.03],['me water.',16,123,-.02],['He\\'s a visage.',11,149,.02]]")
rep("x.fillStyle='rgba(120,90,50,.25)';x.fillRect(0,78,w,2);x.fillStyle='#201612';x.textAlign='left';x.font='bold 16px Hand","x.fillStyle='rgba(120,90,50,.25)';x.fillRect(0,70,w,2);x.fillStyle='#201612';x.textAlign='left';x.font='bold 16px Hand")
# Sly: if you never saw the word, you ask for what Nobody asked you for, and Sly names it
rep("if((S.board||S.cab)&&!S.vq&&!S.pot)L.push(['What\\'s a visage?','vis']);","if((S.board||S.cab||CABN&&S.hp===1)&&!S.vq&&!S.pot)L.push([S.board||S.cab?'What\\'s a visage?':'Nobody needs a new face','vis']);")
# the debt road still gets to "Will you help me?", without you asking about scars
rep("const ask=S.pot!==2&&!S.sv;await say('','Stitches. All the way around.',ask?['Ask about the scars']:undefined);","const ask=S.pot!==2&&!S.sv;await say('','Stitches. All the way around.',ask&&!CABN?['Ask about the scars']:undefined);")
open(p,'w').write(s);print('p155 ok')
