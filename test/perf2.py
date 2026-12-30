import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f in('v63','index'):
        g=await (await b.new_context(viewport={'width':500,'height':300})).new_page();t=__import__('time').time();await g.goto(f'file:///home/claude/game/{f}.html',wait_until='domcontentloaded');await g.wait_for_timeout(800)
        print(f,await g.evaluate("""async()=>{const o={};for(const k in SC)o[k]=SC[k].g.reduce((a,x)=>a+x[1].n,0);window.HOLD=1;const T=performance.now();return JSON.stringify([o.town,o.sal,o.out,o.room])+' load '+(performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd|0)+'ms'}"""))
    await b.close()
asyncio.run(main())
