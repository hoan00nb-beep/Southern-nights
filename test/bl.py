import asyncio,sys
from playwright.async_api import async_playwright
exec(open('/home/claude/test/wolf.py').read().split("async def main")[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for k,f in enumerate(['index.html','v53.html']):
      g=await (await b.new_context(viewport={'width':390,'height':760},has_touch=True)).new_page()
      await g.goto('file:///home/claude/game/'+f,wait_until='domcontentloaded'); await g.wait_for_timeout(400)
      await g.evaluate(JS.replace('SC','sal'))
      await g.evaluate("""async()=>{pl.x=2.6;pl.z=2.5;void table();await adv(4);window.HOLD=0}"""); await g.wait_for_timeout(2500)
      await g.screenshot(path=f'bl{k}.png'); print(await g.evaluate("[mode,$('#fade').style.opacity,dark,getComputedStyle($('#c')).width,getComputedStyle($('#c')).height,$('#c').width,$('#c').height]"))
    await b.close()
asyncio.run(main())
