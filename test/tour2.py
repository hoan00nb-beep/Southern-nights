import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':400})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+sys.argv[1],wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    n=await g.evaluate("TOUR.length");await g.evaluate("document.querySelector('#title').style.visibility='hidden'")
    for i in range(n):
        for k,fr in enumerate((.3,.8)):
            if k==0:await g.evaluate(f"(()=>{{TI={i};TT=-1}})()");await g.wait_for_timeout(300)
            await g.evaluate(f"(()=>{{TT=TOUR[{i}].d*{fr}}})()");await g.wait_for_timeout(450);await g.screenshot(path=f'/tmp/tour_{i}_{k}.jpg',type='jpeg',quality=80)
        print(i,await g.evaluate("scn"))
    print('errors',E);await b.close()
asyncio.run(main())
