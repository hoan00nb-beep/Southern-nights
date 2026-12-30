import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':600,'height':400})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate("""async()=>{TST=1;const w=ms=>new Promise(r=>setTimeout(r,ms));const o=[];for(const sc of['lob','hall','room','my','dep','bsh','doc','und','mor','sal','cel','out','cab','town']){run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:1,el:1,cat:1,clue:{},q:{}};resume();void go(sc,0,sc==='town'?5:1.5,PI);await w(1900);const t=tm;await w(300);o.push(sc+' '+scn+' '+mode+' '+(tm>t))}return o.join(' | ')}"""));print('errors',E);await b.close()
asyncio.run(main())
