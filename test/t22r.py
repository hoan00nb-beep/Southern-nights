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
        R="run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:2,debt:1,jn:1,clue:{},q:{}};resume()"
        async def pos(x,z,y,p=.02): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        await ev(R); await adv(1); await pos(0,11,0); await shot('d0gate'); await pos(0,14.4,0); await ev("K.KeyW=1"); await until("scn==='out'"); await ev("K.KeyW=0"); await until(play); await adv(.5); await shot('d1start')
        for i,z in enumerate((6,13,22)):
            await pos(0,z,0); await ev("pl.x=path(pl.z);pl.yaw=atan2(1.8-pl.x,OZ-pl.z)"); await adv(.1); await shot(f'd2_{i}')
        await ev("pl.z=24;pl.x=path(24);pl.yaw=atan2(1.8-pl.x,OZ-24)"); await adv(2.6); await shot('d3fig')
        await ev("pl.z=36;pl.x=path(36);pl.yaw=atan2(1.2-pl.x,OZ-36)"); await adv(.3); await shot('d4near')
        await pos(-.3,45.5,.12); await shot('d5door'); print(await ev("near&&near.l()"))
        # walk the path with only forward and steering toward it
        await pos(0,.6,0); t=await ev("tm"); await ev("K.KeyW=1")
        for _ in range(400):
            await ev("pl.yaw=atan2(path(pl.z+1.5)-pl.x,1.5)"); await adv(.1)
            if await ev("pl.z>OZ-1.5"): break
        await ev("K.KeyW=0"); print('walk',await ev("tm")-t, await ev("[pl.x,pl.z]"))
        # straight line, no steering
        await pos(0,.6,0); await ev("K.KeyW=1"); await adv(25); await ev("K.KeyW=0"); print('straight',await ev("[pl.x,pl.z]"))
        await pos(0,48.4,0); await ev("useIt()"); await until("scn==='cab'&&"+play); print(await ev("$('#cap').textContent")); await pos(-.6,.6,0); await shot('d6in')
        await pos(0,2.2,0); await ev("S.cab=1;useIt()"); await until("scn==='out'&&"+play); await adv(.3); await shot('d7back'); await pos(0,8,3.14); await shot('d8gate'); await ev("K.KeyW=1"); await until("scn==='town'&&"+play); await ev("K.KeyW=0"); print(await ev("[pl.x,pl.z,mode]"))
        # town glimpse still clear
        await ev("void start()"); await adv(.3); await ev("pl.yaw=0"); await adv(.1); await until("mode==='cut'"); await adv(1.2); await shot('d9glimpse')
        await b.close()
asyncio.run(main())
