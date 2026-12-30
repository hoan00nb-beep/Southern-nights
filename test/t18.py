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
        async def pos(x,z,y,p=-.05): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        R="run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:2,debt:1,jn:1,clue:{},q:{}};resume()"
        await ev(R); await adv(1); await pos(0,14.2,0); await ev("K.KeyW=1"); await until("scn==='out'"); await ev("K.KeyW=0"); await until(play); await pos(0,48.4,0); await ev("useIt()"); await until("scn==='cab'"); await until(play); await shot('01cab'); await pos(-.6,-1.6,PI); print(await ev("near&&near.l()")); await ev("void near.f()"); await dlg(0,'02x'); await dlg(0,'02v'); await dlg(0,'03nob'); await dlg(0,'04me'); await until(play)
        await pos(.8,-.4,2.2); print(await ev("near&&near.l()")); await shot('05man'); await ev("void near.f()"); await adv(1.9); await shot('06hold'); await dlg(0,'07tin'); await adv(2.6); await shot('08unwrap'); await dlg(0,'09blank'); await until(play); await shot('10after')
        await ev("void go('sal',0,5.6,PI)"); await adv(1.6); await until(play); await ev("pl.x=MP[4].x+1.3;pl.z=MP[4].z+.5;pl.yaw=atan2(MP[4].x-pl.x,MP[4].z-pl.z)"); await adv(.2); print(await ev("near&&near.l()")); await shot('11nob'); await ev("void near.f()"); await dlg(0,'12seam'); await dlg(0,'13talk'); await until("S.peel>.1"); await shot('14peel'); await until("S.peel>.45"); await shot('15peel'); await until("S.peel>.98"); await adv(.3); await shot('16off'); await adv(1.6); await shot('17laugh'); await dlg(0,'18'); await dlg(0,'19'); await dlg(0,'19b'); await until("S.chase&&mode==='play'"); await adv(.3); await shot('20run')
        await ev("K.KeyW=1"); await adv(2.2); await ev("K.KeyW=0;pl.yaw=PI"); await adv(.05); await shot('21chase'); await ev("pl.yaw=0;K.KeyW=1"); await until("mode==='cut'",12); await ev("K.KeyW=0"); print('z',await ev("pl.z"), await ev("hypot(pl.x-MP[4].x,pl.z-MP[4].z)")); await adv(1.2); await shot('22judge'); await dlg(0); await adv(2.2); await shot('23walk'); await until("rider.gape>.7"); await shot('24eat'); await until("MP[4].h<.8"); await shot('25eat'); await until("MP[4].h<.4"); await shot('26eat'); await dlg(0,'27one'); await until("mode==='over'"); print(await ev("$('#over p').textContent")); await shot('28end')
        await ev("$('#again').click()"); await adv(1); print(await ev("JSON.stringify([S.conf,MP[4].hide,mode,scn])"))
        await ev(R); await adv(.5); await ev("S.cab=1;Object.assign(MP[4],{f:FC.raw});void startChase()"); await until("mode==='over'",20); print(await ev("$('#over p').textContent"))
        await ev(R); await adv(.5); await ev("S.cab=1;Object.assign(MP[4],{f:FC.raw});void startChase()"); await until(play); await ev("pl.x=11.4;pl.z=-3;pl.yaw=PI/2"); await adv(.2); print('door',await ev("$('#act').textContent")); await ev("useIt()"); await adv(.2); print(await ev("[scn,mode,$('#cap').textContent]")); await until("mode==='over'",20); await ev("$('#again').click()"); await adv(1); print('retry',await ev("[S.conf,S.chase,MP[4].hide,rider.hide,mode,scn]"))
        await b.close()
asyncio.run(main())
