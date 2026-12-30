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

        await adv(.3); await shot('01title')
        # studio: look at him close, side, back
        await ev("void start()"); await adv(2); await ev("S.ch2=1;mode='cut';Object.assign(rider,{J:null,hide:0,x:0,z:-6,yaw:0,smile:.15,walk:0});Object.assign(cam,{x:0,y:1.5,z:-1.6,yaw:PI,pitch:.02,fov:48})"); await adv(.2); await shot('02front')
        await ev("Object.assign(cam,{x:0,y:2.25,z:-4.6,yaw:PI,pitch:0,fov:34})"); await adv(.1); await shot('03face'); await ev("rider.mo=1;rider.smile=1.3"); await adv(.1); await shot('04grin'); await ev("rider.gape=.9"); await adv(.1); await shot('05gape'); await ev("rider.mo=0;rider.gape=0;rider.smile=.15;Object.assign(cam,{x:0,y:2.2,z:-7.5,yaw:0,pitch:0,fov:40})"); await adv(.1); await shot('06back')
        await ev("Object.assign(cam,{x:4,y:1.3,z:-6,yaw:-PI/2,pitch:0,fov:52});rider.walk=1")
        for i in range(6):
            await ev("for(let k=0;k<6;k++){gait(rider,1.6,.03);step(.03)}"); await ev("Object.assign(cam,{x:4,y:1.3,z:-6,yaw:-PI/2,pitch:0,fov:52})"); await shot(f'07w{i}')
        await ev('toTitle()'); await adv(.3); await shot('08t'); await g.tap('#cards'); await adv(.2); await shot('08u')
        await saloon(); await ev("pl.x=.3;pl.z=-5.6;pl.yaw=-.1"); await adv(.2); await shot('08bar'); await dlg(0,'09ask'); await dlg(0)
        for i in range(24): 
            await adv(1.25); await shot('1%02d'%i)
            if await ev("mode==='over'"): break
        print(i, await ev("$('#over p').textContent"))
        await b.close()
asyncio.run(main())
