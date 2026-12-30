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
        # real input in real time
        await ev("window.HOLD=0"); await g.tap('#go'); await g.wait_for_timeout(2500)
        cdp=await c.new_cdp_session(g)
        async def drag(x,y,x2,y2,hold=600):
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
            for i in range(1,9): 
                await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+(x2-x)*i/8,'y':y+(y2-y)*i/8}]}); await g.wait_for_timeout(30)
            await g.wait_for_timeout(hold)
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        a=await ev("[pl.x,pl.z,pl.yaw]"); await drag(80,600,80,540,1500); d=await ev("[pl.x,pl.z,pl.yaw]"); await drag(300,500,220,500,50); f=await ev("[pl.x,pl.z,pl.yaw]"); print('walk',a,d,'look',f)
        print('fps', await ev("new Promise(r=>{let n=0,t=performance.now();(function q(){n++;performance.now()-t>2000?r(n/2):requestAnimationFrame(q)})()})"))
        await ev("window.HOLD=1")
        await saloon(); await ev("pl.x=2.6;pl.z=3.6;pl.yaw=PI"); await adv(.1); await ev("void near.f()"); await until(T)
        await ev("S.mark.sus=0;document.querySelector('#btns button').click()"); await until(T)
        for _ in range(9):
            if await ev("!!document.querySelector('.sink')"): break
            await ev("document.querySelector('#btns button').click()"); await until(T)
        await ev("document.querySelector('.sink').click()"); await adv(.1); await ev("window.HOLD=0"); await g.wait_for_timeout(200); y=await ev("[MG.x,MG.y]"); await drag(200,650,230,630,50); print('mg drag',y,await ev("MG&&[MG.x,MG.y]")); await ev("window.HOLD=1;MG.m.sus=3;MG.inv=0;MG.x=20;MG.y=232;MG.go=1"); await adv(1.3); await shot('1gun'); await dlg(0); await adv(.95); await shot('2fall'); await until("mode==='over'")
        await saloon(); await ev("pl.x=0;pl.z=-2.2;pl.yaw=PI"); await adv(6); await shot('3back')
        await ev("pl.x=-4.6;pl.z=3.4;pl.yaw=PI"); await adv(.1); await ev("void near.f()"); await until(T); await ev("document.querySelector('#btns button').click()"); await adv(1); await g.wait_for_timeout(600); await shot('4monte')
        await adv(5); await g.wait_for_timeout(600); await shot('5pick'); await ev("document.querySelector('#lab .m').click()"); await until(T); await ev("document.querySelectorAll('#btns button')[1].click()"); await until("mode==='play'")
        await g.set_viewport_size({'width':760,'height':390}); await ev("S.mark=null;S.social=5;pl.x=2.6;pl.z=3.6;pl.yaw=PI"); await adv(.1); await shot('6land'); await ev("void near.f()"); await until(T); await ev("document.querySelector('#btns button').click()"); await until(T); await shot('7landtbl')
        await ev("S.mark.nerve=2;S.mark.th0=0;[...document.querySelectorAll('#btns button')].find(b=>b.textContent.startsWith('Threaten'))?.click()"); await adv(2.6); await shot('8roll'); await adv(4); await shot('9leave'); print(await ev("JSON.stringify([S.money,mode])"))
        await b.close()
asyncio.run(main())
