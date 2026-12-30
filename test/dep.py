import asyncio
from playwright.async_api import async_playwright
JS='''async()=>{window.HOLD=1;TST=1;const out=[];const adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);for(let k=0;k<4;k++)await null}};
const talk=async w=>{void depTalk();for(let i=0;i<500;i++){if(dl){await adv(.1);dl.done||dlgFull();let k=0;if(dl.opts&&dl.opts.length>1){k=dl.opts.findIndex(o=>w.some(z=>o.startsWith(z)));if(k<0){out.push('!!no '+dl.opts.join('|'));k=0}}out.push('   '+(dl.who?'':'(me) ')+dl.text+(dl.opts&&dl.opts[0]!=='...'&&dl.opts.length>0?'  -> '+dl.opts[k]:''));dlgEnd(k);await adv(.05)}else{await adv(.1);if(mode==='play'&&i>4){await adv(.2);if(!dl)break}}}out.push('      ['+scn+' | cap: '+$('#cap').textContent+' | tr'+S.tr+' sct'+S.sct+' bk'+S.bk+' ev'+S.ev+' | '+(JR.find(q=>q[0]==='dep')[2]()||[]).slice?.(0,1)+']')};
const B={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,key:1,clue:{},q:{}},G=['The man upstairs sold','I took a job','I cheat','You were scared',"I'll do it",'A man with no','I know, and',"I haven't asked",'The doctor works',"I won't"];
const C={
'normal: nothing done, then gate, lost him, cabin found, cabin done':[{},[],{tl:1},{tl:2},{cab:1,sct:2},{},{}],
'key early, before Oscar is settled':[{ros:0,od:0,osq:1},[],{cab:1,sct:2},{},{},{ros:1,od:1}],
'cabin already done':[{cab:1,tl:2},[],{},{}],
'Nobody burned already':[{cab:1,conf:1,tl:2,doc:1},[],{},{}],
'Nobody saved already':[{cab:1,sv:1,tl:2,pot:2,hp:2},[],{}],
'let Crimson Jack go already':[{cab:1,rip:2,pot:2,tl:2},[],{}],
'burned between visits':[{},[],{cab:1,conf:1},{}],
'caught the doctor first (ev5)':[{doc:1,cutr:1,el:3,cat:1,pk:1,ev:5},[],{},{cab:1,sct:2},{},{},{badge:1},{ev:4}],
'ev5 after everything':[{tr:6,bk:1,sct:3,cab:1,ev:5,pk:1},[],{},{badge:1}],
'decline favour':[{},['Not right now'],{},{}],
'lie about key':[{},['I found it'],{}],'lie sheriff':[{},['You did the right'],{}],'lie cabin':[{cab:1},['Nothing'],{}],'say Oscar':[{cab:1,tr:5,sct:3,hfl:18},['It was Oscar'],{}]};
for(const n in C){const[s,lie,...st]=C[n];out.push('\\n=== '+n);run2={...JSON.parse(JSON.stringify(B)),...s};resume();void go('dep',-1.1,1.75,PI-.45,'');await adv(2);let f=1;for(const o of [{},...st]){Object.assign(S,o);if(scn!=='dep'){void go('dep',-1.1,1.75,PI-.45,'');await adv(2)}out.push(' -- '+JSON.stringify(o));await talk(f?[...lie,...G.filter(g=>!lie.length||!({'I found it':'The man','You did the right':'You were','Nothing':'A man','It was Oscar':'I know','Not right now':"I'll"}[lie[0]]&&g.startsWith({'I found it':'The man','You did the right':'You were','Nothing':'A man','It was Oscar':'I know','Not right now':"I'll"}[lie[0]])))]:G);f=0}}
return out.join('\\n')}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':360})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(800)
    print(await g.evaluate(JS));await b.close()
asyncio.run(main())
