import asyncio
from playwright.async_api import async_playwright
exec(open('/home/claude/test/wolf.py').read().split("async def main")[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,w,h in[('p',390,760),('l',844,390)]:
      g=await (await b.new_context(viewport={'width':w,'height':h},has_touch=True)).new_page()
      g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(400)
      await g.evaluate(JS.replace('SC','cel'))
      await g.evaluate("""async()=>{S.wall=1;pl.x=0;pl.z=-9.3;S.cutr=1;await adv(.4);cut(1);kell.stare=1;kell.look=null;void lesson(kell,0,-8.95,st=>slyGame(kell,st));await adv(2);document.querySelector('#btns button').click();await adv(4.8);window.HOLD=0}""")
      await g.wait_for_timeout(300); await g.screenshot(path=f'sg{n}0.png')
      await g.evaluate("""async()=>{document.querySelectorAll('#btns button')[0].click();await adv(1);render()}"""); await g.wait_for_timeout(300); await g.screenshot(path=f'sg{n}1.png')
    await b.close()
asyncio.run(main())
