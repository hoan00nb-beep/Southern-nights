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
        async def use(l):
            g_=await ev("near&&near.l()"); 
            if g_!=l: print('EXPECTED',l,'GOT',g_)
            await ev("void near.f()")
        await ev("run2={money:90,sleight:2,social:5,met:0,hc:0,clue:{},q:{}};resume()"); await adv(1); await ev("void go('lob',4.95,-2.9,PI)"); await adv(1.6); await until(play); await ev('pl.z=-4.4'); await until("scn==='hall'"); await until(play); await shot('01hall'); await pos(0,-5.6,PI); await use('Go in'); await until("scn==='room'"); 
        for _ in range(80):
            if await ev("mode==='play'&&S.met"): break
            if await ev("!!dl"): await ev("dl.done||dlgFull();dlgEnd(dl.opts?dl.opts.length-1:0)")
            await adv(.3)
        print('met',await ev("JSON.stringify([S.met,mode])"))
        await ev("S.hc=1;void go('lob',0,4.2,PI)"); await adv(1.6); await shot('02lob'); await pos(-1.6,-1.2,PI); await use('Talk to her'); await dlg(0,'03rec'); await until(play)
        await ev("void go('hall',0,2.1,PI)"); await adv(1.5); await until(play); await pos(0,.2,-2.4,-.25); await shot('04pen'); await pos(-.1,-1.0,-2.6); await adv(1.8); await shot('05look'); await dlg(0,'06huh'); await dlg(0,'07dont'); await dlg(0,'08count'); await until(play); await shot('09door'); await pos(-.2,-2,-PI/2); await use('Go in your room'); await until("scn==='my'"); await until(play); await shot('10my')
        await pos(1.4,-1.4,PI/2); await shot('11bath'); await pos(3.75,-1.75,PI); await use('Brush your teeth'); await adv(2.6); await shot('12brush'); await dlg(0,'13crack'); await until(play); await pos(3.8,-1.3,PI/2); await use('Check the curtain'); await adv(1.5); await shot('14curt'); await dlg(0,'15empty'); await until(play); await pos(-.7,-.9,-2.2); await shot('16bed'); await use('Go to sleep'); await adv(9.5); await shot('17wake'); await adv(2.6); await shot('18curt2'); await adv(2.6); await shot('19open'); await until("S.tk&&S.tn>3"); await adv(1.5); await shot('20tink'); await until("!!(dl&&dl.opts)",20)
        E1="!!(dl&&dl.opts)"
        if not await ev(E1): await ev("dl&&dlgFull()")
        await shot('21ask'); print(await ev("JSON.stringify([S.tn,S.tk,dl.opts])")); await ev("dlgEnd(0)"); await adv(5); await shot('22walk')
        await until("S.yd>.15",20); await adv(.7); await shot('23crack'); await until("S.dh>.3"); await adv(.15); await shot('24hand'); await until("ROU&&!ROU.hide"); await adv(.2,.03); await shot('25door'); await adv(.15,.03); await shot('26rou'); await adv(.3,.03); await shot('27rou'); await until("mode==='over'"); print(await ev("$('#over p').textContent")); await ev("$('#again').click()"); await adv(2); print(await ev("JSON.stringify([scn,mode,S.cu,S.slept])"))
        await pos(-.7,-.9,-2.2); await use('Go to sleep'); await until(E1,60) if False else None
        for _ in range(200):
            if await ev(E1): break
            if await ev("!!dl&&!dl.opts"): await ev("dlgFull();dlgEnd(0)")
            elif await ev("!!dl"): await ev("dl.done||dlgFull()")
            await adv(.25)
        await ev("dlgEnd(1)"); await until(play,30); await shot('28morn'); print(await ev("JSON.stringify([scn,mode,S.slept,S.tk])")); await pos(1.5,2,0); await use('Go out'); await until("scn==='hall'"); await until(play); await pos(-.1,-1.3,-2.5,-.4); await shot('29after'); print(await ev("near&&near.l()"))
        await pos(0,-5.6,PI); await use('Go in'); await until("scn==='room'"); await until(play); await pos(1.1,-.3,2.6); print(await ev("near&&near.l()"))
        await b.close()
asyncio.run(main())
