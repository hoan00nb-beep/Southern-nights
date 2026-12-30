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

        T='document.querySelectorAll("#btns button").length>0'
        await adv(.2); await g.tap('#cards'); 
        for k in ['blackjack','queen','read']:
            await ev("k=>{document.querySelector('[data-g='+k+']').click()}",k); await until(T); await shot('a_'+k); print(k,await ev("JSON.stringify([mode,scn,S.money,S.sleight,S.social,$('#quit').hidden,$('#talk').textContent.slice(0,30)])"))
            if k=='queen':
                await ev("document.querySelector('#btns button').click()"); await until("QG&&!QG.pk[0].disabled"); await ev("QG.pk[0].click()"); await until(T); await ev("[...document.querySelectorAll('#btns button')].pop().click()"); await adv(1.5); print('menu',await ev("$('#demo').hidden"))
            else: await g.evaluate("$('#quit').click()"); await adv(.3); print('menu',await ev("$('#demo').hidden"))
        for k in ['sleeve','stare','throat','pulse','dark']:
            await ev("k=>{document.querySelector('[data-g='+k+']').click()}",k); await until('!!MG'); await adv(.2); await ev("mgEnd('ok')"); await adv(1); print(k,await ev("JSON.stringify([$('#over h1').textContent,$('#over p').textContent,$('#over').hidden])")); await ev("$('#again').click()"); await until('!!MG'); await ev("MG.m.sus=3;mgHit(MG)"); await adv(1); print(await ev("$('#over h1').textContent")); await ev("$('#home').click()"); await adv(.2)
        await shot('b_menu')
        await ev("document.querySelector('[data-g=blackjack]').click()"); await until(T); await ev("shoot(S.mark,'shot')"); await dlg(0); await until("mode==='over'"); await shot('c_shot'); await ev("$('#home').click()"); await adv(.2); await ev("$('#dback').click()"); await adv(.2); print(await ev("JSON.stringify([mode,$('#title').hidden,localStorage.dlsFates2||0,localStorage.dlsRun||0])")); await shot('d_title'); await g.tap('#go'); await adv(1); print(await ev("JSON.stringify([mode,scn,S.money,S.demo||0])"))
        await b.close()
asyncio.run(main())
