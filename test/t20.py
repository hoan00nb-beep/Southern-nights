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
        R="run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:2,debt:1,jn:1,cab:1,board:1,clue:{},q:{}};resume()"
        await ev(R); await adv(1); await until(play)
        await ev("Object.assign(pl,{x:MP[4].x+1.3,z:MP[4].z+.5});pl.yaw=atan2(MP[4].x-pl.x,MP[4].z-pl.z);scn='sal'"); await adv(.3); await ev("void confront()")
        for i in range(4): await dlg(0)
        await dlg(0,'a1run')
        await until("S.chase&&dark===1&&scn==='town'"); await adv(.9); await shot('a2back'); await until(play); await adv(.2); await shot('a3go')
        t0=await ev("tm")
        await ev("K.KeyW=1"); await adv(2); await ev("K.KeyW=0;pl.yaw=PI"); await adv(.1); print('wait',await ev("[S.ct,MP[4].z,pl.z]")); await shot('a4wait'); await ev("pl.yaw=0;K.KeyW=1"); await adv(1.9); await ev("pl.yaw=PI;K.KeyW=0");await adv(.05); print('chase',await ev("[S.ct,MP[4].z,pl.z]")); await shot('a5chase'); await ev("pl.yaw=0;K.KeyW=1")
        await until("mode==='cut'",12); await ev("K.KeyW=0"); print('gate',await ev("[tm,pl.z,hypot(pl.x-MP[4].x,pl.z-MP[4].z)]"),t0)
        await adv(.9); await shot('a6hat'); await adv(.8); await shot('a7step'); await adv(.8); await shot('a7b'); await dlg(0,'a8aside'); await adv(2.4); await shot('a9walk'); await until("rider.gape>.7"); await shot('b1eat'); await until("MP[4].h<.6"); await shot('b2eat'); await dlg(0,'b3one'); await until("mode==='over'"); print(await ev("$('#over p').textContent"))
        # stand still / late start / dither
        for d in (99,1.5,3,4.5):
            await ev(R); await adv(.5); await ev("S.cab=1;Object.assign(MP[4],{f:FC.raw});void startChase()"); await until(play); await adv(min(d,3)); 
            if d>3: await adv(min(d-3,20))
            if await ev(play): await ev("K.KeyW=1")
            for _ in range(80):
                if not await ev(play): break
                await adv(.1)
            await ev("K.KeyW=0"); print('delay',d,await ev("[mode,pl.z,S.ct]")); await adv(.5); await ev("run++;tw=[]")
        await b.close()
asyncio.run(main())
