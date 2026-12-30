import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,(w,h,ti) in enumerate([(390,760,0),(390,760,13),(1280,720,4),(844,390,9)]):
        g=await (await b.new_context(viewport={'width':w,'height':h})).new_page();await g.add_init_script("localStorage.dlsRun=JSON.stringify({money:100,ch2:1,cv:1})")
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
        await g.evaluate("(ti)=>{window.HOLD=1;TI=ti;TT=-1;S._t=1;for(let i=0;i<110;i++)step(.05);render();render();const i=document.createElement('img');i.style.cssText='position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated';cv.after(i);i.src=cv.toDataURL();return i.decode()}",ti)
        await g.screenshot(path=f's{n}.png')
    await b.close()
asyncio.run(main())
from PIL import Image
c=Image.new('RGB',(2100,1140))
for i,(x,y) in enumerate([(0,0),(394,0),(800,0),(800,730)]):c.paste(Image.open(f's{i}.png').convert('RGB'),(x,y))
c.save('S.png')
