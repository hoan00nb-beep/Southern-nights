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

        ev=g.evaluate
        await adv(.3); await shot('01title')
        await ev("void start()"); await adv(2); await shot('02spawn')
        await ev("pl.x=0;pl.z=1;pl.yaw=.2"); await adv(5.8); await shot('03glimpse'); await adv(5); await ev("S.go=0")
        await ev("pl.x=0;pl.z=-11.5;pl.yaw=PI;rider.z=38"); await adv(.2); await shot('04door')
        await ev("void near.f()"); await adv(1.6); await shot('05in'); await adv(2.2); await shot('06excuse')
        async def tap():
            await ev("dlgTap()"); await adv(.1); await ev("dl&&dlgTap()"); await adv(.1)
        await tap(); await adv(2); await shot('07walkpast'); await adv(6); print(await ev("JSON.stringify([mode,rider.x,rider.z,rider.pose])")); await shot('08room')
        await ev("pl.x=-4.6;pl.z=3.5;pl.yaw=PI"); await adv(.2); await shot('09dol')
        await ev("pl.x=-5;pl.z=-5.1;pl.yaw=-PI/2"); await adv(.2); await shot('10corner'); await ev("void near.f()"); await adv(2); await shot('11cornertalk')
        for i in range(3):
            await tap(); await adv(.8); 
            if i<2: await ev("void(near&&near.f())"); await adv(5)
        await adv(3); await tap(); await adv(6); print(await ev("JSON.stringify([mode,S.door,S.corner])")); await shot('12door')
        await ev("pl.x=-6.9;pl.z=-4;pl.yaw=2.2"); await adv(1.5); await shot('13stare')
        await ev("pl.x=1.4;pl.z=-5.6;pl.yaw=-.4;S.door=0"); await adv(.2);await adv(2.5); await shot('14drink'); await ev("dlgTap()"); await adv(.1); await shot('15ask')
        await b.close()
asyncio.run(main())
