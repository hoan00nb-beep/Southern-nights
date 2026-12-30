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

        play="mode==='play'"
        await g.set_viewport_size({'width':620,'height':620})
        async def pos(x,z,y,p=-.03): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        await ev("run2={money:90,sleight:2,social:5,met:0,hc:0,rump:0,clue:{},q:{}};resume()"); await adv(1)
        await ev("void go('lob',0,1.0,PI)"); await adv(1.5); await until(play)
        await pos(-1,3.5,2.2); await shot('l0'); await pos(3,3.6,2.1); await shot('l1'); await pos(5,4.2,PI,.1); await shot('l2'); await pos(5,1.6,PI,.25); await shot('l3'); await pos(5,-2.2,PI,.1); await shot('l4'); await pos(3.2,-1,2.3); await shot('l5'); await pos(5,-3.6,PI,.02); await shot('l6'); await ev("void go('hall',0,1.5,PI)"); await adv(1.5); await until(play); await pos(0,-1,0,-.05); await shot('l7'); await pos(0,1.6,0,-.25); await shot('l8'); await ev("void go('cel',0,1.0,PI)"); await adv(1.5); await until(play); await pos(0,-1.5,0,.1); await shot('l9'); await pos(.3,2,PI,-.05); await shot('la'); await pos(0,1.6,0,.6); await shot('lb')
        await b.close()
asyncio.run(main())
