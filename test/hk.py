import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const L=[];let W='';const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>.3){ad.h=0;const o=dl.opts||[];L.push(dl.text+(o.length?' ['+o.join(' / ')+']':''));dlgFull();const i=o.findIndex(t=>W&&t.includes(W));dlgEnd(i<0?0:i)}}};const res=[];
for(const [t,x,w] of [['buy',{money:120},''],['no',{money:120},'Not right'],['short',{money:0,ros:2},''],['haskey',{money:120,key:1},''],['talked',{money:120,key:1,tr:3},'']]){L.length=0;W=w;run2={cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,clue:{},q:{a:1,b:1},...x};resume();await ad(1);void go('room',-2,2.2,PI-.5);await ad(1.5);void report();await ad(24);const c=$('#cap').textContent;await ad(1);res.push(t+': key '+S.key+' $'+S.money+' '+mode+' cap: '+c+' | goal(hall): '+(scn='hall',goalNow())+' | jl '+S.jl+' | '+L.slice(-6).join(' > '))}return res.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate(JS));await b.close()
asyncio.run(main())
