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

        await ev("void start()"); await adv(.1); await ev("S.seen=1;void enter()"); await adv(1.4); await shot('01in'); await dlg(0,'02ex'); await adv(2.2); await shot('03past'); await until("mode==='play'"); await shot('04chair')
        for i,(x,z,y) in enumerate([(-4.6,3.4,PI),(5.9,1.0,PI),(-5.2,-5.1,-PI/2),(0,-2.2,PI),(-3,5,-PI/2),(0,0,0)]):
            await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch=-.08"); await adv(.1); await shot(f'05pos{i}')
        for i in range(3):
            await ev("pl.x=-5.2;pl.z=-5.1;pl.yaw=-PI/2;mode==='play'"); await adv(.1); await ev("void near.f()"); await dlg(0,f'06cor{i}')
            if i<2: await until("mode==='play'")
        await dlg(0); await until("mode==='play'"); await shot('07open'); await ev("pl.yaw=2.0;pl.x=-6.6;pl.z=-3.7"); await adv(2.5); await shot('08stare')
        await ev("pl.x=-7.4;pl.z=-5.1;pl.yaw=-PI/2;K.KeyW=1"); await until("mode==='over'",10); await ev("K.KeyW=0"); await shot('09tbc')
        await saloon(); await ev("pl.x=.3;pl.z=-5.6;pl.yaw=-.1"); await adv(.2); await dlg(1,'10drink'); await dlg(0,'11no'); await adv(1.8); await shot('12rise'); await adv(2.5); await shot('13walk'); await dlg(0,'14use'); await adv(2.1); await shot('15gape'); await until("mode==='over'",10); await shot('16over')
        await b.close()
asyncio.run(main())
