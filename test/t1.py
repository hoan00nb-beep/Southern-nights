import asyncio, sys
from playwright.async_api import async_playwright
OUT='/home/claude/test/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True)
        g=await c.new_page()
        g.on('console',lambda m:print('LOG',m.text[:300])); g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded')
        await g.wait_for_timeout(600)
        await g.evaluate("window.HOLD=1")
        async def adv(s,dt=.05):
            await g.evaluate("async([s,dt])=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}}",[s,dt])
        async def shot(n):
            await g.evaluate("render()"); await g.evaluate("new Promise(r=>setTimeout(r,30))")
            u=await g.evaluate("(render(),cv.toDataURL('image/png'))")
            await g.evaluate("u=>{let i=document.getElementById('_i')||Object.assign(new Image,{id:'_i'});i.style.cssText='position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated';cv.after(i);i.src=u;return i.decode()}",u)
            await g.screenshot(path=OUT+n+'.png')
        await adv(.3); await shot('01title')
        await g.evaluate("start()"); await adv(2); await shot('02spawn')
        await g.evaluate("pl.yaw=PI/2+.0;pl.x=2"); await adv(.1); await shot('03hotel')
        await g.evaluate("pl.yaw=-PI/2;pl.x=-4;pl.z=-2"); await adv(.1); await shot('04barber')
        await g.evaluate("pl.x=0;pl.z=1;pl.yaw=.2"); await adv(2.2); await shot('05glimpse1'); await adv(3.6); await shot('06glimpse2')
        await adv(2); await adv(10); await shot('07walk')
        await adv(24); print(await g.evaluate("JSON.stringify([S.called,mode,rider.z,pl.z])")); await shot('08called')
        await g.evaluate("pl.yaw=0;pl.z=14.5"); await adv(.2); await g.evaluate("K.KeyW=1"); await adv(.6); await g.evaluate("K.KeyW=0"); await adv(2.2); await shot('09gate1'); await adv(1.2);await shot('10gape'); await adv(.9); await shot('11gape2'); await adv(3); await shot('12over')
        await b.close()
asyncio.run(main())
