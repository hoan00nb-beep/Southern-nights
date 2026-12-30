import base64
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
B=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/up/logo/'+f,'rb').read()).decode()
# ============ the name of the thing
r('<div id="title" class="scr"><h1>Southern Nights</h1>','<div id="title" class="scr"><h1><picture><source media="(min-aspect-ratio:1/1)" srcset="'+B('t1.webp')+'"><img src="'+B('t2.webp')+'" alt="Southern Nights" draggable="false"></picture></h1>')
r("#go,#again,#crb{font-family:Rye,Georgia,serif}","#go,#again,#crb{font-family:FellSC,Georgia,serif}#title{background:linear-gradient(rgba(4,1,1,.5),rgba(4,1,1,.08) 38%,rgba(4,1,1,.12) 55%,rgba(4,1,1,.62))}#title h1{width:min(88vw,74vh);line-height:0}#title h1 img{width:100%;height:auto;filter:drop-shadow(0 3px 10px rgba(0,0,0,.85));pointer-events:none}@media(min-aspect-ratio:1/1){#title h1{width:min(82vw,132vh,1020px)}#title{padding:4vh 4vw 4vh;align-items:flex-start;text-align:left;background:linear-gradient(rgba(4,1,1,.5),rgba(4,1,1,0) 36%),linear-gradient(90deg,rgba(4,1,1,.6),rgba(4,1,1,0) 46%)}#title h1{align-self:center}#title button{margin-top:8px}#title #how{max-width:24em;font-size:16px}}@media(min-aspect-ratio:1/1) and (max-height:560px){#title{flex-flow:row wrap;align-content:space-between;justify-content:center;gap:0 8px;padding:10px 12px;background:linear-gradient(rgba(4,1,1,.45),rgba(4,1,1,0) 36%,rgba(4,1,1,0) 60%,rgba(4,1,1,.6))}#title h1{width:min(58vw,150vh)}#title .sp{flex:0 0 100%}#title button{font-size:17px!important;padding:7px 14px!important;margin-top:6px}#title #how,#title #prog{flex:0 0 100%;max-width:none;text-align:center;font-size:14px;margin:4px 0 0}}#tf{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}")
r(".scr h1{margin:0;font-weight:400;font-family:Rye,Georgia,serif;",".scr h1{margin:0;font-weight:400;font-family:Fell,Georgia,serif;")
# ============ behind it, a slow walk through everything
i=s.index("if(mode==='title'){Object.assign(cam,{x:.95+sin(tm*.2)*.2");j=s.index("function loop(t)",i)
s=s[:i]+"if(mode==='title')tour(dt)}\n"+s[j:]
r("let mOn=0;function step(dt){",open('/home/claude/test/tour.js').read()+"\nlet mOn=0;function step(dt){")
r("S=fresh();scn='town';mode='title';","S=fresh();TI=0;TT=-1;scn='town';mode='title';")
r("function piano(){if(scn!=='sal'||","function piano(){if(scn!=='sal'||mode==='title'||")
r("o=scn==='town'||scn==='out';\n","o=scn==='town'||scn==='out'||mode==='title';\n")
i=s.index("if(scn==='bsh'){draw(MS.ball,'white',mul(T(0,2.66,-2.2)");j=s.index("mir=null",i);k=s[i:j];assert k.count('person(osc);')==2;s=s[:i]+k.replace('person(osc);',"person(osc);if(mode==='title')person(you);")+s[j:]
open(p,'w').write(s)
