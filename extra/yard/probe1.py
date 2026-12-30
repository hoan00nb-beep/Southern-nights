import json,subprocess,sys
PRE="async()=>{scn='town';Object.assign(pl,{x:21,z:17.5});await adv1(.3);S.pny=13;ROU={x:16.72,z:17.5,y:0,yaw:PI/2,lean:.35,R:[.5,.6,.2],L:[.5,.6,.2],jaw:0,hp:.1,hy:0,hr:0};crouch(1);ROU.R[0]=1.25;return scn}"
G="JSON.stringify({hand:WB.hand,handL:WB.handL,head:ROU.head,wh:[WB.wh[12],WB.wh[13],WB.wh[14]]},(k,v)=>typeof v==='number'?+v.toFixed(2):v)"
V=[["town",[19.6,1.14,17.5],[17.3,0.5,17.5],62,"crouch(1)"],
["town",[18.8,1.14,16.6],[17.6,0.4,17.5],62,"window.P1="+G+";crouch(.38);ROU.jaw=.25"],
["town",[19.6,1.14,17.5],[17.3,0.7,17.5],62,"window.P2="+G],
["town",[18.9,1.14,18.3],[17.3,0.7,17.5],62,""],
["town",[21.5,1.14,16.45],[17.1,0.9,17.5],62,"crouch(1)"],
["town",[19.2,1.14,16.0],[17.1,0.9,17.5],62,""]]
r=subprocess.run(['python3','/home/claude/test/look11.py',json.dumps(V),PRE,'/tmp/y0.jpg','/home/claude/game/index.html',"()=>[P1,P2].join(' || ')"],capture_output=True,text=True,timeout=150)
print('\n'.join(l[:900] for l in (r.stdout+r.stderr).split('\n') if not any(w in l for w in ['proxy','accounts','llowed','README','host','Otherwise','Free plan','officially'])))
