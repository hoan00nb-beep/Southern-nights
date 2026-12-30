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
        async def pos(x,z,y,p=-.03): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        await ev("localStorage.dlsRun=JSON.stringify({money:7,met:1,cv:1,clue:{},q:{}});localStorage.dlsFates2='{}';run2=JSON.parse(localStorage.dlsRun);toTitle()"); await adv(.3); await shot('n0')
        print('fits', await ev("[document.querySelector('#title').scrollHeight,innerHeight]"))
        await g.click('#skip'); await adv(.2); await shot('n1')
        n=await ev("JUMPS.length")
        await g.click('[data-j=sal]'); await adv(.3); 
        for _ in range(60):
            if await ev(play): break
            await adv(.5)
            if await ev("!!dl"): await dlg(0)
        print('sal',await ev("[scn,mode,S.money,S.arrow]")); await adv(.3); await shot('n2')
        z=await ev("pl.z"); await g.click('#menu'); await adv(.5); await shot('n3'); await g.click('[data-j=cash]'); await adv(.4); print('cash',await ev("[S.money,S.rich,S.arrow,mode]")); await shot('n4')
        await ev("pl.x=0;pl.z=-1.6;pl.yaw=PI;pl.pitch=0"); await adv(.2); print(await ev("near&&near.l()"))
        for i in range(n):
            await until(play); await g.click('#menu'); await g.click(f'[data-j="{i}"]'); await adv(2.5); await until(play); await adv(.3); print(i,await ev(f"JUMPS[{i}][0]"),await ev("[scn,mode,S.money,S.arrow,pl.x,pl.z]"),await ev("near&&near.l()")); await shot(f'j{i}')
        await g.click('#menu'); await adv(.1); await g.click('#mback'); print(await ev(play)); await g.keyboard.press('Escape'); print('esc',await ev("mode")); await g.click('#mhome'); print('title',await ev("[mode,run2.money,TST,localStorage.dlsRun]"))
        await g.click('#cont'); await adv(1); print('cont',await ev("[S.money,TST]")); await ev("openMenu()"); await g.click('[data-j=cash]'); print(await ev("[S.money,JSON.parse(localStorage.dlsRun).money]"))
        await ev("toTitle()"); await g.click('#go'); await adv(.5); await until(play); await g.click('#menu'); await g.click('[data-j=cash]'); await adv(.2); print('town1',await ev("[S.money,S.rich,scn,mode]"))
        await b.close()
asyncio.run(main())
