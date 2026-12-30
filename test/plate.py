import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':390,'height':780})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    await g.evaluate("""async()=>{window.HOLD=1;TST=1;run2={money:100,cv:1,clue:{},q:{}};resume();for(let i=0;i<20;i++){step(.05);await null}void forever();for(let i=0;i<19.6/.05;i++){step(.05);for(let k=0;k<5;k++)await null}render();const u=cv.toDataURL();const im=new Image();im.style.cssText='position:absolute;inset:0;width:100%;height:100%';cv.after(im);im.src=u;await im.decode()}""")
    await g.screenshot(path='plate.png');await b.close()
asyncio.run(main())
