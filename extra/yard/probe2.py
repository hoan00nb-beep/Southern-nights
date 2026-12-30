import json,subprocess,sys
PRE="async()=>{scn='town';mode='play';Object.assign(pl,{x:22,z:17.5,yaw:-PI/2,pitch:-.06});S.ch2=1;S.pny=13;ROU={x:16.72,z:17.5,y:0,yaw:PI/2,lean:.35,R:[.5,.6,.2],L:[.5,.6,.2],jaw:0,hp:.1,hy:0,hr:0};crouch(1);ROU.R[0]=1.25;Object.assign(S,{yg:1,yn:3,yt:.3,yl:0,yw:0,ya:0});await adv1(.3);return scn+mode}"
def P(x,z,tx,ty,tz,extra=""):
    return "Object.assign(pl,{x:%s,z:%s});Object.assign(pl,aim({x:%s,y:1.14,z:%s},[%s,%s,%s]));window.LOG=(window.LOG||[]);LOG.push([YD.k,YST.textContent,YST.hidden,S.yg,mode]);%s"%(x,z,x,z,tx,ty,tz,extra)
UP="Object.assign(S,{yl:1,ya:1,yt:2,yw:0});crouch(.38);ROU.jaw=.25;"
DN="Object.assign(S,{yl:0,ya:0,yt:.3,yn:3,yw:0});crouch(1);ROU.jaw=0;"
V=[["town",[22,1.14,17.5],[17.3,0.7,17.5],62,P(22,17.5,17.3,0.7,17.5)],
["town",[20.45,1.14,17.5],[17.3,0.6,17.5],62,P(20.45,17.5,17.3,0.6,17.5)],
["town",[18.75,1.14,17.0],[17.62,0.13,17.72],62,P(18.75,17.0,17.62,0.13,17.72)],
["town",[18.6,1.14,17.5],[17.4,1.35,17.5],62,P(18.6,17.5,17.4,1.35,17.5,UP)],
["town",[18.6,1.14,17.5],[17.49,0.57,17.77],62,P(18.6,17.5,17.49,0.57,17.77,UP)],
["town",[19.1,1.14,16.0],[17.3,0.7,17.5],62,P(19.1,16.0,17.3,0.7,17.5,DN)]]
r=subprocess.run(['python3','/home/claude/test/look11.py',json.dumps(V),PRE,'/tmp/y1.jpg','/home/claude/game/index.html',"()=>JSON.stringify(LOG)+' '+JSON.stringify([YD,S.yg,mode,yHid(22,17.5),yHid(20.45,17.5),yHid(19.1,16),yHid(19.4,18.75),yHid(20.5,16.5),yHid(21.6,16.55),yHid(19,17.5)])"],capture_output=True,text=True,timeout=170)
print('\n'.join(l[:900] for l in (r.stdout+r.stderr).split('\n') if not any(w in l for w in ['proxy','accounts','llowed','README','host','Otherwise','Free plan','officially'])))
