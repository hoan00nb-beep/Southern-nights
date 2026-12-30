p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- the good ending's last screen: thanks, credits, title
r('<button id="home" style="margin-top:10px','<button id="ocred" style="margin-top:22px" hidden>Credits</button><button id="home" style="margin-top:10px')
r("#go,#again,#crb{","#go,#again,#ocred,#crb{")
r("function over(f){","let crFrom='#title';const thx=on=>{$('#again').hidden=$('#over .f').hidden=$('#over p').hidden=!!on;$('#ocred').hidden=!on};\nfunction over(f){")
r("$('#over h1').textContent=e?h:'Game over';","thx(f==='quit');$('#over h1').textContent=f==='quit'?'Thanks for playing':e?h:'Game over';")
r("$('#over .f').textContent='Practice';","thx(0);$('#over .f').textContent='Practice';")
r("$('#cred').onclick=()=>{A.init();el('#title',0);el('#credits',1)};$('#crb').onclick=()=>{el('#credits',0);el('#title',1)};","for(const[b,q]of[['#cred','#title'],['#ocred','#over']])$(b).onclick=()=>{A.init();crFrom=q;el(q,0);el('#credits',1);$('#credits').scrollTop=0};$('#crb').onclick=()=>{el('#credits',0);el(crFrom,1)};")
# --- the cat sits on the grave, not over it
r("c.y=lerp(c.y,yt,min(1,dt*(s.up?7:10)));","c.y=S.te&&c.hold&&c.fy!=null?c.fy:lerp(c.y,yt,min(1,dt*(s.up?7:10)));")
r("Object.assign(CAT,{x:HX+.1,z:HZ0+.47,y:.13,yaw:-PI/2+.2,","Object.assign(CAT,{x:HX+.05,z:HZ0+.4,y:.16,fy:.16,yaw:-PI/2+.2,")
r("['#rul','#jour','#keys','#pause'","['#credits','#rul','#jour','#keys','#pause'")
r("const q=!$('#keys').hidden?$('#kback')","const q=!$('#credits').hidden?$('#crb'):!$('#keys').hidden?$('#kback')")
open(p,'w').write(s)
