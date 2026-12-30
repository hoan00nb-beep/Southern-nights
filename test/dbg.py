import asyncio,json,sys
from playwright.async_api import async_playwright
JS=open(sys.argv[1]).read()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+(sys.argv[2] if len(sys.argv)>2 else '/home/claude/game/index.html'),wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    print(await g.evaluate(JS));print('ERR',E);await b.close()
asyncio.run(main())
