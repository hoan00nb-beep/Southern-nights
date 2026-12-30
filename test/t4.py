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

        await saloon()
        await ev("pl.x=2.6;pl.z=3.6;pl.yaw=PI"); await adv(.1); await ev("void near.f()")
        B="document.querySelectorAll('#btns button').length>0"
        async def btn(k):
            await until(B); return await ev("k=>{const b=[...document.querySelectorAll('#btns button')].find(b=>b.textContent.startsWith(k)&&!b.disabled);if(!b)return [...document.querySelectorAll('#btns button')].map(b=>b.textContent).join('|');b.click();return 1}",k)
        await until(B); await shot('01hi'); await btn('Deal a'); await until(B); await shot('02hand')
        # force a sink
        await ev("S.sleight=1"); 
        for _ in range(6):
            q=await ev("[...document.querySelectorAll('#btns button')].map(b=>b.textContent).join('|')")
            if 'Sink' in q: break
            await btn('Deal a'); await until(B)
        await btn('Sink'); await adv(.2); await shot('03mg'); await ev("MG.go=1;MG.y=190;MG.x=MG.bars[1].g;MG.inv=9;MG.mt=0"); await adv(.3); await shot('04mg2')
        await ev("MG.inv=0;MG.x=20;MG.y=232;random"); await adv(.1); print(await ev("JSON.stringify([!!MG,S.mark.sus])")); await shot('05nick')
        await ev("if(MG){MG.x=150;MG.y=30}"); await adv(1.5); print(await ev("$('#talk').textContent")); 
        await until(B); await shot('06after')
        await ev("S.social=4;S.mark.th0=0"); 
        for _ in range(8):
            q=await ev("[...document.querySelectorAll('#btns button')].map(b=>b.textContent).join('|')")
            if 'Stand' in q or 'Hit them' in q: break
            await btn('Deal a'); await until(B)
        await ev("S.mark.nerve=3;S._r=Math.random"); 
        await btn('Sink'); await adv(.1); await ev("if(MG){MG.go=1;MG.m.sus=3;MG.inv=0;MG.x=20;MG.y=232}"); await adv(1.5); await shot('07gun'); await dlg(0); await adv(1); await shot('08fall'); await until("mode==='over'"); await shot('09shot')
        # job ending
        await saloon(); await ev("S.money=104;S.rich=1;pl.x=0;pl.z=-2.2;pl.yaw=PI"); await adv(1.5); await shot('10rich'); await ev("void near.f()"); await dlg(0); await dlg(0,'11job'); await adv(3.2); await shot('12turn'); await adv(1.9); await shot('13smile'); await until("mode==='over'"); 
        # lessons
        await saloon(); await ev("pl.x=-4.6;pl.z=3.4;pl.yaw=PI"); await adv(.1); await ev("void near.f()"); await until(B); await btn('Find'); await adv(1); await shot('14monte'); await adv(5); await shot('15pick'); await ev("document.querySelector('#lab .m').click()"); await adv(1); await shot('16res'); print(await btn('Get up')); await until("mode==='play'")
        await ev("pl.x=5.9;pl.z=.9;pl.yaw=PI"); await adv(.1); await ev("void near.f()"); await until(B); await btn('Read'); await until(B); await shot('17read')
        for i in range(3): await btn('He'); await adv(1.6)
        await until(B); await shot('18res'); print(await ev("JSON.stringify([S.money,S.sleight,S.social])"))
        await ev("[...document.querySelectorAll('#btns button')][1].click()"); await until("mode==='play'"); print('ok')
        await b.close()
asyncio.run(main())
