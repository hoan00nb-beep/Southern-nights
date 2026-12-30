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
        await ev("run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{},q:{}};resume()"); await adv(1)
        await ev("void go('sal',0,5.6,PI)"); await adv(1.5); await until(play)
        await pos(-3.4,3.2,-1.35,-.2); await shot('y1'); await pos(-4.1,5.9,-2.6,-.2); await shot('y2'); await pos(-4.2,3.0,-1.3,-.2); print(await ev("near&&near.l()")); await shot('y3')
        await adv(20); print('heard',await ev("[S.nameK,$('#cap').textContent]"))
        await ev("void wakeUp()"); await dlg(0,'y4'); await dlg(0); await dlg(0); await adv(1); await until("dl&&dl.opts"); print(await ev("dl.opts")); await adv(1); await shot('y5'); await dlg(1); await dlg(0); await until("dl&&dl.opts"); print(await ev("dl.opts")); await dlg(0); await adv(4); await shot('y6'); await dlg(0,'y7'); await dlg(0); await dlg(0,'y8')
        await ev("S.nameK=0;toTitle();run2={money:90,met:1,hc:1,pen:1,slept:1,clue:{},q:{}};resume()"); await ev("void go('sal',0,5.6,PI)"); await adv(1.5); await until(play); await ev("void wakeUp()"); await dlg(0); await dlg(0); await dlg(0); await until("dl&&dl.opts"); print('not heard',await ev("dl.opts"))
        # judge in place
        await ev("toTitle()"); await ev("void start()"); await adv(.5); await ev("Object.assign(rider,{x:0,z:6});pl.yaw=0;Object.assign(cam,{x:0,z:1,yaw:0,pitch:.1,fov:50});mode='cut'"); await shot('y9')
        await b.close()
asyncio.run(main())
