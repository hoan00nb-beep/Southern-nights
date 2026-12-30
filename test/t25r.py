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
        await saloon()
        for i in range(3):
            await pos(-5.4,-3.9,-2.2); await ev("void corner()"); await dlg(0)
            if i==2: await dlg(0)
            await until(play)
        await pos(-7.0,-5.1,-PI/2); await ev("K.KeyW=1"); await until("scn==='cel'"); await ev("K.KeyW=0"); await dlg(0); await dlg(0); await dlg(0); await until(play)
        await pos(.2,-3,PI); print(await ev("near&&near.l()"),await ev("S.arrow")); await ev("void near.f()"); await dlg(0); await until(play); print('wall',await ev("S.wall")); await ev("K.KeyW=1"); await adv(2); await ev("K.KeyW=0"); print('stopped at',await ev("pl.z"))
        await pos(0,1.2,0); print(await ev("near&&near.l()")); await ev("useIt()"); await until("scn==='sal'&&"+play); await adv(1); print(await ev("[pl.x,pl.z,rider.hide,rider.hy,PE.cor.hide,S.arrow,S.quiet]")); await pos(-4,.5,2.6); await shot('k1back')
        await pos(-7.0,-5.1,-PI/2); await ev("K.KeyW=1"); await until("scn==='cel'"); await ev("K.KeyW=0"); await until(play); print('again ok'); await ev("void go('sal',-6.95,-3.75,.9)"); await until("scn==='sal'&&"+play)
        await ev("S.money=100"); await pos(0,-2,PI); print(await ev("near&&near.l()")); await ev("void talkRider()"); await dlg(0); await dlg(0); await dlg(0); await dlg(0); await until(play,40); print('ch2',await ev("[S.ch2,run2.door,run2.c1]"))
        await ev("void go('town',-8.5,8.5,-PI/2)"); await until("scn==='town'&&"+play); await pos(-11,8.5,-PI/2); print(await ev("near&&near.l()")); await ev("S.met=1"); await pos(-11,8.5,-PI/2); print(await ev("near&&near.l()")); await ev("useIt()"); await until("scn==='doc'&&"+play); await pos(.6,.9,PI); await ev("void docTalk()"); await dlg(0); await dlg(0,'k2doc'); await dlg(0); await dlg(0,'k3opts')
        # full reset
        await ev("toTitle()"); await ev("run2=null;void start()"); await adv(.3); print('fresh',await ev("[S.doc,S.door,PE.cor.hide,kell.hide,Object.keys(FATES).length,mode]"))
        await b.close()
asyncio.run(main())
