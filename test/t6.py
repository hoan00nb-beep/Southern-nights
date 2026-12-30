import asyncio, sys
from math import pi as PI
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
        async def dlg(i=0,n=None):
            for _ in range(200):
                if await ev("!!dl"): break
                await adv(.1)
            else: print('NO DLG',n)
            await adv(.6)
            if n: await adv(1.5); await shot(n)
            await ev("i=>{if(dl&&!dl.done)dlgTap();dlgEnd(i)}",i)
        async def until(c,m=30):
            for _ in range(m*5):
                if await ev(c): return
                await adv(.2)
            print('TIMEOUT',c, await ev("JSON.stringify([mode,scn,tw.length])"))
        async def saloon():
            await ev("void start()"); await adv(.1); await ev("S.seen=1;void enter()"); await dlg(0); await until("mode==='play'")

        await adv(.3); await shot('01title'); await ev("void start()"); await adv(2); await ev("pl.yaw=.2"); await adv(5.8); await shot('02gl'); await until("mode==='play'"); await adv(17); await shot('03near')
        await ev("pl.z=14.9;pl.yaw=.1;K.KeyW=1"); await adv(.5); await ev("K.KeyW=0"); await adv(1.6); await shot('03z'); await until("rider.gape>.02"); await shot('04gate'); await adv(.9); await shot('05g'); await adv(.7); await shot('06g'); await until("mode==='over'")
        await ev("void start()"); await adv(.1); await ev("S.seen=1;S.called=1;rider.z=-10.6;rider.x=0;rider.walk=0;pl.z=-4;pl.yaw=PI"); await adv(2.5); await shot('07called'); await ev("K.KeyW=1"); await until("mode==='cut'"); await ev("K.KeyW=0"); await dlg(0,'08there'); await until("rider.gape>.6"); await shot('09bend'); await until("mode==='over'")
        await saloon(); await shot('10chair'); await ev("pl.x=.3;pl.z=-5.6;pl.yaw=-.1"); await adv(.2); await dlg(0,'11drink'); await dlg(0); await until("rider.gape>.9"); await shot('12lunge'); await until("mode==='over'"); print(await ev("$('#over p').textContent"))
        await ev("void start()"); await adv(.1); await ev("S.seen=1;void enter()"); await dlg(0,'13ex'); await until("mode==='play'"); await ev("S.corner=2;pl.x=-5.4;pl.z=-3.9;pl.yaw=PI/2"); await adv(3); await shot('14stare')
        await ev("S.corner=0;pl.x=.3;pl.z=-5.6;pl.yaw=-.1"); await adv(.2); await dlg(1); await dlg(0); await dlg(0); await until("rider.gape>.75"); await shot('15deny')
        await b.close()
asyncio.run(main())
