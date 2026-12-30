import asyncio,sys
from playwright.async_api import async_playwright
JS=sys.argv[1]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':760,'height':460})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+(sys.argv[2] if len(sys.argv)>2 else '/home/claude/game/index.html'),wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate("""async()=>{TST=1;const w=ms=>new Promise(r=>setTimeout(r,ms));run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ch2:1,clue:{},q:{}};resume();void go('town',22,17.5,-PI/2);await w(2200);yardAgain();await w(1500);const o=[];"""+open(JS).read()+""";return o.join(' | ')}"""))
    print('errors',E);await b.close()
asyncio.run(main())
