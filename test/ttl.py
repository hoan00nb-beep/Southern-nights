import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':760,'height':460})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+sys.argv[1],wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    print(await g.evaluate("(()=>{const i=TOUR.findIndex(q=>(q.s+'').includes(\"scn='dep'\"));TI=i;TT=-1;return [mode,i,TOUR.length]})()"))
    await g.wait_for_timeout(3500);await g.screenshot(path=sys.argv[2]);print(await g.evaluate("[mode,scn,TI,JSON.stringify(MP[3].aR&&MP[3].aR.slice(0,3))].join(' ')"));print('errors',E);await b.close()
asyncio.run(main())
