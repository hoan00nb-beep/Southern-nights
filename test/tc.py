import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':740,'height':360},has_touch=True,is_mobile=True)).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate("""async()=>{TST=1;const w=ms=>new Promise(r=>setTimeout(r,ms));run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:1,el:1,cat:1,clue:{},q:{}};resume();void go('cab',0,1.5,PI);await w(1900);const c=document.querySelector('#cro'),r=document.querySelector('#run');const o=[touch,c.hidden,JSON.stringify(c.getBoundingClientRect()),JSON.stringify(r.getBoundingClientRect())];return o.join(' | ')}"""))
    await g.tap('#cro');await g.wait_for_timeout(700);print(await g.evaluate("[CR.tg,cam.y.toFixed(2),document.querySelector('#cro').className].join(' ')"));await g.screenshot(path='/tmp/tc.png')
    await g.tap('#cro');await g.wait_for_timeout(700);print(await g.evaluate("[CR.tg,cam.y.toFixed(2)].join(' ')"));print('errors',E);await b.close()
asyncio.run(main())
