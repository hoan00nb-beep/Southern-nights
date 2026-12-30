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

        w="[fsOn(),$('#mfs').innerText,$('#fs').hidden,innerWidth,innerHeight]"
        print(await ev(w)); await shot('f0'); await g.click('#fs'); await g.wait_for_timeout(600); print('title on',await ev(w))
        await ev("start();S.seen=1"); await adv(1); await shot('f1'); await g.click('#menu'); await adv(.1); await shot('f2'); await g.click('#mfs'); await g.wait_for_timeout(600); print('menu off',await ev(w))
        await g.click('#mback'); await g.keyboard.press('f'); await g.wait_for_timeout(500); print('F on',await ev(w),await ev('mode')); await g.keyboard.press('f'); await g.wait_for_timeout(500); print('F off',await ev('fsOn()'))
        await ev("Object.defineProperty(document,'fullscreenEnabled',{value:false,configurable:true});fsShow()"); print('blocked',await ev(w))
        await ev("Object.defineProperty(document,'fullscreenEnabled',{value:true,configurable:true});fsShow()")
        await g.set_viewport_size({'width':1200,'height':700}); await adv(.2); await shot('f3'); await ev("void demo('sleeve')"); await adv(1.5); k=await ev("MG.k"); await g.set_viewport_size({'width':1200,'height':1000}); await g.wait_for_timeout(200); print('refit',k,await ev("MG.k"))
        await b.close()
asyncio.run(main())
