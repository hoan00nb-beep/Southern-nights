import asyncio
from playwright.async_api import async_playwright
exec(open('/home/claude/test/wolf.py').read().split("async def main")[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':390,'height':760},has_touch=True)).new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(400)
    await g.evaluate(JS.replace('SC','cel'))
    import base64
    u=await g.evaluate("""async()=>{const out=[];const shot=()=>{render();out.push(cv.toDataURL('image/jpeg',.8))};S.wall=1;pl.x=0;pl.z=-9.3;S.cutr=1;await adv(.4);shot();cut(1);kell.stare=1;kell.look=null;void lesson(kell,0,-8.95,st=>slyGame(kell,st));await adv(2);shot();const c1={...cam};document.querySelector('#btns button').click();await adv(4.8);shot();return[out,c1,{...cam}]}""")
    for i,x in enumerate(u[0]): open(f'px{i}.jpg','wb').write(base64.b64decode(x.split(',')[1]))
    print(u[1],u[2]); await b.close()
asyncio.run(main())
