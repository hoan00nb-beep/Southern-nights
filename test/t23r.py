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
        P='QG&&!QG.pk[0].disabled'
        async def tight(c,m=400):
            for _ in range(m):
                if await ev(c): return
                await adv(.03,.03)
            print('MISS',c)
        await ev("void demo('queen')"); await until(T); await adv(.25); await shot('q0deal'); await adv(1.6); await shot('q1laid')
        await ev("document.querySelector('#btns button').click()"); await adv(.75); await shot('q2show'); await tight("QG.c[0].f>.3&&QG.c[0].f<.8"); await shot('q3flip'); await tight("QG.hold[0]&&QG.hold[1]&&Math.max(...QG.c.map(c=>c.z))>.8"); await shot('q4a'); await adv(.2,.04); await tight("Math.max(...QG.c.map(c=>c.z))>.8"); await shot('q4b'); await adv(.2,.04); await tight("Math.max(...QG.c.map(c=>c.z))>.6"); await shot('q4c'); await until(P); await adv(.3); await shot('q5pick')
        q=await ev("QG.sl[0]"); await g.tap(f'#lab .pk >> nth={(q+1)%3}'); await adv(.55); await shot('q6peek'); await adv(.35); await shot('q7no'); await adv(.75); await shot('q8laugh'); await until(T); await adv(.3); await shot('q9after')
        # timings and fairness by level
        for l in range(1,7):
            res=[]
            for k in range(3):
                await ev("l=>{S.demo='queen';S.sleight=l;S.money=100;S.rich=1}",l); await until(T); await ev("document.querySelector('#btns button').click()"); await until("QG.hold[0]&&QG.hold[1]"); t=await ev("tm"); await until(P); res.append(round(await ev("tm")-t,2))
                q=await ev("QG.sl[0]"); assert await ev("Math.abs(QG.c[0].x-QX[QG.sl[0]])<.001&&new Set(QG.sl).size===3")
                m=await ev("S.sleight"); await g.tap(f'#lab .pk >> nth={q}'); 
                if l==2 and k==0: await adv(1.05); await shot('q10win')
                await until(T); assert await ev("S.sleight")==min(6,m+1),(l,k)
            print('sleight',l,'shuffle seconds',res)
        await ev("[...document.querySelectorAll('#btns button')].pop().click()"); await adv(1.5); print('back to menu',await ev("[!$('#demo').hidden,QG===null]"))
        await g.set_viewport_size({'width':844,'height':390}); await ev("dispatchEvent(new Event('resize'));void demo('queen')"); await until(T); await adv(1.5); await ev("document.querySelector('#btns button').click()"); await adv(1.9); await shot('q11land')
        await b.close()
asyncio.run(main())
