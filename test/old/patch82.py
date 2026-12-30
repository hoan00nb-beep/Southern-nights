p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ===== the coat button. The desk, Mr. Sly and the judge all know whose it is, and you can walk it straight to Oscar
r("if(S.slept){if(!S.rul){await say(osc.name","if(S.slept){if(!S.btn){await say(osc.name")
r("S.osq=1;save();await camTo(.5,{x:-.6","S.osq=S.rul=1;save();await camTo(.5,{x:-.6")
r("if(!S.rul){await say('','You put the button on the desk.');","if(!S.rd&&!S.osq){S.rd=1;await say('','You put the button on the desk.');")
r("()=>S.rul?['You don\\'t say who a rougarou is.","()=>S.rd?['You don\\'t say who a rougarou is.")
r("S.btn&&!S.rul?'She might know whose button this is.':''","S.btn&&!S.rul?'She might know whose button this is.':''")
r("'Somebody at the hotel has to know whose button this is.'","'Somebody in this town has to know whose button this is.'")
r("['There was a button stuck in my door. Ask at the hotel desk whose it is.'","['There was a coat button stuck in my door. Somebody in town has to know whose it is.'")
r("rul:S.rul,","rul:S.rul,rd:S.rd,bj:S.bj,bsl:S.bsl,")
s=s.replace("btn:0,rul:0,","btn:0,rul:0,rd:0,bj:0,bsl:0,",1)
r("draw(S.show==='key'?KEYM:","draw(S.show==='btn'?BUTM:S.show==='key'?KEYM:")
r("S.show==='lbl'?1:.62)","S.show==='lbl'||S.show==='btn'?1:.62)")
r("const BTN=[","const BUTM=mk(g=>{const c=[.93,.9,.82],k=[.06,.05,.05];at(RX(PI/2),()=>{g.soft([[.001,.012],[.05,.012],[.062,.017],[.07,.012],[.07,-.008],[.001,-.012]],16,c)});for(const[x,y]of[[-.016,-.016],[.016,-.016],[-.016,.016],[.016,.016]])for(const z of[.0135,-.0135])g.box(x,y,z,.012,.012,.004,k);g.box(.004,-.095,.004,.004,.09,.004,[.82,.8,.76])});\nconst BTN=[")
# saves from before this knew about the desk
r("if(d.fin&&!d.fc)d.fin=0;","if(d.fin&&!d.fc)d.fin=0;if(d.rul&&d.rd===undefined)d.rd=1;")
# the judge
r("const i=await say(rider.name,'Well? What is he?',['He\\'s just a man','He\\'s the rougarou','I need more time',...SH,...nm]);",
"""const BT=S.btn&&!S.osq&&!S.bj?['Whose button is this?']:[],V=['He\\'s just a man','He\\'s the rougarou','I need more time',...BT,...SH,...nm];let i=await say(rider.name,'Well? What is he?',V);
if(BT.length&&i===3){S.bj=1;S.show='btn';A.card();await wait(1.1);S.show=0;await tween(.8,t=>{rider.hp=.05+.14*t;track(rider,.1)()});await wait(.5);await say(rider.name,'It looks like it came off the barber\\'s coat.');await tween(1.1,t=>{rider.smile=lerp(.1,.7,t);rider.hp=.19*(1-t);track(rider,.1)()});await say(rider.name,'He\\'ll be wanting it back.');rider.smile=.1;S.rul=1;save();await back(.4);cut(0);return}
if(BT.length&&i>3)i--;""")
# Mr. Sly
r("const MQ=S.jn===2&&!S.aq.mal?","const BQ=S.btn&&!S.osq&&!S.bsl?['Whose button is this?']:[],but=async()=>{S.bsl=1;S.show='btn';A.card();await wait(1.1);S.show=0;await wait(.4);await q('There\\'s two white coats in this town. That one came off the barber\\'s.');S.rul=1;save()},MQ=S.jn===2&&!S.aq.mal?")
r("['Can I ask you something?',...MQ,...DQ2,'Never mind']);if(MQ.length&&i===1)return mal();if(DQ2.length&&i===1+MQ.length){await good();return done()}if(i===0)","['Can I ask you something?',...MQ,...DQ2,...BQ,'Never mind']);if(MQ.length&&i===1)return mal();if(DQ2.length&&i===1+MQ.length){await good();return done()}if(BQ.length&&i===1+MQ.length+DQ2.length){await but();return done()}if(i===0)")
r("['Show him the badge',...MQ,...DQ2,'Never mind']);if(MQ.length&&i===1)return mal();if(DQ2.length&&i===1+MQ.length){await good();return done()}if(i!==0)","['Show him the badge',...MQ,...DQ2,...BQ,'Never mind']);if(MQ.length&&i===1)return mal();if(DQ2.length&&i===1+MQ.length){await good();return done()}if(BQ.length&&i===1+MQ.length+DQ2.length){await but();return done()}if(i!==0)")
r("while(1){const L=[];if(MQ.length)L.push([MQ[0],'mal']);","while(1){const L=[];if(BQ.length&&!S.bsl)L.push([BQ[0],'but']);if(MQ.length)L.push([MQ[0],'mal']);")
r("if(k==='good'){await good();continue}","if(k==='good'){await good();continue}if(k==='but'){await but();continue}")
open(p,'w').write(s)
